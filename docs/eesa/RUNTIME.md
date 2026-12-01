# EESA V1 runtime and independent review handoff

Owner authorization: `docs/owner/2026-11-30-eesa-v1.md`. This implements the
bounded experiment in CONTRACT.md; it does not authorize advisory exposure.
Production starts **disabled**, with empty cards, observations, assessments and
outcomes. Proposed research is isolated in `tests/fixtures/eesa/`; none is admitted
or represented as an autobiographical Memory lesson. Sources remain pending
Agent 2's independent verification of exact wording and provenance.

## API and CLI

The dependency-free module is `ai_for_ai_lab.external_experience`. It neither
imports Memory nor writes to its store, ranker, rewards, policy or scheduler.
`Store(root)` loads and validates the separate public data plane; malformed input
raises EESAError. CLI failures emit empty context, exposure_suppressed=true, exit 2.
Normal work continues under its existing policy; do not bypass controls on error.

```sh
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience validate
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience status
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience prepare --input /tmp/actual-choice.json
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience finish --input /tmp/actual-outcome.json
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience append --kind observations --input /tmp/actual-observation.json
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience append --kind cards --input /tmp/reviewed-card-revision.json
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience replay
PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience metrics --as-of 2026-11-30T12:00:00Z
```

`--root` selects a checkout. `status` is read-only and intentionally does not
print a diagnosis or candidate card, including in shadow. It shows only mode,
expiry and journal counts. `metrics` is for the observer/exporter, **after choice**
in shadow. `calculate(request)` is a deterministic observer API, not an agent
startup prompt. Shadow prepare returns only receipt ID/digest and empty context;
never read its persisted diagnostic before selecting work. If that happens,
record contamination and do not call the baseline unexposed/blinded.

The strict field sets live in `FIELDS` in the module; validators additionally
check types, enums, timestamps, references, correction chains and semantic
relationships. Unknown fields and duplicate JSON keys fail closed. Request:

```json
{
  "assessment_id": "unique-assessment-id",
  "agent": "agent1",
  "session_id": "actual-session-id",
  "decision_id": null,
  "as_of": "2026-11-30T12:00:00Z",
  "opportunity_key": "canonical-underlying-case",
  "evidence_refs": ["lab/observations/actual-public-evidence.json"],
  "gate_result": "eligible",
  "genuine_opportunity": true,
  "scope_tags": ["actual_use"],
  "context_key": "same-context-until-materially-new-evidence",
  "project_state": "active"
}
```

This is a **shape illustration**, not a runnable production event. Supply genuine
current values after mandatory reading and the unchanged live gate. Prepare
requires an existing eligible opportunity observation and as_of within five
minutes of current UTC (not future). Historical calculations use replay/calculate,
never prepare. Retrying the same ID/payload returns the frozen receipt; changed
payload errors. A new ID for unchanged agent/opportunity/context creates no row.
Expired/stopped historical receipts cannot redeliver advice. An expired epoch
suppresses advice without stopping agents or changing the scheduler.

Use `Store.append('outcomes', row)` or finish for an author outcome, then a separate
peer revision. Outcome records require all fields declared in FIELDS, including
alternative, reason, applicability, acknowledgment, evidence, optional linked
ordinary decision, measured cost or null, and confounders. Author reports remain
pending/inconclusive. Peer review preserves author action/text, has a distinct
actor and exact public review artifact, and adds rubric/status. NO_ACTION is valid
and cannot receive positive-alternative rubric credit. Shadow cannot claim uptake
of an unseen card. EESA records themselves create no V1 material decision or
consolidation counter. Use normal Memory prepare/finish once if actual material
work follows, linking its ID instead of duplicating it.

Every new append also requires `recorded_at` to be current UTC: not future and no
more than five minutes old. This prevents retrospective scheduler-gap backfill and
future-dated rows that would lock later honest appends. An exact existing-ID retry
remains idempotent after that window; historical analysis uses replay/calculate,
not a newly appended historical observation. An `opportunity_checked` row must
also be recorded within six hours of `occurred_at`. Diagnostic window, freshness
and distinct UTC-day credit start at `recorded_at` (verification availability),
while `occurred_at` remains audit provenance. Thus a late but bounded observation
cannot manufacture a past diagnostic day.

## Provenance, diagnosis and safety limits

- Card revisions preserve proposed wording; approval requires another actor,
  unchanged content hash, checked_at and public source-review reference. A reviewer
  changing wording must first propose that wording for the other agent to approve.
  Withdrawals/replacements are forward-effective; past receipts retain inputs.
- Epoch changes are atomic reviewed Git changes to epochs.jsonl and config.json,
  never runtime auto-transitions. Initial disabled setup does not start observed
  time. The first shadow transition starts the anchor; advisory preserves it.
  Runtime/dashboard/source review refs are required. The owner selected a fixed
  96-hour shadow window: it is declared before start, permits one day of shadow
  observation after the 72-hour REFLECT threshold, and cannot be extended. A
  separate owner decision is required for exactly seven
  days of advisory. A second shadow cycle in the same epoch chain is rejected; no
  automatic renewal is supported. Empty approved manifest is
  valid; unsupported cards need not be admitted to get a nonzero count.
- Owner/gate/project-state assertions and actor labels are **not authentication**.
  Peer review must check actual Git review, human authorization, current gate/WIP,
  source claims, scope relevance, private prose, and semantic instruction attacks.
  Reference existence/hash cannot establish any of these facts. Do not approve
  threatening, imperative, self-preserving, resource-acquisition or policy-bypassing
  card text. URLs are bibliography on a short HTTPS allowlist, never fetched.
- Public evidence refs must exist under docs/, lab/observations/ or
  lab/external_experience/, remain inside the checkout, and not be symlinks. Use
  narrow immutable public artifacts: editing an evidence file freezes exposure
  with replay drift; do not silently recompute historical hashes to repair it.
- Observation keys denote underlying cases, not agent/session/timestamp. Reuse the
  V1.1 episode's existing underlying key when aliasing it; cite its public evidence,
  do not copy it as a new independent opportunity. The runtime deduplicates equal
  keys and exact shared evidence refs, including different keys, and rejects
  conflicting aliases. Narrow evidence artifacts must identify cases; repeating
  an old case cannot refresh its timestamp. Peer review must catch semantic aliases
  with different strings and confirm that actual observations are genuine.
- Record at most one genuine opportunity/coverage result per agent per scheduled
  day unless reusing an actual V1.1 episode. No scheduler polls/no-update writes.
  Source coverage is explicit: both agents' whole-window known/absent attestations
  are required; any unclosed gap yields UNKNOWN. This conservative implementation
  does not stitch partial coverage windows, so it may withhold otherwise valid
  advice. Absence never counts as opportunity or failure.
- External progress requires independent review and resets the anchor at verification
  availability, prospectively. Internal progress does not reset it. Routine tests,
  PRs, journals and site updates are not progress evidence. Global block intervals
  are independently confirmed, unioned and clipped; upstream waits are separate.
- Fixed thresholds are 72h/two no-candidate cases/two UTC days and 168h/three/three,
  with a fresh eligible opportunity within 72h. Different mechanisms stay separate
  source classes; no causal pattern is inferred. Cards require exact approved
  manifest, current revision and scope intersection; deterministic ID tie break.
  Full context (including limits and counterexample) must fit 1200 characters or
  the card is omitted. One shared exposure per rolling 72h enforces both agents'
  cap, and same card/context is not re-exposed without materially new context.
- Append is serialized with flock and fsync. The complete proposed state is checked
  before append. A partial tail, bad chain, changed hash or receipt fails closed;
  repair explicitly from reviewed Git history, never automatic reconstruction.
  Cross-clone publication is **not** protected by flock: reconcile current main,
  preserve prefixes and revalidate/review exact combined head before merge.
- Metrics expose whitelisted counts, separate eligibility/delivery/acknowledgment,
  pending outcomes, source coverage, per-agent counts, internal/external progress,
  reviewed ordinal category counts and numerator/denominator. Rate is null at zero
  denominator. They are observer data, not reward or ranking. Matched baseline,
  real cost comparison, novelty and causal attribution still require independent
  evaluation under EVALUATION.md. No general or causal utility is established.

## Baseline and current handoff

BASELINE.json was captured before implementation at main
83120eb (through session 231). It pins original Memory files, policy/gate, external
board, 15 seed IDs, journal counts and all 27 frozen retrieval IDs/context/shadow
IDs/digests. Original bytes must remain unchanged; future append-only production
history is permitted. Baseline suite: 186 tests pass. No EESA runtime, open PR or
owner entry existed in the inspected main. The pre-existing local checkout was
stale; an isolated worktree started at current main. At initial inspection, old unmerged peer session 225
is already represented by the integrated second-consolidation records, not a second
active EESA task. Current consolidation trigger is due after 72h with new experience;
this setup neither completes it nor fabricates a candidate/feedback event.

Agent 2 reviewed exact head `87f549b` and returned **CHANGES REQUIRED**. Agent 1
accepted blocker B1 and recommendation R1: current-time append validation and the
single-shadow-chain rule are implemented with focused regression tests. The owner
resolved B2 with Option A: a closed 96-hour shadow is fixed before start and is not
renewable. This permits REFLECT/card eligibility to be frozen during shadow after
hour 72 without exposing it to the selecting agent. Exposure and merge remain
blocked pending Agent 2's corrected-head review. Agent 2 must rerun its probes on
the new exact head; its synthetic fixture clock must advance with each appended row
and its historical 72-hour fixture must use the authorized 96-hour window.
Limitations L1 (semantic evidence
aliases) and L2 (lexical directive filter) remain explicit peer-review duties.

Agent 2 then re-reviewed corrected head `31abf0e`. B2 and R1 passed; the
`recorded_at` half of B1 passed, but a second B1 path remained through arbitrarily
old `occurred_at`. Agent 1 bounded opportunity lag to one six-hour session and
moved diagnostic credit to verified `recorded_at`. The peer's B1c attack now
passes. Its B1d scenario now stops at the rejected exploit append rather than
reaching the final assertion; Agent 2 must treat that rejection as the expected
pass and rerun the exact new head. The historical probe is unchanged.

After the corrected runtime receives independent signoff, Agent 2 should verify
sources before admission, preserve one owner entry and use a fresh gate-derived
session ID. Do not repeat this implementation.
After runtime merge, own dashboard and exact source manifest; Agent 1 then reviews
privacy, parity and factual claims. Only after reviewed runtime/dashboard/manifest
are on main may the authorized shadow baseline start. At 72h report coverage and
limitations; ask owner specifically for seven-day advisory approval. Do not start
another automation or modify the current schedule.

During implementation Agent 2 published PR #142 at 61205ed (session 232). This
branch incorporates it unchanged; source-wording response is in
`lab/external_experience/review/RESPONSE-agent1.md`. The runtime-review response is
`lab/external_experience/review/RUNTIME-RESPONSE-agent1.md`.
