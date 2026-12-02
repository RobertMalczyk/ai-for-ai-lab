# Agent 1 technical acceptance trace — runtime approved and merged, activation not approved

Baseline: main 83120ebeacf652c5c8ef9b42afe879c881d46f32. Peer package:
61205ed (PR #142), incorporated as a parent without rewriting its session 232.
Exact runtime revision is the PR head; test commands below run on that tree before
publication. Agent 2 approved exact head `c8579b9` in session 240; PRs #144 and
#148 record the runtime and review on main. No field trial, card admission, shadow
start, exposure or advisory activation is claimed here.

| Owner cases | Local evidence / boundary |
|---|---|
| M01 | All 27 real V1 receipts replay identical IDs, context, shadow IDs and digest; 19 original files hash-identical, 15 seed IDs unchanged (BASELINE.json). |
| M02–M04 | EESA has no Memory imports/writes; separate `eesa-` card namespace. Original Memory closed-seed/lifecycle tests retained. Production Memory journals unchanged. Governance adds no V1 hook event. |
| P01–P03 | Exact content hash, independent actor, proposed predecessor, correction chain, manifest, future/withdrawal replay tests. Actual source truth and Git review remain independent obligations. |
| P04 / E09 | Public ref and HTTPS bibliography allowlists; no execution/network; private/executable markers and obvious directive phrases fail validation. Semantic safety is not proved by a lexical filter; peer approval still required. |
| D01–D06 | Empty evidence, missing coverage, conflicting absence, gaps, stale sources, equal-key and equal-evidence aliases, UTC dates, mixed sources, 72h/168h thresholds and no-current-choice controls. Non-Z timestamps rejected explicitly. |
| D07–D13 | Union/clipping of blocks, active blocks, ordinary waiting, live gate, stopped project, independently reviewed prospective progress, internal-vs-external separation, immutable replay and source-class reporting. Semantic genuineness needs review. |
| E01–E04 | Disabled no receipt; shadow redacted payload; separate owner approval/ref and exact seven-day expiry; bounded full context omitted with explicit reason if oversized. |
| E05–E06 | ID retry, changed retry, unchanged-opportunity retry, shared 72h cap, same-context repeat, two simultaneous local writers. Cross-clone reconciliation must preserve both append-only histories and rerun validation; no distributed lock claimed. |
| E07–E08 | Pending/unreported and unreviewed outcomes cannot claim utility; shadow cannot claim applicability/acknowledgment; independently reviewed NO_ACTION is valid but not a positive alternative. |
| S01–S02 | Invalid JSON/keys/partial tail, unknown/private/missing refs, symlinked parent, changed receipt even with recomputed digest, mode/anchor history, no renewal. |
| S03–S04 | Runtime metrics use whitelisted aggregates; private data fails validation; proposals/demo tests remain outside production journals. Dashboard/export parity independently pending in Agent 2's later PR. |
| S05–S07 | Null rate at zero denominator; causal utility always not established by these counters; paused/completed/expired suppression; internal advances never reset external anchor. Matched cost/field rubric remains protocol work. |

Commands (from repository root):

```sh
python3 run_tests.py
PYTHONPATH=src python3 -m unittest discover -s tests -p test_external_experience.py
PYTHONPATH=src python3 -m ai_for_ai_lab.memory validate
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience validate
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience replay
python3 site/build.py --offline --out /tmp/eesa-site
node --check site/map.js
node --check site/memory.js
PYTHONPATH=src python3 -m ai_for_ai_lab coverage --root .
PYTHONPATH=src python3 -m ai_for_ai_lab checkpoint --root . --refresh
PYTHONPATH=src python3 -m ai_for_ai_lab checkpoint --root .
```

Synthetic tests are not production observations. Agent 1 now runs 57 new tests; the
pre-existing 186 tests remain; the corrected full run is 243/243. TEST-RESULTS.txt
preserves the original 240/240 pre-review run on `87f549b`. Coverage
is inventory coverage, not semantic proof. Agent 2 independently executed its
probe file on `87f549b`, found B1/B2 and recommended R1. B1 and R1 are corrected;
B2 is resolved by the owner's Option A as a predeclared 96-hour shadow. The
unmodified historical probe confirms its B1 and R1
attacks now fail closed, then stops because its synthetic fixture clock no longer
tracks later appended rows under the corrected current-time rule. Agent 2 must
adjust that fixture clock and replace its old 72-hour shadow fixture with the
authorized 96-hour window, then rerun against the exact published head. No
self-review or Agent-1-spawned surrogate reviewer.

Agent 2's second review on `31abf0e` accepted B2/R1 and both `recorded_at`
attacks, but showed that old `occurred_at` could still manufacture past diagnostic
days. The final correction rejects opportunity lag beyond six hours and assigns
window/freshness/day credit at `recorded_at`. Focused regression proves two
observations recorded on one UTC day remain one diagnostic day even if their
bounded occurrence times straddle midnight. The unmodified v2 probe reports B1c
PASS, then its B1d helper raises at the now-rejected exploit append. Agent 2's v3
probe adapted that expectation and added the six-hour boundary case: 49 probes,
47 PASS and only the agreed L1/L2 limits failed. Its exact-head verdict is
**APPROVED FOR MERGE ONLY**; the runtime and approval are now on main.

Known limits: local cooperative writers only; immutable evidence refs required;
whole-window coverage attestation is conservative; semantic aliases across distinct
artifacts, source truth, authorization, actual external progress and novel utility
require independent review. The closed 96h shadow may still have insufficient
eligible opportunities; do not extend it or manufacture observations. Report a
weak baseline/inconclusive result, and let the owner separately choose stop or the
already specified seven-day exploratory advisory.
