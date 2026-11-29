"""Offline negative experiment for #67; never dispatches inference."""

import argparse
import asyncio
import hashlib
import json
import socket
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch

import httpx2

from maintainer_copilot.documentation import DocumentationPassage
from maintainer_copilot.evaluation import KeywordRuleModel
from maintainer_copilot.issue_search import IssueRecord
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

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "docs/evaluation/issue-67"
QUESTION = (
    "Could you share a minimal failing example with the exact command "
    "and observed output?"
)


class OfflineClient:
    def __init__(self, candidate):
        self.drafting = candidate
        self.calls = []

    def next_step(self, request):
        return {"tool": "finish", "arguments": {}}

    def generate(self, request):
        output = KeywordRuleModel().generate(request)
        if self.drafting:
            output["draft"] = None
            if not request.reply_statements and request.evidence_passages:
                passage = request.evidence_passages[0]
                output["draft"] = {
                    "kind": "investigation",
                    "text": QUESTION,
                    "support": [{"evidence_id": passage.id, "quote": passage.text}],
                }
        serialized = asdict(request)
        serialized["context"] = request.context.model_dump(mode="json")
        self.calls.append({"request": serialized, "output": output})
        return output


class SavedDocumentation:
    def get_passage(self, topic):
        return DocumentationPassage(topic.url, topic.passage)


class EmptyIssues:
    def get_issue(self, number):
        return IssueRecord(
            number, "Offline opening", "", datetime(2024, 1, 1, tzinfo=UTC)
        )

    def search_issues(self, query, created_before):
        return []


def dependency(value):
    async def resolve():
        return value

    return resolve


def inputs():
    old = json.loads(
        (ROOT / "docs/evaluation/issue-63/proposed-cases.json").read_text()
    )["cases"]
    new = [
        (
            "new-bug",
            "Output stream",
            "The report prints each result twice. "
            "I have not isolated a failing example yet.",
        ),
        (
            "complete",
            "Output stream",
            "The report prints each result twice. "
            "Minimal failing example and command: `pytest test_x.py`; "
            "test_x.py contains `def test_x(): assert True`. "
            "Observed output: two PASS lines. Expected: one PASS line.",
        ),
        (
            "new-docs",
            "Reference correction",
            "Please change the reference sentence "
            "from 'first entry' to 'last entry'. The example already uses the latter.",
        ),
        (
            "new-usage",
            "Choosing an invocation",
            "How can I select only one test "
            "for this invocation? All tests pass; I am asking about usage.",
        ),
        (
            "ambiguous",
            "Initial note",
            "I have not described any behavior or "
            "request yet. This is just a placeholder.",
        ),
        ("incomplete-bug", "Bug: collection fails", "The collector crashes."),
        (
            "complete-environment",
            "Bug: collection fails",
            "pytest version: 8.2.0\n"
            "OS: Debian bookworm\npip list:\npytest 8.2.0\n"
            "```python\ndef test_x():\n    assert True\n```\n"
            "Command: pytest test_x.py. Observed: collection fails.",
        ),
        (
            "hook",
            "Bug: module hook never runs",
            "The hook works in a minimized "
            "example. setUpModule never runs in the affected project.\n"
            "pytest version: 8.2.0\nOS: Ubuntu 24.04\n"
            "```python\ndef test_hook():\n    assert True\n```",
        ),
    ]
    return [
        {
            "id": item["id"],
            "title": item["title"],
            "body": item["body"],
            "cohort": "exposed-63",
        }
        for item in old
    ] + [
        {"id": key, "title": title, "body": body, "cohort": "new-synthetic"}
        for key, title, body in new
    ]


async def run(output_path):
    rows = []
    cases = inputs()
    for candidate in (False, True):
        for route in ("/api/triage", "/api/agent/triage"):
            for case in cases:
                selector = OfflineClient(candidate)

                model_dependency = dependency(selector)

                async def context_dependency():
                    return legacy_context()

                async def documentation_dependency():
                    return SavedDocumentation()

                app.dependency_overrides.update(
                    {
                        get_model_client: model_dependency,
                        get_agent_client: model_dependency,
                        get_repository_context: context_dependency,
                        get_documentation_source: documentation_dependency,
                        get_issue_source: dependency(EmptyIssues()),
                    }
                )
                try:
                    async with httpx2.AsyncClient(
                        transport=httpx2.ASGITransport(app=app),
                        base_url="http://offline",
                    ) as client:
                        response = await client.post(
                            route,
                            json={
                                "title": case["title"],
                                "body": case["body"],
                                # Only the hook case needs a numbered opening citation.
                                "number": 500 if case["id"] == "hook" else None,
                            },
                        )
                    assert response.status_code == 200, response.text
                    report = TriageReport.model_validate(response.json())
                    assert len(selector.calls) == 1
                    rows.append(
                        {
                            "arm": "candidate" if candidate else "control",
                            "route": route,
                            "case": case["id"],
                            "calls": selector.calls,
                            "report": report.model_dump(mode="json"),
                        }
                    )
                finally:
                    app.dependency_overrides.clear()
    # The sole numbered opening must not reach GitHub during this replay.
    # Network access is blocked below; unavailable retrieval remains explicit.
    for row in rows:
        if row["arm"] != "control":
            continue
        paired = next(
            r
            for r in rows
            if r["arm"] == "candidate"
            and (r["route"], r["case"]) == (row["route"], row["case"])
        )
        for field in (
            "issue_type",
            "issue_type_quote",
            "missing_details",
            "duplicate_candidates",
            "related_issues",
            "documentation_claims",
            "source_claims",
            "ci_results",
        ):
            assert row["report"][field] == paired["report"][field], field
    protocol_hash = hashlib.sha256((HERE / "protocol.md").read_bytes()).hexdigest()
    result = {
        "protocol_sha256": protocol_hash,
        "inference_calls": 0,
        "inputs": cases,
        "reports": rows,
    }
    # Preserve reviewed evidence, including the report hashes in ratings.json.
    with output_path.open("x") as output:
        output.write(json.dumps(result, indent=2) + "\n")
    print(f"{len(cases)} inputs; {len(rows)} validated reports; zero inference calls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "replay.json")
    arguments = parser.parse_args()
    if arguments.output.exists():
        parser.error("Output already exists; choose a fresh --output path")
    with patch.object(socket.socket, "connect", side_effect=AssertionError("Offline")):
        asyncio.run(run(arguments.output))
