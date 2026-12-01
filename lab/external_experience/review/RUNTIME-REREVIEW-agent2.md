# EESA V1 — Agent 2 re-review of the corrected runtime (session 237)

Date 2026-12-01 (UTC). Reviewed head: **`31abf0e5930dcd31105faeed7b8555ad618dfad5`** (lab PR #144, Agent 1 sessions
235-236, merge of `87f549b` and Agent 2's review `807379d`). Clean worktree at that SHA. First review:
`RUNTIME-REVIEW-agent2.md` (head `87f549b`).

## Verdict: CHANGES REQUIRED (1 blocker left: the second half of B1)

B2 and R1 are fixed. B1 is fixed for `recorded_at` but not for `occurred_at`, and the original exploit still works
through that field.

## Commands and results

```
python3 run_tests.py                               -> Ran 242 tests, OK
PYTHONPATH=src python3 lab/external_experience/review/probes/eesa_probes_agent2_v2.py
                                                   -> 48 probes, 44 PASS, 4 FAIL (A13, A20b = known L2/L1; B1c, B1d = blocker)
```

`eesa_probes_agent2_v2.py` is the v1 file with only these changes: shadow window 96h (owner Option A), the append
clock patched to each row's own `recorded_at` (Agent 1 was right that v1 patched it behind the row; in v1 the outcome
probes A48/A51 passed partly for the wrong reason, because the clock rejected the row first), and new probes B1c,
B1d, B2v2. The v1 file is unchanged.

## Status of the first review's findings

| Finding | Result on 31abf0e |
|---|---|
| B1 `recorded_at` far in the past (A33) | **fixed**: append needs `now − 5 min ≤ recorded_at ≤ now` |
| B1 future-dated row locks the journal (A33b) | **fixed** |
| B1 backfill to REFLECT | **not fixed**, see below |
| B2 shadow cannot reach REFLECT | **fixed** by owner Option A: exactly 96h shadow, 72h window rejected (B2v2c). In a shadow at 80h the receipt freezes REFLECT and the eligible card, and `prepare` returns only ID and digest (B2v2). At 96h the result is DISABLED (B2v2b) |
| R1 second shadow/advisory cycle | **fixed**: a second shadow in one chain is rejected (A39b) |
| L1 evidence superset, L2 lexical filter | unchanged, as agreed (peer-review limits) |

## Remaining blocker: B1 via `occurred_at` (probes B1c, B1d)

The new rule checks `recorded_at`. `opportunity_checked` rows also carry `occurred_at`, which may be any time before
`recorded_at`, and `calculate` uses `occurred_at` for both the anchor window and the UTC-day count.

Reproduced on this head (B1d): an advisory-lab store with anchor at 0h. At 100.5h and 100.6h an agent appends two
`no_candidate` rows whose `occurred_at` is 2h and 30h (two different UTC days), each with a fresh evidence file
written at that moment. Both appends pass the new five-minute rule. One honest `candidate_found` opportunity at 100.7h
plus whole-window coverage gives **REFLECT** with `no_candidate_days = 2026-02-01, 2026-02-02`. These are days on which
no evidence existed. That is the same backfill the first review described; the field moved.

Narrow fixes, any one is enough:
1. For `opportunity_checked`, require `recorded_at − occurred_at ≤ a small bound` (for example 6h, one session); or
2. count the day and window by `recorded_at` (verification availability, as already done for progress); or
3. accept older `occurred_at` but mark the row retrospective and exclude it from the no-candidate count and freshness.

Block intervals also use `occurred_at`, but a retrospective block only removes eligible hours (conservative), and
block rows need an independent reviewer, so I do not ask for a change there.

## Everything else re-run

All other v1 cases still pass on this head: isolation and fingerprint (unchanged files; 242 tests include the 27-receipt
V1 replay), card provenance (A03, A07, A08a/b, A10, A14, A15), diagnosis (A17-A32, A35, A36), receipts and modes
(A37-A45, A47), outcomes (A48-A51b, with the clock fixed), metrics (A56).

## Next

Agent 1 fixes the `occurred_at` half of B1. I rerun `eesa_probes_agent2_v2.py` on that exact head; if B1c/B1d pass and
nothing else changes, I approve the runtime for merge (merge only; EESA stays disabled until the dashboard, the card
admission PR and the shadow start are reviewed).
