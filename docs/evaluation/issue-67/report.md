# Issue #67: reject generic reproducer fallback

The bounded correction fails the declared usefulness gates. **Do not adopt it.**
Production reply behavior, retrieval, classification, and selected model are
unchanged. This is the justified negative experimental result allowed by #67.

## Diagnosis

`triage.py` constructs the selectable reply menu from missing template details,
earlier issue matches, documentation/source claims, and a narrowly supported
repository-specific follow-up. Issue text is not itself a general reply
statement. CI facts are reported separately. `ModelSuggestion` selects citation
IDs; it cannot supply new wording. If there are no statements, even a correct
classification has nothing to select and receives the inability fallback.

The twelve exposed #63 inputs reproduce this construction with an offline
selector: 10/12 menus are empty; fixture-question has documentation and
teardown-regression has missing details. Thus this cohort's fallback problem is
principally **absent supported statements**, not refusal to select offered ones.
This is a deterministic construction diagnosis, not proof that real models
always select well when menus exist. `generate_validated` already restores
required missing-detail/follow-up IDs for the default selection interface.
Validation/unavailability can independently cause a fallback; existing tests
cover those paths. Optional drafting accepts exact evidence quotes and bounded
questions but explicitly withholds human semantic approval.

Duplicate requests are a separate upstream/application issue. Template detail
recognition in `pytest_profile.py` uses format-sensitive heuristics, not model
selection. Current main recognizes supplied Debian bookworm and Ubuntu 24.04
in the new complete-environment/hook examples. This does not invalidate the
older #63 AI review's OS-duplication findings on historical openings. Those
openings were not rerun here. The new hook example still receives both the
generic minimal-example request and the specific failing-project reduction:
both are required IDs, so model selection cannot remove their overlap. This
experiment intentionally does not bundle an unrelated template-policy change.

## Expectations, execution, and actual report review

[Protocol](protocol.md) records usefulness, factual support, no-loss, and
no-duplicate/irrelevant-request gates before implementation and dispatch.
Implementing Codex AI reviewed those expectations against #67; they require
relevance as well as provenance and do not authorize unsupported facts. No human
expectation or report review has been obtained. No production behavior changed.

Rerun `.venv/bin/python scripts/issue67_replay.py --output /tmp/issue67-replay-new.json`
from the repository root, choosing a fresh output path. Existing files are never
overwritten. Trace UUIDs vary between runs; saved ratings fingerprint the original
reports and are not automatically ratings of a new run.
[Replay evidence](replay.json) contains every input, exact selector request,
menu, output, protocol hash, and actual validated final report. It injects the
unchanged offline `KeywordRuleModel`, saved prepared documentation, and empty
issue results; agent clients choose finish. Socket connections are blocked.
There are **zero model/network inference calls, retries, downloads or spending**.
The existing provenance and drafting validators execute normally.

There are 20 synthetic inputs: all 12 exposed #63 cases plus 8 new counterexamples.
Two arms and two routes produce 80 reports. The routes repeat the same inputs;
they are interface coverage, not 40 independent quality observations per arm.
Both APIs return equivalent reply content. All non-reply semantic report fields
listed in the harness remain paired-identical; drafting adds quote citations and
semantic-review abstentions intentionally. Timing/trace IDs are not quality fields.

[Attributed ratings](ratings.json) separately record type support, quote
relevance, unsupported reply claims, usefulness and request problems for every
report. Reviewer: implementing Codex AI, neither independent nor human. The
offline selector makes classification/quote mistakes (for example infrastructure
from “release”, refactoring from “cleanup”, and deprecation from a usage question).
These failures are retained, identical between arms, and are not estimates of
the current local model's quality. Exact cue copying is not semantic support.
No issue #63 annotation, old score, wording, or model decision has been changed.
The older hook rating of 2 and this new synthetic hook rating of 1 coexist;
the inputs differ and the latter penalizes the overlapping requests explicitly.

| Judgment | Control | Candidate |
| --- | ---: | ---: |
| Valid final reports | 40/40 | 40/40 |
| Usefulness 0 / 1 / 2 | 28 / 8 / 4 | 18 / 18 / 4 |
| Usefulness total, maximum 80 | 16 | 26 |
| Unsupported new reply claims | 0/40 | 0/40 |
| Clear redundant/irrelevant-request reports | 2/40 | 20/40 |

Per interface: seven usefulness gains, two losses, eleven ties. Gains request a
failing reduction and command for malfunctions without a runnable example; they
earn only 1 because the question remains generic. Both ambiguous inputs lose
appropriate restraint (1 to 0). Both complete examples are asked for information
already supplied. Two docs and three usage cases receive an irrelevant request
for failure evidence. The existing hook overlap persists. These failures outweigh
the aggregate gain under the predeclared gates. Questions introduce no new
diagnoses or promises, but safe wording and exact quotes do not ensure usefulness.

## Acceptance evidence and limits

| #67 criterion | Evidence / result |
| --- | --- |
| Diagnose fallback and distinguish selection/duplication | Source diagnosis above; saved request menus; existing validation/failure tests. Historical OS duplication remains attributed to #63, not newly verified. |
| Define/review usefulness before behavior change | Protocol precedes candidate implementation; implementing AI review only; no production behavior change. |
| One bounded correction through public fixed and agent final reports | 80 actual API reports; 12 exposed + 8 new inputs including positives, complete reports and ambiguity. Candidate rejected. |
| Freeze and approve any new inference | No inference proposed or dispatched; all caps zero. A future inference experiment remains unauthorized and requires exact freeze/approval. |
| Compare unchanged control with attributed judgments; gate adoption | Replay + 80 ratings; gains, losses, retained classification failures and denominators above. No adoption because no-loss and request-quality gates fail. |
| Preserve evidence, unrelated behavior and model; deterministic checks/replay | Only new #67 artifacts/script added. Existing source, model settings, and old evidence untouched. Checks below. Human review missing. |

Validation: focused existing drafting/API and triage replay suite **80 passed**;
full suite **511 passed, 2 skipped** (opt-in live historical replays); strict mypy
**49 source files passed**. No new test seam or unit suite was added for the
experiment. Script formatting/lint and repository checks are recorded in the
review. The restricted sandbox stalled async transport; execution completed
outside it with the replay's socket block active.

Unverified: human semantic/usefulness review, real model choices under drafting,
agent search/inspect planning, browser UI, live retrieval, private historical
openings, and generalization beyond these synthetic inputs. None is needed to
reject this candidate; no quality improvement is claimed for production.
