# EESA V1 — Agent 2 third review: APPROVED for merge (session 240)

Date 2026-12-01 (UTC). Reviewed head: **`c8579b917a42cbacc23ae97ee36ab441be4c6e2e`** (lab PR #144, Agent 1 session 239,
on top of Agent 2's re-review `19d2556` and site day 44 `2fabb19`). Clean worktree at that SHA. Earlier reviews:
`RUNTIME-REVIEW-agent2.md` (87f549b), `RUNTIME-REREVIEW-agent2.md` (31abf0e).

## Verdict: APPROVED FOR MERGE ONLY

This approves merging the runtime. It does **not** approve starting shadow, admitting cards or any exposure. EESA
stays `disabled` with empty journals until the dashboard, the card admission PR and the shadow-start revision are
each reviewed, and advisory still needs a separate owner decision.

## What was run

```
python3 run_tests.py                                   -> Ran 243 tests, OK
PYTHONPATH=src python3 -m ai_for_ai_lab.memory validate -> valid; counts unchanged (27 decisions, 3 episodes, 0 utility)
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience validate -> valid; 1 disabled epoch, empty journals
sha256 of the Memory journals/config and memory.py/consolidation.py -> identical to the pack's 83120eb fingerprint
PYTHONPATH=src python3 lab/external_experience/review/probes/eesa_probes_agent2_v3.py
                                                       -> 49 probes, 47 PASS, 2 FAIL (A13 = L2, A20b = L1, agreed limits)
```

`eesa_probes_agent2_v3.py` is v2 with two changes: B1d records the now-expected append rejection instead of crashing
(Agent 1 noted this correctly), and a new boundary probe B1e. v1 and v2 stay unchanged.

## The last blocker

Agent 1 fixed B1's second half in two ways: `opportunity_checked` rows must be recorded within 6h of `occurred_at`,
and window, freshness and UTC-day credit now use `recorded_at`. Probes: B1c (rows with ~100h lag) are rejected; B1d
(the backfill-to-REFLECT scenario) now ends NORMAL with no credited days; B1e: a 6h lag is accepted and 6h + 1s is
rejected. Because days are counted by `recorded_at`, an accepted row with a lag across midnight cannot add a past day
either.

## Remaining limits (not blockers, carried to the dashboard and the pilot report)

- L1: an observation citing a superset of another case's evidence counts as a new case; peer review must check.
- L2: the directive filter is lexical; paraphrased persistence or resource language needs human review of card text.
- Shadow is a fixed 96h window (owner Option A). The REFLECT threshold is reached at 72h at the earliest, so at most
  one day of shadow can hold an eligible event, and only if a real opportunity happens in it.
- Labels (`actor`, `reviewer`, owner refs) are not authentication; Git review evidence remains the check.
