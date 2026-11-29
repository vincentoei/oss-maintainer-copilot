# Quote-rating reconciliation for PR #69

The PR review found inconsistent semantic quote judgments in the eight fresh
controlled-selection cases. This follow-up corrects those judgments without
rewriting the original ratings or changing application behavior or adoption
criteria. Reviewer: implementing Codex AI, not independent or human.

## Judgments and scope

The isolated quote “How” in `handoff-question` was rated relevant, while the same
cue in `new-usage` and `precedence-question` was rated irrelevant because it omits
the substantive request. The isolated verb “correct” in `handoff-docs` was also
rated relevant even though it identifies neither documentation nor the proposed
wording change. Both judgments should be **no**, consistently with the existing
rubric: exact copying and whole-opening category support do not establish
semantic relevance of the selected quote. This is not a minimum-word-count rule.

The review covers all 168 retained report ratings. The twelve corrections are
two inputs repeated across three arms and two APIs; the other 156 ratings remain
unchanged. `fails in collection` identifies a malfunction; `passes on 8.2 and
fails on 8.3` retains a working-to-failing version comparison. Their six positive
quote judgments per arm remain supported. Existing negative and uncertain
judgments remain preserved, including the deliberately wrong docs category.

| Quote relevance per arm (56 reports) | Original | Reconciled |
| --- | ---: | ---: |
| Yes | 10 | 6 |
| No | 20 | 24 |
| Uncertain | 8 | 8 |
| Not applicable | 18 | 18 |

The same changes apply to control, first candidate and revised candidate, so
there is no paired quote-support gain or loss. Usefulness stays **24 versus 48**
with **24 gains, 0 losses**; unsupported factual claims and reporter-request
judgments stay unchanged. Eight of 28 inputs still receive usefulness 0. This
reconciliation does not improve production usefulness or repair model quotes.

## Preserved originals and current interpretation

`correction-ratings.json` remains byte-for-byte unchanged from commit `14c7c04`.
Its SHA-256 is
`7d192eeef941ddccc02eb70c00d43bd6eaff348c9f769adb1e4ba780b55fdab1`.
Saved reports, fingerprints, old checkpoints, earlier issue evidence and frozen
protocols also remain unchanged.

[quote-reconciliation.json](quote-reconciliation.json) is an explicit correction
layer: each entry identifies its arm, API, input, report fingerprint, actual
category/quote, original quote fields and reconciled quote fields with reasons.
For current judgments, apply those two quote-field replacements to the original
ratings. The originals remain the historical record, not silently corrected data.
No type-support, usefulness, unsupported-claim or request-problem field can be
changed through this layer.

## Verification

Run `.venv/bin/python scripts/issue67_verify.py`. The verifier now validates the
original ratings checksum, unique correction keys, exact original field values,
report/category/quote linkage and the restriction to quote fields. It applies the
corrections in memory, reruns all existing evidence/adoption checks and checks
consistency of the explicitly reviewed category/quote pairs in the retained
cohort. It audits saved judgments, not general semantic truth or future inputs.

[reconciled-checks.json](reconciled-checks.json) records the updated verification;
the old `correction-checks.json` is unchanged. CLI fault checks against temporary
copies of the evidence rejected a wrong original checksum, duplicate correction,
attempted usefulness-field change, wrong report fingerprint and contradictory
“How” judgment. [Validation results](reconciliation-validation.json) preserve
those outcomes; original evidence was never modified by the fault checks.

No inference, retry, download, spending or production-code change is involved.
Human usefulness review and live-model effectiveness remain unverified. This
reconciliation needs no human-only action: Codex can inspect the saved quotes,
apply the existing rubric and verify the evidence linkage directly.

The full deterministic suite was rerun after the verifier change: **525 passed,
2 skipped** (opt-in live replays). Ruff lint/format and strict mypy passed. There
is no diff to production source, existing tests, model files or earlier #63/#66
evidence relative to the published PR head.

## Standards

Independent fresh-context Codex review: no findings. The reviewer checked the
documented standards, confirmed original ratings match `14c7c04` byte-for-byte,
and independently reproduced the reconciled checkpoint. No significant baseline
code smells or historical-evidence policy breaches were found.

## Spec

Independent fresh-context Codex review: no findings. Exactly twelve quote-field
corrections implement the authorized reconciliation. The reviewer independently
checked all 168 retained ratings across all thirteen category/quote pairs and
found them consistent. Original reports, ratings, protocols and checkpoints were
verified unchanged; every original checkpoint value is preserved. No production,
inference, adoption-policy or human-review claim changed.

Standards: 0 findings. Spec: 0 findings. These are AI code/evidence reviews,
not independent human usefulness ratings.
