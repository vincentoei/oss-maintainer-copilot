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


def reconciled_ratings():
    """Apply only explicitly reviewed quote changes; retain the original ratings."""
    ratings_path = HERE / "correction-ratings.json"
    original_bytes = ratings_path.read_bytes()
    ratings = json.loads(original_bytes)["ratings"]
    reconciliation = read("quote-reconciliation.json")
    assert reconciliation["schema_version"] == 1
    assert reconciliation["original_ratings_file"] == ratings_path.name
    assert (
        reconciliation["original_ratings_sha256"]
        == hashlib.sha256(original_bytes).hexdigest()
    )
    by_key = {(r["arm"], r["route"], r["case"]): r for r in ratings}
    assert len(by_key) == len(ratings)
    seen = set()
    for change in reconciliation["changes"]:
        key = (change["arm"], change["route"], change["case"])
        assert key not in seen
        seen.add(key)
        rating = by_key[key]
        assert rating["report_sha256"] == change["report_sha256"]
        assert (
            set(change["original"])
            == set(change["reconciled"])
            == {"quote_relevance", "quote_reason"}
        )
        assert change["original"] == {
            field: rating[field] for field in change["original"]
        }
        assert change["reconciled"]["quote_relevance"] in {
            "yes",
            "no",
            "uncertain",
            "not_applicable",
        }
        assert change["reconciled"]["quote_reason"].strip()
        rating.update(change["reconciled"])
    assert len(seen) == reconciliation["review_scope"]["changed_report_ratings"]
    assert len(ratings) == reconciliation["review_scope"]["reviewed_report_ratings"]
    return ratings, reconciliation


def verify():
    control = read("correction-control.json")
    candidate = read("correction-candidate-v2.json")
    first = read("correction-candidate.json")
    ratings, reconciliation = reconciled_ratings()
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
    for change in reconciliation["changes"]:
        artifact = {
            "control": control,
            "candidate-v1": first,
            "candidate-v2": candidate,
        }[change["arm"]]
        report = next(
            row["report"]
            for row in artifact["reports"]
            if (row["route"], row["case"]) == (change["route"], change["case"])
        )
        assert report["issue_type_quote"] == change["selected_quote"]
        assert report["issue_type"] == change["selected_category"]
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
    # Check the explicitly reconciled pairs across this retained cohort. This
    # audits saved judgments; it is not a general semantic scoring rule.
    reviewed_pairs = {
        (c["selected_category"], c["selected_quote"]) for c in reconciliation["changes"]
    }
    by_category_quote = {}
    for arm, artifact in (
        ("control", control),
        ("candidate-v1", first),
        ("candidate-v2", candidate),
    ):
        for row, rating in zip(artifact["reports"], by_arm[arm], strict=True):
            pair = (row["report"]["issue_type"], row["report"]["issue_type_quote"])
            if pair in reviewed_pairs:
                by_category_quote.setdefault(pair, set()).add(rating["quote_relevance"])
    assert all(len(judgments) == 1 for judgments in by_category_quote.values())
    return {
        "checks_passed": True,
        "totals": totals,
        "paired_gains": sum(b["usefulness"] > a["usefulness"] for a, b in comparisons),
        "paired_losses": 0,
        "human_review": "missing",
        "scope": "offline report construction; not live model quality",
        "quote_reconciliation": {
            "changed_report_ratings": len(reconciliation["changes"]),
            "original_ratings_sha256": reconciliation["original_ratings_sha256"],
            "category_quote_consistency": "passed for this retained cohort",
            "quote_relevance_by_arm": {
                arm: dict(Counter(r["quote_relevance"] for r in arm_ratings))
                for arm, arm_ratings in by_arm.items()
            },
        },
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
