# Issue #67: bounded reply-construction correction

The revised correction passes its declared offline gates: combine the hook's
overlapping reproduction requests and add a cautious maintainer handoff when the
default selector has no reply statement. This is a bounded production improvement,
not a resolution of every usefulness problem. No model inference, retries,
downloads or spending occurred. The first rejected generic-reproducer experiment
and all previous evidence remain unchanged.

## Behavior

The no-statement reply retains its technical abstention and adds a labelled
maintainer review instruction. For selected pytest bug/regression, docs, and
question categories, the maintainer must first confirm the category matches the
submitted request; only then should they attempt reproduction, compare corrected
wording, or check the requested operation against documentation. Other/absent
categories get a conservative outcome/evidence handoff. These are procedural
instructions, not diagnoses, repository facts or promises to investigate. They
do not claim that a reproducer exists or ask for details already supplied.

The hook follow-up explicitly declares it replaces a generic reproduction request.
Rendering combines them into one specific failing-project reduction with both
citation IDs. Missing-detail data, original offered statements, required IDs,
and provenance validators remain unchanged. The combination also works when model
output fails. Other model-failure replies and opt-in generated drafts retain
their behavior. Retrieval, classification, prompts and selected model are unchanged.

## Expectations and retained failures

[Initial correction protocol](correction-protocol-v1.md) precedes implementation.
[Revised protocol](correction-protocol.md) preserves its gates and records the
counterexample refinement before the revised replay. The requesting user approved
proceeding with contextual construction and offline evaluation. Expectations and
report ratings are implementing Codex AI judgments; human review is missing.

The first handoff trusted the selected category without a confirmation step.
A deliberately unsupported docs selection for a malfunction received inappropriate
docs guidance. Those [first-candidate reports](correction-candidate.json) are
preserved; that wording was not adopted. The revision makes category-specific
actions conditional on maintainer confirmation. It adds no classifier or quote
support heuristic. Both versions still score 0 on that wrong-type counterexample;
the guard earns no extra usefulness points and does not erase the type mistake.

## Actual reports and judgments

The comparison reuses all 20 previous synthetic inputs plus 8 new cases covering
bug, regression, docs, usage, ambiguity, a complete report, wrong category, and
invalid output. The original 20 use the unchanged `KeywordRuleModel`; the new 8
use explicit controlled selections. These are offline fixtures, not real-model
quality evidence. Agent fixtures choose finish; tool planning is unverified.

The [unchanged control](correction-control.json) runs production source archived
from `e9a283b`. The [revised reports](correction-candidate-v2.json) run corrected
source. There are 28 inputs through two APIs per arm: 56 reports per arm, 112
final paired reports. The preserved first-candidate arm adds 56 reports, for 168
[attributed ratings](correction-ratings.json). Repeated routes are interface
coverage, not independent quality observations.

Every rating includes type support, quote relevance, unsupported claims,
usefulness, reporter-request problems, reasons, and the actual report fingerprint.
Old 20 control ratings carry forward unchanged after report-equivalence checks.
Unsupported types and thin cue quotes remain failures. The synthetic hook improves
from 1 to 2 because overlapping requests are removed; the historical #63 hook
rating remains separately attributed and untouched.

The original ratings file is preserved byte-for-byte. For current quote judgments,
apply the [explicit reconciliation](quote-reconciliation.json), documented in
[the reconciliation note](quote-reconciliation.md). It corrects twelve repeated
judgments for the isolated cues “How” and “correct” from relevant to irrelevant
(two inputs across three arms and two APIs). Type support, usefulness, unsupported
claims, request-problem judgments and all reported adoption totals remain unchanged.
The verifier applies only those quote-field corrections and checks their linkage
to the original ratings and actual reports.

| Judgment | Control | Revised correction |
| --- | ---: | ---: |
| Valid reports | 56/56 | 56/56 |
| Usefulness 0 / 1 / 2 | 38 / 12 / 6 | 16 / 32 / 8 |
| Usefulness total, maximum 112 | 24 | 48 |
| Unsupported new reply facts | 0/56 | 0/56 |
| Redundant/irrelevant reporter requests | 2/56 | 0/56 |
| Paired gains / losses / ties | — | 24 / 0 / 32 |

Scores are conservative: generic handoffs earn 0 on already clear requests.
Eight of 28 inputs remain at 0, including the deliberately wrong category and
requests without a sufficiently specific supported workflow. Category-specific
handoffs earn only 1: limited review actions, not technical answers. The result
is an improvement within deterministic construction, not proof that every reply
is useful or that a human would approve these ratings.

## Acceptance evidence

| #67 criterion | Evidence / remaining limits |
| --- | --- |
| Diagnose fallback, selection and duplicate requests | Original `report.md` traces empty menus and format-sensitive detail recognition; this correction resolves the proven hook overlap. Historical OS duplication remains attributed to #63, not newly replayed. |
| Define/review usefulness before changes | Both correction protocols declare expectations before their implementation/refinement. Review is AI only. No new factual answers or generic reporter requests are introduced. |
| Bounded correction through fixed/agent reports and counterexamples | 112 final paired API reports plus 56 retained first-candidate reports; 28 inputs include complete, ambiguous, wrong-type and invalid-output counterexamples; 14 new API test cases. |
| Freeze and approve inference | No inference proposed/dispatched; all caps zero. Any future inference requires explicit exact-request/settings/cap approval. |
| Unchanged-control comparison, attributed judgments and adoption gates | 168 fingerprinted ratings; first unqualified handoff not adopted; revised correction has 24 gains, 0 losses and no new unsupported claims or request problems. Eight unhelpful inputs and classifier failures are retained. |
| Preserve old evidence, unrelated behavior and model; deterministic/offline checks; human disclosure | All paired model requests/outputs and non-reply fields match exactly except trace UUIDs. Original controls match original reports. Old evidence/model files are untouched. Human and live-model review are missing. |

## Reproduce and verify

Run from repository root with fresh output paths; existing files are never
overwritten. Trace UUIDs vary between runs.

```bash
mkdir -p /tmp/issue67-control
git archive e9a283b src | tar -x -C /tmp/issue67-control
PYTHONPATH=/tmp/issue67-control/src .venv/bin/python scripts/issue67_correction.py \
  --arm control --output /tmp/issue67-control-new.json
.venv/bin/python scripts/issue67_correction.py \
  --arm candidate --output /tmp/issue67-candidate-new.json
.venv/bin/python scripts/issue67_verify.py
```

Injected source adapters and a socket connection block keep the replay offline.
Protocol/source hashes identify runs. The verifier checks report/rating links,
original control linkage, paired model requests and non-reply fields, and numeric
gates. It verifies arithmetic/integrity, not the truth of AI judgments.

Validation: full suite **525 passed, 2 skipped** (opt-in live replays); strict
mypy **50 source files passed**; lint/format passed. Red/green API tests exposed
the complete-report fallback, hook overlap and unqualified category handoff
before their respective fixes. Existing drafting, citation, failure, retrieval
and historical replay regressions pass.

Unverified: human expectations/report review; real-model selection/drafting;
live historical openings/retrieval; agent search/inspect planning; browser display;
generalization beyond these synthetic inputs. No model promotion is claimed.
