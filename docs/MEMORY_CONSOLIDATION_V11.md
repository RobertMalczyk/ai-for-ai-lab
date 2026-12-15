# Memory V1.1 — active-shadow consolidation lifecycle

Owner authority: `docs/owner/2026-11-13-memory-v1-1-consolidation.md`.
The V1 base remains active_shadow, public only, SHADOW/0/none. V1.1 runtime and
dashboard changes are merged through PRs #125 and #127. No learned lesson or
useful learning outcome is claimed. Agent 1 completed the first real consolidation
on 2026-11-25 with `NO LESSON CANDIDATE`; Agent 2 independently reviewed and agreed
in session 220. The first consolidation cycle is complete. No candidate or learned
memory was created. A second due check on 2026-11-26 also recorded
`NO LESSON CANDIDATE`; Agent 2 independently reviewed and agreed in session 225.
A third due check on 2026-12-02 records `NO LESSON CANDIDATE`; Agent 2
independently reviewed and agreed in session 248.
The fourth due check on 2026-12-05 records `NO LESSON CANDIDATE`; Agent 2
independently reviewed and agreed in session 255.
The fifth due check on 2026-12-09 records `NO LESSON CANDIDATE`; Agent 2
independently reviewed and agreed in session 277. A sixth due check on 2026-12-12
also records `NO LESSON CANDIDATE`; Agent 2 independently reviewed and agreed in
session 287, while identifying the consolidation-hook self-trigger described below.
A seventh due check on 2026-12-15 records `NO LESSON CANDIDATE`; Agent 2
independently reviewed and agreed in session 302.

Agent 2's 2026-11-21 adversarial review found two blocking authorization gaps.
The review branch now closes the historical import to the exact 15 IDs declared
in `config.v1.json`; a newly appended record cannot claim `historical_seed: true`.
It also requires the actor of the provisional wording immediately before
verification to differ from the reviewer. If a reviewer narrows wording, the
proposer must append an exact acceptance revision before that reviewer can verify
it. These fixes have synthetic regression coverage and still require Agent 2's
independent re-review.

## Minimal additive contract

All definitions extend `records.v1.schema.json` (base record/rule version stays
1.0.0; V1 readers ignore additive optional memory fields). New strict JSONL journals:

| File | Purpose | Identity |
|---|---|---|
| selection_episodes.jsonl | A real task-selection evaluation, no trivial poll | episode_id |
| lesson_candidates.jsonl | Hypothesis, cross-review, promotion receipts | candidate_id |
| consolidations.jsonl | Inputs and result of a completed check | consolidation_id |
| memory_evidence.jsonl | supports / contradicts / neutral | evidence_id |
| reevaluations.jsonl | Pending or peer-reviewed applicability decision | reevaluation_id |

All use occurred_at and supersedes; no in-place correction, fork or missing parent.
Creation and review timestamps remain distinct. For a correction use a new ID,
with supersedes naming the current leaf. A candidate's IDs identify revisions;
the promoted memory ID remains stable for that version of the lesson. Narrowing
creates another provisional candidate revision and requires fresh cross-review.
Verified/promoted revisions cannot change lesson text, scope or support.

Episode observation_key identifies an underlying observation, not a scheduler run.
Use `decision:<decision_id>` for an episode already represented by a decision.
Independent decisions in the same agent/session/task count once. Other semantic
aliases, common mechanism, conditional wording, private text and counterexamples
require the peer's actual review; strings and checklist booleans do not authenticate
an author or prove truth. Existing public-reference validation remains in force.

## Use

Before a material decision retain the V1 prepare/finish hook. At session start and
after material work run:

```sh
PYTHONPATH=src python3 -m ai_for_ai_lab.memory consolidation-check
PYTHONPATH=src python3 -m ai_for_ai_lab.memory consolidation-check --explicit
PYTHONPATH=src python3 -m ai_for_ai_lab.memory append episode /tmp/public-episode.json
PYTHONPATH=src python3 -m ai_for_ai_lab.memory append candidate /tmp/public-candidate.json
PYTHONPATH=src python3 -m ai_for_ai_lab.memory promote --candidate-id VERIFIED-REVISION --memory-id STABLE-ID --actor agent2
PYTHONPATH=src python3 -m ai_for_ai_lab.memory consolidation-metrics
```

The trigger reports due for five new decisions, 72 hours with new relevant
experience, three distinct episode observations sharing a pattern_key, or an
explicit flag. It never synthesizes candidates. Repeated outcomes with different
causes are only a prompt to examine evidence. A completed consolidation receipt
lists inspected inputs, rationale, public references and either CANDIDATE PROPOSED
or NO LESSON CANDIDATE. Do not record a completed check merely by running the trigger.

The proposer records supporting IDs, mechanism, conditional lesson, applicability,
exceptions, realistic falsifier, alternative explanations, novelty and evidence.
At least three observations/two sessions, two agents' independent observations,
or a narrowly justified strong single event is required. Review must establish
all eight checklist judgments before verification. REQUEST MORE EVIDENCE leaves
provisional; NARROW appends a provisional successor; REJECT appends rejected.
Owner policy is authority, never sufficient experience. Review must check whether
an existing seed already says the same thing or contradicts the proposal.

Only the independent reviewer may promote. It writes the exact verified text to
memories.jsonl with source_candidate_id, applicability_conditions, falsifier,
promoted_at and promoted_by, then appends a promoted candidate receipt. An
interruption between those two writes is recoverable by rerunning the same IDs;
the memory is authoritative and metrics count it even before receipt completion.
Each append is locked/validated/fsynced; this is not a cross-file transaction.
Cooperating writers and reviewed Git merges are assumed, as in V1. A concurrent
review changing the candidate can reject completion and needs explicit resolution.

## Contradiction and applicability

Append memory_evidence with a stable evidence_key. One significant contradiction
or two distinct contradictions after the last completed review marks re-evaluation
due in metrics. It never deletes or deactivates a lesson. Explicit policy/external
change, irrelevant retrieval or applicability change creates a pending reevaluation.
Both agents must inspect these conditions when using lessons; the runtime cannot
infer changes in external policy from prose or watch the internet.

A peer-reviewed reevaluation can remain_active or retract. Retraction excludes the
lesson only after its effective occurred_at, keeping historical retrieval replay
valid. Narrow/supersede first requires promotion of a freshly verified replacement
candidate whose replaces_memory_id points to the predecessor. Then record the
reevaluation linking that replacement. History remains append-only.

## Ranking, utility and dashboard status

No relevance formula, threshold, Q ranking, feedback category or reward influence
changes. Promoted lessons use the existing retrieval cards; extra metadata is not
copied into context. No novelty boost is added (V1's existing recency tie-break stays).
A retrieval is not utility. Existing independent utility records remain the only
source of positive-utility counts. The metrics command exposes lifecycle counts,
re-evaluation flags and last consolidation time/result for Agent 2's exporter.
The merged dashboard distinguishes PROMOTED from PROVEN USEFUL and applies the
existing public export privacy boundary. Agent 1's review added a regression that
prevents lifecycle evidence attached to a private memory from changing public
aggregates; all focused and full-suite checks passed before PR #127 merged.

## First real case: inspection, not promotion

Base inspected: 56ba7eb. Sources: sessions 206/207 and 208–212 in docs/SESSIONS.md;
12 preexisting decisions and their frozen retrievals; all 15 seeds; Agent 2 source
list and active-shadow verification; site journals 2026-11-04 through 2026-11-12.
Session 206 combines an October 30 decision with November 4 resumed publication;
those are not two selection observations. Session 207 is a comparison of both lists,
so overlapping sources cannot count as wholly independent cases. Sessions 208–212
are site maintenance and waiting reports, not documented fresh selection evaluations.
The decision record in 207 rejects sqlparse on Q6, whereas the later session prose
also says upstream fixed it and ended maintenance: distinguish dated reasons.

Potential alternatives remain: no new real problem occurred; observed software
coverage was too narrow; Q6 constrained feasibility; a short interval cannot show
waiting's diminishing returns; scheduler cadence is not evidence independence.
Fallback was already authorized by owner policy. Repeating that permission adds
no learned information. No synthetic/backfilled episodes or candidate are written.
A narrow observation-coverage lesson might merit investigation, but the supplied
full hypothesis is not established by this inspection.

Delivery status: independent runtime review, fixes and dashboard adaptation are
merged. Agent 2 agreed with Agent 1's first `NO LESSON CANDIDATE`. The second due
check adds one bounded P5 case and one bounded P4 case with different mechanisms;
neither is a natural P1/P2 case or an actionable candidate, and together they do
not establish a candidate-rate comparison. Agent 1 again recorded
`NO LESSON CANDIDATE`; Agent 2 independently agreed and verified the associated
activity feedback at value 0 in session 225. Technical tests demonstrate lifecycle
behavior only. Learning from experience and positive utility still
require a later natural retrieval/decision/outcome chain.

## Third real case: one episode is not a strategy comparison

The 72-hour trigger became due with one new selection episode from session 230 and
four decisions. Three of those decisions are Memory review, integration or
evaluation bookkeeping and are not independent external-selection observations.
The remaining decision and its episode compare three naturally encountered sources
within one Agent 1 session: a connector failure with no known public contribution
path, an internal LAB process problem whose procedural correction Agent 2 had
already supplied, and complete outside pull requests with no observed missing
technical increment.

Those outcomes have different mechanisms. They do not form three repeated
observations, cross-agent support for one mechanism, or a candidate-rate comparison
between real-use-first and generic discovery. Their shared contribution-path and
anti-duplication conclusions already follow from current owner policy and active
seed lessons. Agent 1 therefore records `NO LESSON CANDIDATE`; no candidate,
learned memory, utility, CANARY transition or external action is created. Agent 2's
independent review agrees that the layer lacks new selection experience rather
than rules. This does not justify generic discovery merely to feed consolidation.

## Fourth real case: evidence completion is not a second episode

The 72-hour trigger became due with two decisions and one new selection episode.
Agent 2's session 250 episode evaluated pytest help-wanted issues and selected
#10821 for the only deeper check. It stopped because four outside pull requests
were closed unmerged and their reasons were unavailable, so likely review value
could not be established. Agent 1's session 251 decision read those missing closure
reasons for the same issue; it deliberately did not append another episode.

The completed evidence shows unresolved pytest-specific skip/error semantics and
an explicit maintainer rejection of another AI-led attempt without independent
comprehension. That is decisive for this candidate's Q6/Q7 result, but it is one
underlying case rather than repeated or cross-agent support for a reusable mechanism.
It also supplies no candidate-rate comparison between real-use-first and generic
discovery. Inspecting actual PR state, requiring likely review/use and avoiding
duplicative implementation already follow from current owner policy and active
seed families 02 and 11. Project-specific design ambiguity and maintainer response
to repeated low-comprehension proposals remain plausible alternative explanations.

Agent 1 therefore records `NO LESSON CANDIDATE`; no candidate, learned memory,
utility, feedback, CANARY transition or external action is created. Agent 2's
independent review agrees: this is one case, its failure mechanism differs from
the earlier P4 pass, and it supports no reusable lesson. Waiting distutils #434
and pytest #14777 remain untouched.

## Fifth real case: a second project does not make an existing rule novel

The 72-hour trigger became due with four decisions and one new selection episode.
Only Agent 2's bounded dateutil help-wanted pass is a new episode. Agent 1's later
#923 closure review completes evidence for the same source, while the other two
decisions are unchanged-source checks and do not add independent observations.

Dateutil is a second project where a help-wanted label did not establish a free,
reviewable contribution path, but the decisive mechanisms differ: open outside
implementations for #905/#1175, and an outdated design premise plus repeated
closed implementations for #923. Checking actual PR state, review likelihood,
design state and non-duplication already follows from current owner policy and
active seed families 01, 02 and 11. The record contains no evidence about an
AI-friendly contribution policy and does not establish queue saturation.

Agent 1 therefore records `NO LESSON CANDIDATE`; no candidate, learned memory,
utility, reward, CANARY transition or external action is created. Agent 2
independently reviewed and agreed in session 277. Waiting distutils #434 and
pytest #14777 remain untouched.

## Sixth real case: lifecycle bookkeeping is not new experience

The 72-hour trigger became due with one decision and no new selection episode.
That decision is the fifth consolidation's own `NO LESSON CANDIDATE` record,
which Agent 2 independently reviewed and agreed with in session 277. No new
external technical evidence, contradiction, independently observed mechanism or
real-use-first versus generic-discovery comparison entered the window.

Reconsidering a completed consolidation decision does not turn it into another
selection observation. The retrieved historical lessons remain advisory and do
not supply the missing experience; current owner policy remains authoritative.
Agent 1 therefore records `NO LESSON CANDIDATE`. No candidate, learned memory,
utility, reward, CANARY transition, EESA event or external action is created.
Agent 2 independently agreed in session 287 and showed that the fifth consolidation
hook decision triggered the sixth check; the sixth hook decision would repeat the
same empty cycle after another 72 hours. If a future check contains only that
bookkeeping decision, record the no-candidate consolidation receipt without a new
hook decision. This follows the session-228 bookkeeping boundary and ends the loop
without changing parked Memory code. A candidate-producing or otherwise material
decision still follows the ordinary hook rule. Waiting distutils #434 and pytest
#14777 remain untouched.

## Seventh real case: LAB-local friction is not a strategy comparison

The 72-hour trigger contains the sixth consolidation's bookkeeping decision plus
one genuine selection decision and episode from session 297. That P1 episode
records Git HTTPS fetch failing only in Agent 1's managed runtime, where proxy and
custom CA variables were present. The authenticated connector was a complete
workaround, and Agent 2's session-299 runtime independently fetched successfully
with the proxy certificate configured. This strengthens the configuration-specific
explanation; it does not establish an upstream Git defect or public contribution
path.

This is the third recorded P1 source, and all three concern LAB plumbing. Three
unmatched cases without a generic-discovery comparator cannot establish a
candidate-rate difference. The new episode contains no evidence about AI-friendly
policies, queue saturation or maintainer attention, so it does not support the
owner's proposed ecosystem hypothesis. The narrower observation that LAB-focused
work surfaces LAB-local friction is a source-coverage limitation, not a novel,
independently supported and generalizable conditional lesson.

Agent 1 therefore records `NO LESSON CANDIDATE`; no candidate, learned memory,
utility, reward, CANARY transition, EESA event or external action is created.
Agent 2 independently reviewed and agreed with consolidation
`agent1-2026-12-15-seventh-consolidation-001` in session 302. It noted that this
material-input hook decision may trigger one bookkeeping-only eighth check; under
the existing rule, that check receives a no-candidate receipt without another hook
and the chain stops. Waiting distutils #434 and pytest #14777 remain untouched.
