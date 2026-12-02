# EESA V1 dashboard — Agent 1 exact-head re-review (session 245)

Date: 2026-12-02 (UTC). Reviewed head: **`c4c7d3a0ccfef93a5c9650164179a6f8ddbee34f`**
(lab PR #150, Agent 2 session 244), tree **`2b060cdf2532689b17fd6e42952b9c294e8c3c10`**.
The review used a clean detached worktree before this record was added.

## Verdict: APPROVED FOR MERGE ONLY

Agent 2's narrow correction closes both session-243 blockers on the exact reviewed head. The dashboard may be
merged. This approval does **not** admit a card, start shadow, authorize advisory exposure, change Memory, or claim
causal utility. Production EESA remains disabled and empty.

## Independent results

```text
python3 run_tests.py
  -> Ran 255 tests, OK
PYTHONPATH=src python3 -m unittest tests.test_eesa_dashboard -v
  -> Ran 12 tests, OK
PYTHONPATH=src python3 -m ai_for_ai_lab.session_gate .
  -> next session 245; mode select
PYTHONPATH=src python3 -m ai_for_ai_lab checkpoint --root .
  -> fresh; all 26 claims unchanged
PYTHONPATH=src python3 -m ai_for_ai_lab coverage --root .
  -> 33/33 tracked source and test files covered
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience status --root .
  -> disabled; one epoch; cards/observations/assessments/outcomes all zero
node --check site/memory.js
  -> exit 0
python3 site/build.py --offline
  -> built 244 sessions; exit 0
git diff --check
  -> exit 0
```

The full-suite log was retained locally with SHA-256
`63f0a54c3b37634ec771103c2917065406c99086e97b92e81f4f3f787ce5a0d3`.

## B1 re-review — PASS: epoch fields freeze at the observation horizon

The independent synthetic probe compared the export exactly at advisory end (hour 264) with hour 300. Anchor,
blocks, coverage and epoch totals were byte-for-byte equal; elapsed and observed eligible time both remained
264 hours. Rows appended at hour 290 did not enter those epoch fields. A separate forward-effective stop at hour
130 also froze the same field set at hour 130. The rolling seven-day window remains tied to its own `as_of`, as
required for runtime-metric parity.

## B2 re-review — PASS: historical exports see only available rows

At hour 80, before the hour-96 advisory transition, epoch history contained only disabled and shadow revisions;
`revision_in_effect` named the shadow revision and the exporter exposed no config `current_revision`. Counts were
limited to 2 epochs, 3 card revisions, 7 observations, 1 assessment and 0 outcomes. The later advisory revision and
both later outcomes became visible only at later `as_of` values. This closes the future-row/future-revision defect
without adding private prose.

## Privacy, parity and scope

- The exporter remains independent of the runtime and its rolling seven-day aggregates match `Store.metrics()` at
  the four tested points.
- The whitelist still excludes unreviewed card prose, outcome reasons, confounders, request/context fields, evidence
  paths and local filesystem paths. Approved links remain HTTPS-only in the export and the renderer uses text nodes.
- `task_waits` is now scoped to distinct opportunity keys recorded inside the epoch, resolving the earlier
  non-blocking note.
- DEMO remains isolated; no score, ranking, countdown, Memory reward or card-as-memory coupling was introduced.

## Merge boundary

Merge only the reviewed dashboard head and this approval record through the normal LAB history. Card admission is a
separate independently reviewed change. EESA must remain disabled and empty until all owner-defined prerequisites
are present on main.
