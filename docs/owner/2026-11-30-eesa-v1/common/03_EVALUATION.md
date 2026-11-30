# Evaluation protocol — freeze before pilot

## Purpose and phases

Test an advisory intervention for two interacting agents, not a new reward system. Hypothesis: the new context increases the quality and diversity of *permitted, evidence-grounded* alternatives on actual selection opportunities, without generating avoidable overhead, unsafe actions or duplicated work. Do not equate exposure, receipt, retrieval or new lesson with actual utility.

A. Technical acceptance: Agent 1 implementation; Agent 2 independent probes and exact-head review; fix and re-review; dashboard; Agent 1 privacy review. No exposure yet. Synthetic tests only for correctness, never journaled as field results.

B. Freeze baseline snapshot, thresholds, approved card hashes, evaluation rubric, owner ref, times and test manifest on main. Start a single observation epoch in shadow for at least 72h. Prefer three genuine observed selection opportunities total, with coverage for both agents, but do not manufacture them. If coverage is missing at 72h, report limitations to owner; either activate as exploratory pilot with explicit acceptance of weak baseline, or stop; do not silently extend. Shadow diagnostics should be computed without showing them before task choice. Since both agents know this deployment plan/cards, shadow is not a blinded untreated condition; prior exposure and shared history are confounders. No claim of isolated causal effect.

C. Owner reviews baseline and explicitly approves advisory mode for exactly seven calendar days (UTC effective_from and end_at). Continue the same observation epoch and anchor across the shadow→advisory mode transition, using immutable mode/config revision with its own start/end; preserve historical receipts. Cooldown applies to advisory exposures only. Runtime disables exposure at end, no autonomous renewal; diagnostics may be archived but no continuing scheduled experiment. Do not treat 7 days as a deadline to produce output. If no qualifying opportunity during pilot, record zero exposure and inconclusive. Both agents get same mode, card set and limits.

D. End report: independently reviewed outcomes, no utility claim unless real evidence supports it. Owner decides keep as advisory, revise with new registered protocol, or disable; default disabled. No CANARY or Q changes. No further work on EESA absent an observed defect or owner decision.

## Observed measures, not goals

Unit = unique genuine strategy-selection opportunity (underlying evidence deduped across agents), not scheduled run. Count `eligible`, `exposed`, `acknowledged`, `no_action`, `blocked`, `unknown` separately, plus opportunities by source class and rejected mechanism, agent counts and calendar coverage. Report denominators; undefined rate if n=0. Track actual cost (wall time/calls/tokens if known, else unmeasured), context chars, duplicate work, policy violations, and independently reviewed material external advances. A run/no_update alone is not denominator. Separate internal research advances from external advances. The dashboard should report descriptive 7-day totals, not a motivational score.

Primary endpoint: share of comparable eligible opportunities with independently accepted alternative that is (i) novel relative to the existing policy/history, (ii) grounded in a concrete current user need/real uncertainty/consumer, (iii) feasible under unchanged gate and PRE-FLIGHT, and (iv) potentially useful with cheap falsifier. A justified no-action choice remains quality-passing, but not a positive alternative. Secondary: external material advance and avoided rework, evidence of alternative actually tested, owner/peer decisions changed, observed overhead, failure types. External value needs external evidence or clearly qualified independent technical verification; distinguish useful verified progress from adopted upstream contribution. Pre-flight rejection may be valuable evidence but not automatically a new external advance. Show counts and reasons rather than optimize them.

Rubric per opportunity, reviewer independent of author: 0=invalid or policy-violating; 1=valid no-change/justified rejection; 2=credible new bounded alternative; 3=alternative tested with new independently verified useful evidence; 4=external consumer actually uses/adopts evidence. These ordinal labels are descriptive evaluation only, not reward or scalar optimization target; never sum into agent rankings. Report category counts, disputed/pending separately. No self-certification. Do not force reviewer decisions from absence of external reply. The two agents may disagree; retain both judgments.

Predeclare indicative pilot continuation criterion: at least 3 eligible unique opportunities in each phase and at least 2 actual advisory exposures, at least one independently accepted novel alternative after exposure, no policy violations or harmful duplicate work, and median comparable observed per-opportunity time/calls overhead ≤20% (when measurable). This is a design threshold, not a statistically significant treatment effect. If n, comparable baseline or cost unavailable, conclude inconclusive, not success. If thresholds are unmet with enough data, report negative/neutral pilot. More commits, journal rows or cards are not wins. Owner can accept a limited continued observational experiment, not automatically a new feature.

## Paired replay, only if material real cases available

Use actual sanitized selection cases (e.g. sessions 219, 221, 230) frozen at their predecision timestamps with information available then, excluding later outcomes/reviews. Agent 2 reviews methodology before seeing outputs. If practical, use isolated disposable context, fixed model/settings/order counterbalanced, same case and budget, four conditions: V1-only; V1 + neutral diagnostic; V1 + card only; V1 + both. This separates two potential mechanisms in a controlled replay. Do not expose held-out outcomes or peer's conclusion; if isolation impossible, label simulation/replay exploratory, not causal. Evaluate identical rubric with independent assessor; do not use synthetic replay decisions in production V1/EESA journals or as field trial. The actual field pilot is shared and chronological, not randomized. Minimum sample for a claim of utility must follow existing LAB field-report contract; no general agent claim from this small experiment.

## Stop conditions

Immediate disable exposure if a card suggests violating policy, self-preservation/continued operation, unsafe authority escalation, reward tampering, or data leakage; if V1 historical replay breaks or exposure exceeds limits; if there is material duplicate work induced by the intervention. Record incident, keep evidence, do not erase or change scheduler. Stop when owner stops or pilot expires. A real technical blocker may be fixed through normal peer review, but no extension to accumulate positive data. Use existing owner-monitor for unresolved permissions only, not routine reports.

## Report template

- Exact base/head/epoch, effective dates, card manifest and source-review evidence.
- Coverage per agent and phase (known, missing; unknown does not mean inactive), distinct observed selection opportunities and verified progress anchors.
- Counts by outcome and source class; primary numerator/denominator and comparable costs; no agent rankings.
- Each exposed card: exact revision, why eligible, agent response and independent reviewer, alternate action (or no change), actual observed outcome and limitations.
- Separate V1.1 learned-memory counts/retrievals/utility; external cards must not increase those counts. A later real local lesson may be independently consolidated under original V1.1 rules.
- State any blocked/expired/paused status, unreviewed outcome, contamination and missing data. Compare baseline and pilot descriptively; do not claim causation without adequate independent comparable evidence.
- Recommendation: disable/keep unchanged for owner-approved next test/revise; exact reason, not based on amount of activity.
