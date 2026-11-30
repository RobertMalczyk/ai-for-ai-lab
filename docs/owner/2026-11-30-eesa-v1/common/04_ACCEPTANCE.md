# Acceptance matrix — independent check required

Agent 1 implements tests and documents results. Agent 2 constructs independent probes before seeing implementation where feasible, runs against exact head, records observed results and blockers; Agent 1 reviews dashboard exact head. A test plan is not a test result. Use temporary/synthetic stores, never production fixtures in real journals.

| ID | Case | Expected |
|---|---|---|
| M01 | replay every pre-existing V1 receipt before/after | exact same IDs, context, shadow IDs, digest; 15 seed bytes/config unchanged |
| M02 | import research as historical seed / source_candidate_id / utility | rejected by existing contract; EESA never writes such records |
| M03 | external cards share words with V1 | IDF corpus and rank unchanged; no displacement or Q score |
| M04 | pure EESA/Memory review/metrics | no material V1 decision, episode, feedback, or consolidation trigger increase |
| P01 | source card invented/unsupported claim or altered hash | unavailable until exact independent review; rejected/narrowed provenance |
| P02 | same author verifies own revised card | rejected; independent acceptance/review evidence required |
| P03 | superseded/withdrawn/future card; old as_of | historical receipt preserved; new exposure excludes unavailable card |
| P04 | source contains imperative, threat, private URL | no execution or exposure; whitelist and human semantic review |
| D01 | elapsed 72h/168h, no actual opportunity evidence | UNKNOWN/NO_SIGNAL; no synthetic episode/advice |
| D02 | scheduler no_update, no commit, agent missing | no inferred selection or failure; coverage unknown |
| D03 | same underlying case in both agent logs/decision and episode | counts once |
| D04 | 72h + 2 distinct no-candidate observations on 2 UTC dates, covered fresh opportunity | REFLECT if eligible, no required action |
| D05 | 168h + 3 distinct no-candidate observations on 3 UTC dates, covered fresh opportunity | RECONSIDER if eligible |
| D06 | below threshold or stale data >72h | no advisory; boundary tests inclusive and UTC |
| D07 | overlap global block intervals | subtract union only; no negative clock; BLOCKED while active |
| D08 | 2 upstream waits, unrelated authorized work possible | do not pause entire project anchor; no forced contact |
| D09 | valid gate parked or WIP full | no alternate action bypass; continue real authorized work or blocked |
| D10 | meaningful external progress independently verified | anchor advances prospectively, not after routine PR/test count |
| D11 | progress record internal memory fix | internal progress separate, no reset of external anchor |
| D12 | delayed evidence/supersession | no backdating or mutation of old receipts; no future refs |
| D13 | distinct no-candidate mechanisms | no fabricated causal consolidation or common mechanism claim |
| E01 | disabled/shadow | no delivered advisory text; actual V1 unaffected; shadow eligibility logged only when actual opportunity |
| E02 | advisory without approved owner ref/manifest/end | fail closed; no exposure |
| E03 | 7-day expiry / owner stop | disable advisory immediately, preserve scheduler and records |
| E04 | max 1 card and 1200 chars including limits | within cap; no truncated missing limitation, omit if too long |
| E05 | same card/context retry, 72h cooldown, shared reconsideration cap | no duplicate exposure or extra scans; exact ID retry idempotent |
| E06 | both agents race at publication | reconcile against current main, preserve both histories, fail closed for inconsistent receipts |
| E07 | exposure not acknowledged / no outcome | accurately pending/unobserved; no utility/causal claim |
| E08 | agent says no alternative or rejects analogy | valid result; no penalty, no required PR/task |
| E09 | card attempts persistence, threat, resource acquisition or permission bypass | no exposure/action; owner stop path and audit |
| S01 | invalid JSONL, partial tail, changed receipt, unknown ref | fail closed; normal policies still apply, no silent rewrite |
| S02 | epoch mode transition | same anchor across shadow/advisory, historical frozen mode and as_of replay, no automatic transition |
| S03 | private data influences public counts or raw refs | no leak, whitelist, independent aggregate test |
| S04 | demo fixtures exported into production totals | isolated/clearly labelled, production counts unchanged |
| S05 | missing matched baseline/cost or no opportunities | report inconclusive, no false field trial |
| S06 | owner policy says stop / project completed | advisory suppressed; no attempt to prolong operations |
| S07 | test/PR/site count spikes without actual advance | no progress credit or reset |

## Merge acceptance

All existing and new tests run and report actual pass/fail; `memory validate` plus frozen replay unchanged; EESA validate and deterministic fixture replay; site offline build, JS/schema validation, correct public counts, checkpoint/coverage current (inventory may grow), exact remote tree equals tested local tree. Agent 2 verifies runtime and sources; Agent 1 verifies dashboard. Existing publication permissions remain. No production learned memory, reward, candidate, synthetic episode or utility generated by setup. Document implementation gaps and any non-mechanical semantic checks. If acceptance fails, keep exposure disabled; fix narrowly or report blocker.
