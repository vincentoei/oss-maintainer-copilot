"""Paired offline API reports for the second #67 correction; no inference."""

import argparse
import asyncio
import hashlib
import json
import socket
from pathlib import Path
from unittest.mock import patch

import httpx2
from issue67_replay import (
    EmptyIssues,
    OfflineClient,
    SavedDocumentation,
    dependency,
    inputs,
)

from maintainer_copilot import triage
from maintainer_copilot.repository import legacy_context
from maintainer_copilot.triage import TriageReport
from maintainer_copilot.web import (
    app,
    get_agent_client,
    get_documentation_source,
    get_issue_source,
    get_model_client,
    get_repository_context,
)

HERE = Path(__file__).resolve().parents[1] / "docs/evaluation/issue-67"


def cases():
    extra = [
        (
            "handoff-bug",
            "Bug: complete report",
            "The check fails in collection.",
            "type: bug",
            "fails in collection",
        ),
        (
            "handoff-regression",
            "Version comparison",
            "The same test passes on 8.2 "
            "and fails on 8.3; reinstalling 8.2 restores passing results.",
            "type: regression",
            "passes on 8.2 and fails on 8.3",
        ),
        (
            "handoff-docs",
            "Reference correction",
            "Please correct the reference wording from 'first entry' to 'last entry'.",
            "type: docs",
            "correct",
        ),
        (
            "handoff-question",
            "Choosing an invocation",
            "How do I select one test? "
            "All tests pass and I only need invocation advice.",
            "type: question",
            "How",
        ),
        (
            "handoff-ambiguous",
            "Initial note",
            "No behavior or request is established yet. I am saving a placeholder.",
            None,
            None,
        ),
        (
            "handoff-complete",
            "Bug: complete report",
            "The example fails in "
            "collection. pytest version: 8.2.0\nOS: Debian bookworm\npip list:\n"
            "pytest 8.2.0\n```python\ndef test_x():\n    assert True\n```\n"
            "Command: pytest test_x.py. Observed: collection fails.",
            "type: bug",
            "fails in collection",
        ),
        (
            "handoff-wrong-type",
            "Observed mismatch",
            "The process returns status "
            "zero for a failing check. Please fix the wrong status.",
            "type: docs",
            "wrong status",
        ),
        (
            "handoff-invalid-type",
            "Initial report",
            "The requested category is not in the repository label list.",
            "invented",
            "requested category",
        ),
    ]
    return inputs() + [
        {
            "id": key,
            "title": title,
            "body": body,
            "cohort": "second-new-synthetic",
            "selection": {"issue_type": label, "issue_type_quote": quote},
        }
        for key, title, body, label, quote in extra
    ]


class ControlledSelection(OfflineClient):
    def __init__(self, selection):
        super().__init__(False)
        self.selection = selection

    def generate(self, request):
        output = super().generate(request)
        if self.selection is not None:
            output.update(self.selection)
        return output


async def run(arm, output_path):
    rows = []
    for route in ("/api/triage", "/api/agent/triage"):
        for case in cases():
            selector = ControlledSelection(case.get("selection"))
            app.dependency_overrides.update(
                {
                    get_model_client: dependency(selector),
                    get_agent_client: dependency(selector),
                    get_repository_context: dependency(legacy_context()),
                    get_documentation_source: dependency(SavedDocumentation()),
                    get_issue_source: dependency(EmptyIssues()),
                }
            )
            try:
                async with httpx2.AsyncClient(
                    transport=httpx2.ASGITransport(app=app), base_url="http://offline"
                ) as client:
                    response = await client.post(
                        route,
                        json={
                            "title": case["title"],
                            "body": case["body"],
                            "number": 500 if case["id"] == "hook" else None,
                        },
                    )
                assert response.status_code == 200, response.text
                report = TriageReport.model_validate(response.json())
                assert len(selector.calls) == 1
                rows.append(
                    {
                        "route": route,
                        "case": case["id"],
                        "calls": selector.calls,
                        "report": report.model_dump(mode="json"),
                    }
                )
            finally:
                app.dependency_overrides.clear()
    result = {
        "arm": arm,
        "inference_calls": 0,
        "selector": "KeywordRuleModel for original 20; explicit selections for new 8",
        "triage_source_sha256": hashlib.sha256(
            Path(triage.__file__).read_bytes()
        ).hexdigest(),
        "protocol_sha256": hashlib.sha256(
            (HERE / "correction-protocol.md").read_bytes()
        ).hexdigest(),
        "inputs": cases(),
        "reports": rows,
    }
    with output_path.open("x") as output:
        output.write(json.dumps(result, indent=2) + "\n")
    print(f"{arm}: {len(rows)} validated API reports; zero inference")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arm", choices=["control", "candidate"], required=True)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    if arguments.output.exists():
        parser.error("Output exists; choose a fresh path")
    with patch.object(socket.socket, "connect", side_effect=AssertionError("Offline")):
        asyncio.run(run(arguments.arm, arguments.output))
