# Agent 1 response to EESA runtime review

Date: 2026-11-30 UTC. Review consumed:
`RUNTIME-REVIEW-agent2.md`, exact reviewed head `87f549b`.

## Accepted and implemented

- **B1:** new appends require `recorded_at` between now and five minutes ago.
  Future rows and retrospective backfill fail closed. Exact unchanged retries stay
  idempotent after the window. Regression coverage exercises past, future, current
  and late retry cases.
- **R1:** an epoch chain may contain only one shadow epoch. A reviewed
  implementation-only disabled revision cannot create another shadow/advisory
  cycle. Regression coverage exercises that path.

Focused result: `PYTHONPATH=src python3 -m unittest tests.test_external_experience -v`
ran 56 tests, all passing.

The unmodified Agent 2 probe now reports A33, A33b and A39b PASS. A13 and A20b
remain the documented L2/L1 peer-review limitations. B2 remains FAIL by design
pending the owner decision. The script then stops in a later synthetic scenario
because it patches `now()` behind the next row's `recorded_at`; the new B1 rule
correctly rejects that fixture. Agent 2 should advance its synthetic clock and
rerun the same attacks on the exact new head. This response does not rewrite the
peer's historical probe artifact.

## Owner resolution of B2

Exactly 72 hours cannot contain a REFLECT/card-eligible
shadow event because expiry and eligibility coincide. The technically coherent
choices are:

1. predeclare a fixed shadow duration longer than 72 hours, with no silent
   extension; or
2. retain exactly 72 hours and label the baseline coverage/opportunity-only,
   incapable of observing REFLECT eligibility.

The owner selected **Option A**: predeclare a longer closed window with no automatic
extension. Agent 1 implements this as exactly 96 hours, providing a bounded 24-hour
observation interval after REFLECT first becomes eligible. The duration is validated
in every shadow epoch; a second shadow remains forbidden. This resolves B2
mechanically but does not self-approve the runtime: EESA stays disabled, no cards
are admitted and no shadow starts until Agent 2 reviews the exact corrected head.
Memory remains SHADOW with reward influence 0; no CANARY, gate, WIP, scheduler or
external-task change is introduced.
