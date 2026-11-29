"""Verify retained offline evidence and adoption gates for #67, without inference."""

import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "docs/evaluation/issue-67"


def read(name):
    return json.loads((HERE / name).read_text())


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def verify():
    control = read("correction-control.json")
    candidate = read("correction-candidate-v2.json")
    first = read("correction-candidate.json")
    ratings = read("correction-ratings.json")["ratings"]
    old_controls = {
        (r["route"], r["case"]): r
        for r in read("replay.json")["reports"]
        if r["arm"] == "control"
    }
    old_source = subprocess.check_output(
        ["git", "show", "e9a283b:src/maintainer_copilot/triage.py"], cwd=ROOT
    )
    assert control["triage_source_sha256"] == hashlib.sha256(old_source).hexdigest()
    assert (
        candidate["triage_source_sha256"]
        == hashlib.sha256(
            (ROOT / "src/maintainer_copilot/triage.py").read_bytes()
        ).hexdigest()
    )
    for artifact, protocol in (
        (control, "correction-protocol-v1.md"),
        (first, "correction-protocol-v1.md"),
        (candidate, "correction-protocol.md"),
    ):
        assert artifact["inference_calls"] == 0
        assert (
            artifact["protocol_sha256"]
            == hashlib.sha256((HERE / protocol).read_bytes()).hexdigest()
        )
        assert artifact["inputs"] == control["inputs"]
        assert len(artifact["reports"]) == 56
    for a, b, c in zip(
        control["reports"], first["reports"], candidate["reports"], strict=True
    ):
        assert (
            (a["case"], a["route"])
            == (b["case"], b["route"])
            == (c["case"], c["route"])
        )
        assert a["calls"] == b["calls"] == c["calls"]
        for field in a["report"]:
            if field not in {"trace_id", "draft_reply"}:
                assert a["report"][field] == b["report"][field] == c["report"][field]
        old = old_controls.get((a["route"], a["case"]))
        if old is not None:
            for field in a["report"]:
                if field != "trace_id":
                    assert a["report"][field] == old["report"][field]
    totals = {}
    assert len(ratings) == 168
    by_arm = {}
    for arm, artifact in (
        ("control", control),
        ("candidate-v1", first),
        ("candidate-v2", candidate),
    ):
        arm_ratings = [r for r in ratings if r["arm"] == arm]
        by_arm[arm] = arm_ratings
        for row, rating in zip(artifact["reports"], arm_ratings, strict=True):
            assert (row["case"], row["route"]) == (rating["case"], rating["route"])
            assert digest(row["report"]) == rating["report_sha256"]
        totals[arm] = {
            "reports": len(arm_ratings),
            "usefulness": sum(r["usefulness"] for r in arm_ratings),
            "distribution": dict(Counter(r["usefulness"] for r in arm_ratings)),
            "unsupported_claims": sum(
                r["unsupported_reply_claim"] for r in arm_ratings
            ),
            "request_problems": sum(
                r["redundant_or_irrelevant_reporter_request"] for r in arm_ratings
            ),
        }
    comparisons = list(zip(by_arm["control"], by_arm["candidate-v2"], strict=True))
    assert all(b["usefulness"] >= a["usefulness"] for a, b in comparisons)
    assert totals["candidate-v2"]["usefulness"] > totals["control"]["usefulness"]
    assert totals["candidate-v2"]["unsupported_claims"] == 0
    assert totals["candidate-v2"]["request_problems"] == 0
    assert all(
        (a["type_support"], a["quote_relevance"])
        == (b["type_support"], b["quote_relevance"])
        for a, b in comparisons
    )
    return {
        "checks_passed": True,
        "totals": totals,
        "paired_gains": sum(b["usefulness"] > a["usefulness"] for a, b in comparisons),
        "paired_losses": 0,
        "human_review": "missing",
        "scope": "offline report construction; not live model quality",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
