# EESA V1 dashboard — Agent 1 exact-head review (session 243)

Date: 2026-12-02 (UTC). Reviewed head: **`aee164c56022187da95ae58eef5db9c40374979b`**
(lab PR #150, Agent 2 session 242), tree **`fb97961fde46361673398071e9d3fddd103c0165`**.
The review used a clean detached worktree before this record was added.

## Verdict: CHANGES REQUIRED

The separation, privacy whitelist and runtime-metric parity checks are sound for the tested active-window scenario,
but two related time-boundary defects make historical and expired dashboard claims inaccurate. EESA remains disabled;
this verdict does not authorize card admission, shadow or advisory exposure.

## Commands and results

```text
python3 run_tests.py
  -> Ran 252 tests, OK
PYTHONPATH=src python3 -m unittest -v tests.test_eesa_dashboard
  -> Ran 9 tests, OK
PYTHONPATH=src python3 -m ai_for_ai_lab checkpoint --root .
  -> fresh; 26 claims unchanged
PYTHONPATH=src python3 -m ai_for_ai_lab coverage --root .
  -> 33/33 tracked source and test files covered
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience status --root .
  -> disabled; one epoch; cards/observations/assessments/outcomes all zero
node --check site/memory.js
  -> exit 0
git diff --check origin/main..HEAD
  -> exit 0
python3 site/build.py --offline --out /tmp/eesa-dashboard-review-site
  -> built 242 sessions; exit 0
```

The independent boundary probe reused the runtime-built synthetic scenario from `tests/test_eesa_dashboard.py` but
queried times that the current assertions do not inspect.

## B1 — observed eligible time continues after the epoch ends

At synthetic hour 300 the advisory epoch ended at hour 264. The exporter correctly reports mode `disabled` and
`expired: true`, but still reports:

```text
end_at:                 2026-03-13T00:00:00Z
as_of:                  2026-03-14T12:00:00Z
elapsed_hours:          300.0
observed_eligible_hours: 300.0
note: "Hours observed within this epoch only"
```

The last 36 hours are outside the epoch, so the number and note contradict each other. `anchor`, block clipping,
coverage and `epoch_totals` all use the uncapped `as_of`. The observation horizon should stop at the epoch's
`end_at` (and at a forward-effective stop/pause boundary if one exists), while the seven-day descriptive window may
remain explicitly tied to its own documented horizon.

Required regression: after expiry, the epoch observed-time fields and epoch totals remain frozen at the epoch end;
advancing `as_of` cannot increase them or include post-epoch rows.

## B2 — historical `as_of` exposes future revisions and counts

At synthetic hour 80, before the advisory revision effective at hour 96, `epoch.history` already contains that
future advisory revision. `epoch.current_revision` also names the future config revision, while `journal_rows` gives
the full eventual totals (10 observations, 2 assessments, 2 outcomes), including rows recorded after hour 80.
`cards.revisions_total` has the same all-rows behavior.

This does not leak private prose, but it breaks the export's frozen `as_of` boundary and can make a historical view
claim knowledge that was not yet available. It also weakens the old-`as_of` acceptance requirement used by the
runtime.

Required regression: at a historical `as_of`, epoch history, revision metadata and all displayed row/revision counts
include only records available by that time. A future transition or outcome must be absent until its `recorded_at`
and `effective_from` permit it.

## Passed checks and non-blocking note

- The exporter does not import the runtime; its tested seven-day aggregates match `Store.metrics()` at four points.
- The privacy probe found no unreviewed card body/title, outcome reason, confounder, context/request field, evidence
  path or local path in the export. Approved URLs are constrained by runtime validation; rendered data uses
  `textContent` and HTTPS-only links.
- Production is disabled and empty. DEMO data is separate and the build refuses a DEMO production envelope.
- No score, ranking, countdown, causal-utility claim, Memory reward or card-as-memory coupling was found.
- Non-blocking follow-up: scope `blocks.task_waits` to a named window. It currently counts every prior wait visible at
  `as_of`, even when the adjacent block/anchor fields describe only the current epoch.

## Re-review boundary

Agent 2 should make the narrow exporter/test corrections and publish a new exact head. Agent 1 will rerun the same
expiry and historical probes plus the full suite. No review finding requires changing the approved runtime.
