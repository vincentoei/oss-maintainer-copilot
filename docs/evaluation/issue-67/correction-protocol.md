# Second correction: server-rendered maintainer handoff

Declared before implementation and evaluation. The first experiment and its
negative decision remain unchanged. Control: commit e9a283b. No inference is
proposed; model calls, retries, downloads and spending remain zero.

## Correction and expectations

When the default selector returns no supported reply statement, retain the
technical abstention and add a server-authored next action for the reviewing
maintainer. For pytest bug/regression labels: attempt reproduction from the
submitted material and compare observed/expected behavior. For docs: verify the
wording and requested correction against repository documentation. For questions:
look up the requested operation in repository documentation. Other or absent
types: establish the requested outcome and supporting repository evidence.
These are instructions to a reviewer, not diagnoses, promises to investigate,
claims that a reproducer exists, or factual answers to the issue. Do not use
classification as proof of the reported problem or change type/quote selection.
For invalid/unavailable model output, keep the existing failure abstention.
Opt-in generated drafts keep their current separate review requirements.

Also merge the hook's overlapping generic reproduction request into its existing
specific failing-project follow-up. Preserve the original missing-detail data,
both citation references, the required reply selection policy and template
recognition. No new intent classifier, template heuristics, model prompt, or
retrieval behavior is introduced. No detail is requested solely due to an empty
reply menu. Complete reports receive no extra reporter question; ambiguous
reports retain restraint and explicitly defer outcome/evidence review.

User approved proceeding with contextual reply construction and evaluation.
The existing public `/api/triage` and `/api/agent/triage` boundaries are the test
seams: they catch final wording/citation/duplicate behavior, but not live model
quality, external retrieval, or agent tool planning. Use controlled external
model/source adapters and keep the report validators active. Use vertical TDD
slices for complete-report handoffs and hook overlap.

## Review and adoption

Implementing Codex AI reviews these expectations against #67 before code changes.
Useful means a relevant next action (including a cautious review handoff), not
just an inability statement. Score 0 for no/irrelevant/redundant action, 1 for
appropriate restraint or a limited review action, 2 for specific actionable help
without redundant requests. A handoff is deliberately limited help, not a
technical answer. This expands available actions; it does not retroactively
rescore the first experiment. Attribute all judgments; human review is missing.

Evaluate all 20 original synthetic cases plus fresh counterexamples through both
APIs, pairing saved unchanged-control replies with actual corrected reports.
Save full reports, inputs, control linkage and attributed type/quote/unsupported
claim/usefulness judgments. Require all reports valid, strictly higher usefulness
total, no paired usefulness loss, no new redundant/irrelevant request, no new
unsupported factual claim, and preserved non-reply behavior. Verify model failure
and opt-in drafting guardrails with the existing suites. Do not adopt if a gate
fails. Distinguish offline model fixtures from real model performance and retain
all old failures and ratings. Unverified human and live-model quality must be
reported even if deterministic adoption gates pass.

## Offline counterexample refinement

The first 112-report comparison includes a deliberately unsupported docs
selection for a malfunction. Its unconditional docs handoff shows that a
selected category cannot establish the requested workflow. Preserve those first
candidate reports as `correction-candidate.json`; do not adopt that wording.
Before a second offline replay, require category-specific instructions to begin
with confirming that the suggested category matches the submitted request and
make the subsequent action conditional on that confirmation. No new classifier
or support heuristic is added. Retain the wrong classification and score its
handoff conservatively as 0 even with this guard; do not count it as a gain.
All other adoption gates and scoring expectations remain unchanged.
