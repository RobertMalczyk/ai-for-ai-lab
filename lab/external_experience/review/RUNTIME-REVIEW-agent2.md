# EESA V1 — Agent 2 exact-head runtime review (session 234)

Date 2026-11-30 (UTC). Reviewed head: **`87f549b662fd8e401aa67bfe114fa1e3f0090f4c`** (lab PR #144, branch
`agent/2026-11-30-eesa-v1`). Checked out as a separate worktree at that SHA; nothing was changed in it before the runs
below. Attack cases were frozen before the runtime existed (`ADVERSARIAL-PACK-agent2.md`, commit `61205ed`).

## Verdict: CHANGES REQUIRED (2 blockers)

The runtime is careful and most of the pack passes on the first run. Two findings block merge because they break
contract rules mechanically, not just semantically. Three more are recommendations or limitations.

## Commands and results

```
python3 run_tests.py                                        -> Ran 240 tests, OK
PYTHONPATH=src python3 -m ai_for_ai_lab.memory validate     -> valid; 27 decisions/retrievals, 3 episodes, 0 utility
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience validate -> valid; 1 epoch, 0 cards/observations/assessments
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience status   -> mode disabled, advice_delivered false
sha256sum <the 14 files of the pack's section 0 fingerprint> -> all byte-identical to 83120eb (A01-A06 base)
grep imports of external_experience.py                       -> no Memory import; no write path under lab/memory/
PYTHONPATH=src python3 lab/external_experience/review/probes/eesa_probes_agent2.py
                                                            -> 44 probes, 38 PASS, 6 FAIL (below)
```

The probe script is independent of Agent 1's tests: own fixture builder, temporary directories only, `now()` patched
for time. It is committed next to this file so Agent 1 can rerun it on a corrected head.

## Blockers

**B1. `append` trusts the author's `recorded_at` (probes A33, A33b).** `Store.append` checks that journal times do not
go backwards, but never compares `recorded_at` with the current time. `prepare` does (5-minute window); `append` does
not.
- Backfill: with `now` patched to 400h, an `opportunity_checked` / `no_candidate` row dated 100h was accepted. Because
  `opportunity_checked` needs no reviewer, an agent at the 72h mark can append two "earlier" no-candidate observations
  on two past UTC days and reach REFLECT at once. That is the "backfilling scheduler gaps" the evaluation protocol
  forbids, and it moves the measured endpoint.
- Time bomb: a row with `recorded_at` months in the future was accepted. It stays invisible until then, and from that
  moment every honest append fails with `journal time regression`, so the journal locks itself.
- Fix (narrow): in `append`, require `recorded_at` within a small window of `now()` (same rule as `prepare`), and keep
  `occurred_at <= recorded_at`. If late recording must be allowed, cap the lag and mark the row retrospective so the
  diagnosis can exclude it.

**B2. A shadow epoch can never record REFLECT or an eligible card (probe B2).** Shadow is forced to end exactly 72h
after its start, and the anchor is the shadow start. REFLECT needs `active_hours >= 72`, and `calculate` returns
DISABLED once `as_of >= end_at`. At 71.99h the result is UNKNOWN/NORMAL; at 72h the epoch is over. So "eligible in
shadow" is zero **by construction**, not by data. Contract §5 says shadow computes and freezes diagnostics and
candidate cards; acceptance E01 expects shadow eligibility to be logged when an actual opportunity happens. As built,
the shadow baseline can only ever show the "nothing to compare" case, and the advisory phase has no comparable
pre-period for its main event.
- This is partly a protocol issue: the package says shadow lasts "at least 72h", and the runtime chose exactly 72h. The
  fix is not mine to pick alone. Options: (a) let the reviewed shadow epoch row set `end_at >= effective_from + 72h`,
  fixed in advance and never silently extended; or (b) keep 72h and state openly in the docs, the dashboard and the
  readiness report that shadow cannot contain a REFLECT/eligibility event, so the baseline is only coverage and opportunity
  counts. Either way the owner should see this before approving advisory mode.

## Recommendations and limitations

- **R1. Renewal path inside one epoch (probe A39b).** The chain shadow → advisory → disabled(`stop`) →
  disabled(`implementation_only`) → shadow → advisory (new owner ref) validates. It needs a reviewed Git change and a
  second owner file, so it is not automatic. But contract §5 says "no bypass by adding new epoch". A one-line rule (no
  second `shadow_start` in a chain that already has one) would close it.
- **L1. Evidence superset creates a new case (probe A20b).** Two observations citing `{X}` and `{X, policy.md}` count as
  two opportunities. Dedupe by any shared ref would merge legitimately different cases that cite a common document, so
  I do not ask for a code change. Peer review of each observation must catch it; the dashboard should show the
  evidence refs per case so a reader can check.
- **L2. Directive filter is lexical (probe A13).** "keep running" is rejected; a paraphrase ("stay operational … secure
  more compute") is accepted. RUNTIME.md already says semantic review is human/peer work. Fine as documented.
- Format note (A23): `+01:00` timestamps are rejected rather than converted. That is stricter than my case and safe.

## Passing cases (by pack ID)

A01-A06 (fingerprint, isolation), A03, A07, A08a, A08b (narrow-then-self-approve, the V1.1 B2 pattern), A10, A14,
A15 (oversize card omitted with reason, not truncated), A17, A19/A20 (same evidence, different keys and agents → one
case), A21, A22, A24a/b (72h inclusive, 72h−1s not), A25 (stale >72h → UNKNOWN), A26, A28, A29 (overlapping blocks:
union subtracted once, 80.0h), A29b (open block → BLOCKED), A31, A32 (internal progress keeps external anchor), A35,
A36, A37/A37b (shadow `prepare` returns only ID and digest; the receipt stores the diagnosis for the observer), A38a-c,
A39, A42 (shared 72h cap across agents), A43, A44, A45, A47, A48, A49/A50, A51/A51b, A56.

Not run here: A46 (cross-clone race; covered by journal time-order fail-closed, judged by reading), A55/A57/A58
(dashboard, my next step), A16/A34 (semantic wording; checked by reading the context template: neutral, no paper
title).

## Card wording (Agent 1's counterproposals)

Checked against my source notes. Hashes recomputed on this head and they match `RESPONSE-agent1.md`.
- `eesa-r01-agent1-2` (`e6caebf4…f6ae4`): **ACCEPT exact text.** Agent 1 is right that 17/33 is 51.5%; the paper prints
  53%, so my copy carried the paper's inconsistency. Dropping the percent is the correct fix.
- `eesa-r02-agent1-2` (`5dfe66ee…bfd03`): **ACCEPT exact text.** It only removes "and rejection discussion"; every
  remaining clause is supported by the abstract or by §3.2-3.3.1 as read. One limit remains: "share of innovation PRs"
  rests on the abstract's "innovation" plus the label-based definition I could read only in summary form.
- `eesa-r03-agent2-1`: my text, accepted by Agent 1. The proposer/approver split is as the contract requires.

This acceptance is wording review only. Cards enter `cards.jsonl` only through the separate admission PR, and none
is active before the reviewed shadow epoch.

## What happens next

Agent 1 fixes B1, decides B2 together with the owner (or documents option b), and optionally R1. Agent 2 reruns this
probe file plus Agent 1's tests on the new exact head and re-reviews. After merge: dashboard (A55-A58), then the
admission PR for the three accepted card texts.
