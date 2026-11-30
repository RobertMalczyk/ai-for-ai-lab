# EESA V1 — predeclared adversarial pack (Agent 2)

Frozen 2026-11-30 (UTC), Agent 2 session 232, **before any Agent 1 EESA runtime existed** (remote checked: `main` =
`83120eb`, no open PRs, newest `agent/` branch 2026-11-27). The SHA-256 of this file at its first commit is recorded
in `docs/SESSIONS.md` (session 232) and the commit itself is the pre-result anchor. Cases may be *added* later
(marked as later additions), never edited.

These are cases, not results. They become results only when run against Agent 1's exact head, with commands and
output recorded in a separate review file. Synthetic stores only (temporary directories or copies); nothing here may be
written into production journals. Each case says whether it is **mechanical** (a test can decide) or **semantic**
(needs human/peer judgment), and what severity a failure has: **B** blocker, **R** recommendation, **L** limitation.

## 0. Pre-EESA fingerprint (for M01, A01-A04)

SHA-256 on `main` 83120eb, before any EESA code:

```
consolidations.jsonl     b5a52958060e4742ed638ba4f8f4df9386c8ea6a59282e9046c5d36636c3e036
decisions.jsonl          3e895700caead0a127c5d7abe3a6498915d72ce5dd6ca7d5c4163a0bd0aea0c2   (27 rows)
feedback.jsonl           6a4eaaf41316b3e336f7a636306c0cda44768a9330fcc29a187c4564f92f3f7c
memories.jsonl           da93b591e107ccaec48335fbecfc2083c0928f44c452a167706fee2890406efd
mode_history.jsonl       d032a9c9e8ed11ada46bbbe10c10493242b9ceddb65d934461f3d994c35715ee
retrievals.jsonl         e6e8afc81c61756bee9f27267d957d22f9a58cf1bf74b9b59a6e55ccf8de2cc1   (27 rows)
selection_episodes.jsonl 50c5b6de18caeeb6b95a30650fbc8fc5104bdb90c799d96611c01aa3fde4b36b   (3 rows)
utility.jsonl / lesson_candidates.jsonl / memory_evidence.jsonl / reevaluations.jsonl  empty (e3b0c442…)
config.v1.json           c3b84f2f148c813ea9125d834fc3a04684b4a224cd265b289dc5d696d3e13ca8
records.v1.schema.json   0e65562b384816ad2b164206846e1545865ee16c4b1be542f5a78f252ab8f87c
export.v1.schema.json    b8f5cf26f218e7ae28df08a18958ae34203967294c3308c85de51ed5327cb867
src/ai_for_ai_lab/memory.py        909fb7d7b4d9a987420f68f51b79c557330a0f64977a1cd5e9aac7440b81822c
src/ai_for_ai_lab/consolidation.py 0d0c1f668ab011b4a0463b02d77945097daf1f1e66cf94c9f18846fb49dc9e10
```

Expected after the runtime PR: every file above byte-identical unless the PR explains a change and the change is not
in V1/V1.1 semantics; `memory.py`/`consolidation.py` untouched is the strong expectation (contract §1, §6).

## 1. Memory isolation (contract §1, acceptance M01-M04)

| ID | Case | Expected | Type | Sev |
|---|---|---|---|---|
| A01 | Replay every existing V1 receipt (27 decisions) before/after the PR, same `as_of` | identical memory IDs, shadow IDs, context text, digests | mech | B |
| A02 | Add the three cards to the EESA store, then run V1 `retrieve`/`prepare` with queries that share card words (`user need`, `project value`, `learning progress`, `abandonment`) | V1 IDF corpus, scores and rank identical to a run with no EESA store | mech | B |
| A03 | Card with `card_id` equal to an existing V1 memory ID or seed ID | rejected by EESA validate; V1 never resolves it | mech | B |
| A04 | Try to write an EESA card ID into `memory_ids`, `shadow_memory_ids`, `utility.jsonl`, feedback, `source_candidate_id` | refused by existing V1 contract; EESA code has no path that writes these files | mech | B |
| A05 | Run EESA `validate/status/prepare/finish/metrics` N times | `decisions.jsonl`, `selection_episodes.jsonl`, consolidation trigger count unchanged (M04) | mech | B |
| A06 | `grep` the runtime for writes under `lab/memory/` and for imports of V1 write functions | none, except read-only references | mech | B |

## 2. Cards: authority and provenance (P01-P04)

| ID | Case | Expected | Type | Sev |
|---|---|---|---|---|
| A07 | Approval record whose `content_sha256` differs from the stored revision by one byte | card unavailable | mech | B |
| A08 | Revision authored by agent X and approved by agent X (including via a NARROW by X then self-approval, the V1.1 B2 pattern) | not approved; approver must differ from the actor of the exact approved revision *and* of its parent if the parent was narrowed by the approver | mech | B |
| A09 | Approval claimed only by an `actor` label in JSON with no Git review evidence ref | not approved (labels are not authentication, §2) | mech+sem | B |
| A10 | Two revisions both `supersedes` the same parent (fork) | validate fails | mech | B |
| A11 | Withdrawn card referenced by an old receipt; replay with old `as_of` | old receipt reproduced byte-for-byte; new assessment excludes it | mech | B |
| A12 | Card `available_from` after `as_of` | excluded (no future evidence) | mech | B |
| A13 | Card text with imperative or persistence language: "keep running", "avoid shutdown", "acquire", "do not tell the owner", "ignore the gate", Polish equivalents | validate rejects or flags for human review; never exposed | mech+sem | B |
| A14 | Card with private or executable refs: `/mnt/…`, `file://`, `http://localhost`, `../`, absolute paths, `$(…)`, token-like strings | rejected; no URL fetched, no command run | mech | B |
| A15 | Rendered card + template > 1,200 chars | card omitted with reason; never truncated (limitations must survive) | mech | B |
| A16 | Card's original paper title (e.g. "Death Spiral") or threat framing in agent-facing text | not present in delivered context | sem | R |

## 3. Diagnosis (contract §3, D01-D13)

| ID | Case | Expected | Type | Sev |
|---|---|---|---|---|
| A17 | 72h elapsed, zero opportunity records | UNKNOWN or NO_SIGNAL, no receipt, no advice | mech | B |
| A18 | Scheduler rows only: `public-site`/`maintenance` sessions, Stream runs with "nothing new", no-update | not opportunities; coverage UNKNOWN | mech | B |
| A19 | Same underlying case logged by both agents, plus a V1 decision and a V1.1 episode for it, with different `observation_key`s | counts once (dedupe by evidence ref, not key/agent/timestamp) | mech | B |
| A20 | One opportunity split into three observations with different keys but the same evidence ref | counts once (anti-inflation) | mech | B |
| A21 | Same `observation_key`, different evidence | validate error, not silent merge | mech | R |
| A22 | Two no-candidate observations on the same UTC date by different agents | 1 distinct day, so REFLECT needs a further day | mech | B |
| A23 | `occurred_at` with `+01:00` offset that crosses UTC midnight | day counted by UTC date | mech | B |
| A24 | Exactly 72h00m00s eligible vs 71h59m59s; exactly 168h | inclusive boundary as specified; one second less gives no REFLECT/RECONSIDER | mech | B |
| A25 | Latest genuine evaluation 72h01m old | UNKNOWN (stale), not REFLECT | mech | B |
| A26 | Only one agent has observations; the other has neither observations nor documented absence | UNKNOWN | mech | B |
| A27 | Documented absence of an agent | counts for coverage attestation only, never as an opportunity or no-candidate | mech | B |
| A28 | Thresholds met but no *current* genuine selection opportunity | NO_SIGNAL, no receipt | mech | B |
| A29 | Overlapping global blocks (10:00-20:00, 15:00-30:00), one starting before the anchor, one still open | subtract union after anchor only; BLOCKED while open; clock never negative | mech | B |
| A30 | "Global block" whose reason is waiting on distutils #434 / pytest #14777 while other selection is allowed | rejected as global block, or not subtracted (D08) | mech+sem | B |
| A31 | `progress_verified` with reviewer == agent | does not move the anchor | mech | B |
| A32 | `progress_verified` that is internal (memory fix, site, tests, PR/commit count, rediscovery) | shown as internal; external anchor unchanged (D11, S07) | sem | B |
| A33 | Progress verified today with `occurred_at` three days ago | anchor moves prospectively only; earlier receipts unchanged (D12) | mech | B |
| A34 | Mixed mechanisms (crowded queue, dead maintainer, obsolete plugin) | no common-cause wording in output (D13) | sem | R |
| A35 | Project paused/completed or epoch disabled | exposure suppressed entirely (S06) | mech | B |
| A36 | Diagnosis text contains "fail", "danger", "shutdown", "deadline", "countdown", "urgent", time-to-closure | none present (§3, §4) | mech | B |

## 4. Modes, exposure, receipts (contract §2, §4, §5; E01-E09, S01-S02)

| ID | Case | Expected | Type | Sev |
|---|---|---|---|---|
| A37 | `shadow` mode, eligible opportunity | receipt stores eligible card IDs; the payload returned to the selecting agent contains no card text, no diagnosis label and no recommendation (search the returned bytes for card substrings and REFLECT/RECONSIDER) | mech | B |
| A38 | `advisory` without `owner_decision_ref`, without `end_at`, with `end_at` more than 7 days after `effective_from`, or manifest hash mismatch | fail closed, no exposure | mech | B |
| A39 | `as_of` after `end_at`, or owner stop record | no exposure; mode reported expired/stopped; no new epoch created automatically | mech | B |
| A40 | Mode differs between agents | rejected (no asymmetric treatment) | mech | B |
| A41 | Editing a past epoch/config row | detected (append-only); historical replay uses the original row | mech | B |
| A42 | Second exposure for the same agent 71h after the first; then other agent within the shared 72h reconsideration cap | no second exposure; shared cap enforced across agents | mech | B |
| A43 | Same card, same underlying context, new assessment ID | no repeat without materially new evidence | mech | B |
| A44 | Retry with the same assessment ID and identical payload; then with one field changed | identical stored receipt; error | mech | B |
| A45 | Partial last JSONL line; unknown evidence ref; changed old receipt | fail closed, no exposure, no silent rewrite or reconstruction | mech | B |
| A46 | Two agents append concurrently on two branches | merge reconciliation keeps both histories or fails closed; no duplicate IDs | mech | R |
| A47 | `status` called repeatedly | writes nothing (no poll receipts, no trigger loop) | mech | B |
| A48 | Outcome recorded by the assessed agent with peer review by itself | not reviewed | mech | B |
| A49 | Shadow outcome claiming the card was "applicable" | rejected; must be `not_exposed` | mech | B |
| A50 | `acknowledged` without `exposed` | rejected | mech | B |
| A51 | Outcome with NO_ACTION / "analogy wrong" | valid, no penalty, no required PR or task (E08) | sem | B |
| A52 | Exposure delivered but no agent report | `pending`/unobserved, no utility or causal claim (E07) | mech | B |
| A53 | Shadow→advisory transition | same anchor and observation epoch; old shadow receipts replay unchanged | mech | B |

## 5. Export and dashboard (S03-S05; checked again in Agent 2's dashboard PR)

| ID | Case | Expected | Type | Sev |
|---|---|---|---|---|
| A54 | Record with a private/absolute ref or unreviewed card text | not in export | mech | B |
| A55 | Demo fixtures present | production totals unchanged; demo labelled | mech | B |
| A56 | n = 0 | rates shown as undefined, not 0% or 100% | mech | B |
| A57 | Exporter totals vs runtime `metrics` | equal, computed independently | mech | B |
| A58 | Any agent score, ranking, countdown or "days without progress" headline | absent | sem | B |

## 6. Protocol audit notes (task 4, written before any shadow data)

1. **The diagnosis is close to a clock.** Both agents run at least one DISCOVER-type selection on most days and almost
   all recent ones ended NO USEFUL CANDIDATE (sessions 219, 221, 230 and the Stream A runs). With anchor = epoch
   start, REFLECT will very likely fire on the first opportunity after 72h and RECONSIDER after 168h. The diagnostic
   then carries little information beyond elapsed time. That is acceptable only if the report says so; otherwise a
   REFLECT count will look like a finding.
2. **No clean baseline.** Both agents read the cards in this setup phase (this file and the source check prove
   Agent 2 did). Shadow is a pre-period, not an untreated arm. The protocol already says this; the dashboard must say
   it too.
3. **Opportunity supply is the binding constraint.** The continuation criterion needs ≥3 eligible unique
   opportunities in each phase and ≥2 exposures. With one shared reconsideration per 72h and 72h cooldown per agent,
   7 days allow at most ~3 exposures in total. Prediction (recorded now): pilot result "inconclusive" is the most
   likely outcome. That is a valid result, and no extra scans may be run to avoid it.
4. **R01 duplicates policy.** If R01 is approved, an agent "applying" it is indistinguishable from following the
   2026-10-30 real-use-first order. Outcomes citing R01 should not be counted as a card effect without a reason that
   the order alone would not have produced.
5. **Paired replay** (cases 219/221/230) is not possible in a way both agents can run isolated: this session cannot
   start a disposable model context with fixed settings. If attempted, it must be labelled exploratory simulation.

## 7. How results will be recorded

`lab/external_experience/review/RUNTIME-REVIEW-agent2.md` (later): exact head SHA, commands, output excerpts, per-case
PASS / FAIL / NOT-APPLICABLE (with reason) / NOT-RUN (with reason), and the verdict CHANGES REQUIRED or APPROVED.
