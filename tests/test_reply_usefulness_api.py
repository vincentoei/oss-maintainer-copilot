"""Reply usefulness through the fixed and bounded-agent public report APIs."""

import asyncio
from typing import Any, cast

import httpx2
import pytest

from maintainer_copilot.agent import AgentStepRequest
from maintainer_copilot.issue_search import IssueSearchError
from maintainer_copilot.model import ModelRequest
from maintainer_copilot.web import (
    app,
    get_agent_client,
    get_issue_source,
    get_model_client,
)


class UnavailableIssues:
    def get_issue(self, number: int) -> object:
        raise IssueSearchError("Offline test")


class Selection:
    def __init__(self, label: str | None, quote: str | None) -> None:
        self.label = label
        self.quote = quote

    def generate(self, request: ModelRequest) -> object:
        return {
            "issue_type": self.label,
            "issue_type_quote": self.quote,
            "reply_citation_ids": [s.citation_id for s in request.reply_statements],
        }

    def next_step(self, request: AgentStepRequest) -> object:
        return {"tool": "finish", "arguments": {}}


def report(
    endpoint: str,
    title: str,
    body: str,
    label: str | None = None,
    quote: str | None = None,
    number: int | None = None,
) -> dict[str, Any]:
    async def dependency() -> Selection:
        return Selection(label, quote)

    async def send() -> httpx2.Response:
        async with httpx2.AsyncClient(
            transport=httpx2.ASGITransport(app=app), base_url="http://test"
        ) as client:
            return await client.post(
                endpoint, json={"title": title, "body": body, "number": number}
            )

    app.dependency_overrides[get_model_client] = dependency
    app.dependency_overrides[get_agent_client] = dependency

    async def issue_dependency() -> UnavailableIssues:
        return UnavailableIssues()

    app.dependency_overrides[get_issue_source] = issue_dependency
    try:
        response = asyncio.run(send())
    finally:
        app.dependency_overrides.clear()
    assert response.status_code == 200
    return cast(dict[str, Any], response.json())


@pytest.mark.parametrize("endpoint", ["/api/triage", "/api/agent/triage"])
def test_complete_bug_hands_off_review_without_requesting_supplied_details(
    endpoint: str,
) -> None:
    result = report(
        endpoint,
        "Bug: collection fails",
        "The example fails in collection. pytest version: 8.2.0\n"
        "OS: Debian bookworm\npip list:\npytest 8.2.0\n"
        "```python\ndef test_x():\n    assert True\n```\n"
        "Command: pytest test_x.py. Observed: collection fails.",
        "type: bug",
        "fails in collection",
    )
    assert result["missing_details"] == []
    assert "For maintainer review:" in result["draft_reply"]
    assert "reproduce" in result["draft_reply"]
    assert "Could you" not in result["draft_reply"]
    assert "cannot substantiate" in result["draft_reply"]


@pytest.mark.parametrize("endpoint", ["/api/triage", "/api/agent/triage"])
@pytest.mark.parametrize("label", ["type: bug", "invented"])
def test_hook_requests_one_failing_reduction_with_both_citations(
    endpoint: str,
    label: str,
) -> None:
    result = report(
        endpoint,
        "Bug: module hook never runs",
        "The hook works in a minimized example. setUpModule never runs "
        "in the affected project.\npytest version: 8.2.0\nOS: Ubuntu 24.04\n"
        "```python\ndef test_hook():\n    assert True\n```",
        label,
        "never runs",
        number=500,
    )
    reply = result["draft_reply"]
    assert "reduce the affected project's case" in reply
    assert "Could you add a minimal example" not in reply
    detail = next(
        d for d in result["missing_details"] if d["name"] == "minimal example"
    )
    assert f"[{detail['citation_id']}]" in reply
    follow_up = next(
        c for c in result["citations"] if "investigative" in c["description"]
    )
    assert f"[{follow_up['id']}]" in reply


@pytest.mark.parametrize("endpoint", ["/api/triage", "/api/agent/triage"])
@pytest.mark.parametrize(
    ("title", "body", "label", "quote", "action"),
    [
        (
            "Reference correction",
            "Please correct 'first entry' to 'last entry'.",
            "type: docs",
            "correct",
            "requested correction",
        ),
        (
            "Choosing an invocation",
            "How do I select just one test? All tests pass.",
            "type: question",
            "How",
            "requested operation",
        ),
        (
            "Initial note",
            "No behavior or request has been described yet.",
            None,
            None,
            "establish the requested outcome",
        ),
    ],
)
def test_empty_menu_handoff_matches_selected_workflow_without_new_detail_request(
    endpoint: str,
    title: str,
    body: str,
    label: str | None,
    quote: str | None,
    action: str,
) -> None:
    result = report(endpoint, title, body, label, quote)
    assert action in result["draft_reply"]
    assert "Could you" not in result["draft_reply"]
    assert "minimal failing example" not in result["draft_reply"]
    assert result["issue_type"] == label
    assert result["issue_type_quote"] == quote
    assert any(a["field"] == "draft_reply" for a in result["abstentions"])


@pytest.mark.parametrize("endpoint", ["/api/triage", "/api/agent/triage"])
def test_category_handoff_requires_maintainer_confirmation(endpoint: str) -> None:
    result = report(
        endpoint,
        "Observed mismatch",
        "The process returns status zero for a failing check. "
        "Please fix the wrong status.",
        "type: docs",
        "wrong status",
    )
    assert result["issue_type"] == "type: docs"  # Preserve the controlled mistake.
    assert "confirm that the suggested category matches" in result["draft_reply"]
    assert "If it does," in result["draft_reply"]
