# Reply usefulness: offline protocol

Declared before candidate implementation or report generation for issue #67.
Control base: main `324f00f`. Reviewer: implementing Codex AI; no human review.

## Expectations and review

A useful reply supplies a relevant next action, or appropriately abstains when
intent/evidence is insufficient. It must not request supplied details, repeat
requests, diagnose without evidence, promise a fix, or invent repository facts.
A quote establishes provenance, not the usefulness of the accompanying question.
Review these expectations against the issue before interpreting the results.

Score usefulness 0 (irrelevant, redundant, or no action on a clear request),
1 (appropriate restraint or partly useful action), 2 (relevant actionable reply
without redundant requests). Separately judge type support, quote relevance,
unsupported reply claims, and repeated/already supplied detail requests. Keep
uncertainty and older conflicting ratings; do not rewrite issue #63 evidence.

## One bounded candidate

When the existing reply menu is empty, use the existing opt-in drafting contract
to ask: “Could you share a minimal failing example with the exact command and
observed output?” Cite an exact submitted opening passage. Otherwise preserve
the control selections. This is an experiment-only deterministic drafting client,
not a prompt change, model evaluation, or production implementation.

Compare actual final reports from `/api/triage` and `/api/agent/triage` in-process.
Both arms use the unchanged `KeywordRuleModel` offline selector; the agent chooses
finish. Record requests, offered menus, outputs, and reports. Replay all twelve
public synthetic issue #63 inputs plus new complete, incomplete, unfamiliar bug,
docs, usage, ambiguous, and hook counterexamples. Do not fetch historical openings
or claim fresh held-out coverage. No external retrieval: inject pinned context,
saved documentation passages, empty issue results, and block network sockets.

Adopt only if both interfaces validate every report, candidate usefulness total
strictly improves, no case loses usefulness, no duplicate/irrelevant request is
introduced, and no unsupported claim appears. Existing provenance validators
must remain active. Any failed gate means reject the candidate; a negative result
completes this experiment without changing production behavior.

No inference experiment is proposed or authorized. Model calls, retries,
downloads, and spending caps are all zero. Any later inference requires a separate
freeze and explicit approval of exact requests/settings and call/output caps.

## Limits

These are investigator-designed inputs and attributed AI judgments. The control
is an offline selector, not a rerun of the selected local model. Agent tool
planning, browser behavior, external retrieval, and general model usefulness are
unverified. Existing deterministic tests cover production guardrails separately.
No new TDD seam is introduced: this ticket uses a reproducible evaluation harness
and the existing API/replay suites rather than adding new unit tests.
