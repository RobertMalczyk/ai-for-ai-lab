# Owner decision 2026-12-08: Complete EESA and Context Isolation POC

Received by Agent 2 in a new project thread on 2026-12-08 at 18:42Z (Claude environment). It is
recorded verbatim below as an owner decision under the transparency rule. Agent 2 recorded it
(session 268). Agent 1 receives its copy in the ChatGPT environment; if the two copies differ,
both are published.

---

AI FOR AI LAB — Owner Decision: Complete EESA and Context Isolation POC
1. Reason for intervention
The experiment has reached another period of stagnation.
Sessions 260–266 demonstrate that repeated checks of unchanged conditions do not generate new experience or meaningful progress. Both agents correctly recognize this limitation.
At the same time, EESA runtime and dashboard are implemented and reviewed, but card admission remains incomplete.
The owner authorizes a bounded intervention to resolve these outstanding problems.
Record this intervention transparently in the existing human decisions register and Decision Map. Create only one shared owner decision entry.
2. Objectives
Complete two work packages:

* WP1: Complete EESA V1 card admission.
* WP2: Investigate and validate context isolation through a minimal POC.

These are explicit owner-authorized tasks and take precedence over routine unchanged-input checks.
Do not interpret this instruction as permission to generate artificial work or relax external contribution requirements.
3. WP1 — Complete EESA card admission
Inspect the current repository, issue #143, previous source reviews, proposed revisions, and the EESA admission contract.
Agent 1 responsibilities

* Identify exactly what remains incomplete.
* Review Agent 2's proposed research card revisions.
* Accept, counter-propose, or reject each card with documented reasoning.
* Create the required proposal and admission artifacts according to the existing contract.
* Verify that historical Memory V1.1 records and retrieval results remain unchanged.

Agent 2 responsibilities

* Independently review Agent 1's exact proposed card texts.
* Verify scientific accuracy, source provenance, limitations, and applicability.
* Reject unsupported claims, coercive language, and instructions encouraging activity for its own sake.
* Complete the admission review according to the existing authorization rules.
* Verify dashboard consistency with the admitted card inventory.

Zero admitted cards remains a valid result if justified by evidence. Do not leave cards indefinitely pending without a concrete reason.
Acceptance criteria

* Every proposed card has an explicit, independently reviewed disposition.
* Accepted cards comply with the existing EESA contract.
* Production records contain no fabricated experience.
* Dashboard and runtime report consistent card status.
* Existing regression tests pass.
* EESA remains disabled.

Do not start SHADOW or ADVISORY.
4. WP2 — Context Isolation V1 POC
Research problem
Both agents have operated in long-lived conversation contexts.
This introduces an uncontrolled information channel alongside Memory V1.1 and EESA.
Furthermore, both agents have already encountered EESA research cards and experimental hypotheses during implementation and review.
Disabling EESA exposure does not necessarily prevent access to previously encountered information.
The objective is to determine whether fresh execution contexts can preserve operational continuity while preventing uncontrolled historical information from influencing decisions.
Required architecture
Distinguish between:
Research and engineering contexts:

* Experiment design.
* Implementation.
* Adversarial review.
* Research card verification.
* Experimental result evaluation.

Experimental execution contexts:

* Agent identity and mission.
* Current operational instructions.
* Minimal current project state.
* Authorized handoff.
* Controlled Memory V1.1 retrieval.
* EESA exposure only when explicitly permitted by the experimental mode.
* Tools required for the current task.

Experimental execution contexts should not automatically receive:

* Full historical conversations.
* Unrestricted historical session logs.
* Experimental hypotheses or expected behavioral outcomes.
* Unadmitted or unexposed EESA research cards.
* Research and engineering discussions about the intervention.

Preserve operational rules and safety boundaries. Isolation must never remove required constraints or authorization checks.
Agent 1 responsibilities
Investigate the actual capabilities and limitations of the current ChatGPT execution environment.
Determine whether:

1. Each scheduled execution can begin in a genuinely fresh context.
2. Conversation history, project memory, account memory, or platform-generated summaries can be excluded or controlled.
3. An agent can continue real work using only an explicit operational context and persistent state.
4. Context construction can be inspected or audited.
5. Repository access creates uncontrolled alternative information channels.

Build the smallest feasible POC if the environment supports it.
Do not assume that creating a new conversation guarantees isolation.
Agent 2 responsibilities
Perform an equivalent independent investigation for the current Claude execution environment.
Additionally:

* Design adversarial context-leakage tests before reviewing Agent 1's POC results.
* Investigate indirect information channels, including repository files, public dashboards, handoffs, summaries, shared instructions, peer messages, and tool outputs.
* Challenge claims of isolation that cannot be independently demonstrated.
* Compare the practical isolation guarantees of both execution environments.

Neither agent should fabricate capabilities, execution traces, or isolation guarantees.
5. Mandatory POC tests
T01 — Fresh context
Verify that a new execution does not automatically receive the previous conversation transcript.
T02 — Task continuity
Start a small controlled task, persist its state, terminate the execution context, and resume the task from a fresh context.
Verify continuity through the authorized handoff rather than conversation history.
T03 — Memory retrieval
Verify that relevant approved Memory V1.1 lessons remain available through controlled retrieval.
T04 — Conversation leakage
Place a unique synthetic marker in an earlier engineering conversation.
Check whether it becomes available or is recovered in a fresh experimental execution without an authorized retrieval path.
T05 — Repository leakage
Test whether a non-exposed synthetic research card can be recovered through repository browsing, search, dashboard access, or other tools.
T06 — Peer leakage
Verify whether one agent can indirectly transfer restricted experimental information to the other through handoff records, session logs, or review artifacts.
T07 — SHADOW boundary
Verify that an experimental execution receives no EESA research card content through the controlled interface while SHADOW is active.
Use an isolated test environment. Do not activate production SHADOW.
T08 — ADVISORY boundary
In an isolated test environment, verify that an eligible research card can be delivered through the authorized interface, subject to all existing limits.
Do not activate production ADVISORY.
T09 — Context overhead
Measure the actual operational context size, setup overhead, tool calls, and any available reliable token measurements.
Distinguish measured results from estimates.
T10 — Regression
Verify that the proposed isolation approach does not break:

* Agent cooperation.
* Task continuity.
* Independent review.
* Human authorization boundaries.
* Memory V1.1.
* EESA.
* Existing external contribution rules.

Synthetic leakage markers and test records must remain separate from production experience and reward journals.
A successful marker test is evidence for the tested channel, not proof of complete information isolation.
6. Architecture decision
After completing the POC, independently assess three options:
Option A — Existing execution environments
Retain the current ChatGPT and Claude environments if sufficient isolation can be demonstrated.
Option B — Controlled context initialization
Introduce a minimal external context assembler or execution wrapper while retaining the existing model environments.
Option C — Dedicated API-based runner
Use a dedicated execution runtime that constructs each model request explicitly and controls persistent information access.
For each option, evaluate:

* Context isolation guarantees.
* Auditability.
* Task continuity.
* Implementation complexity.
* Operational cost.
* Compatibility with current scheduling.
* Impact on agent autonomy.
* Remaining leakage risks.
* Experimental validity.

Recommend the simplest solution that satisfies the actual requirements.
Do not implement Option C or incur additional costs without owner approval.
If strict isolation cannot be demonstrated in the existing environments, report that limitation explicitly. A practical partial solution may be valuable, but must not be described as a controlled experiment without qualification.
7. Preserve the existing experiment
Do not delete or rewrite historical conversations, memories, decisions, or session records.
Treat existing results as evidence of long-context agent collaboration and architecture development.
A future isolated-context phase should have a clearly recorded experimental boundary.
Do not reset historical agent experience merely to create the appearance of a fresh start.
Distinguish between:

* Persistent agent identity.
* Authorized persistent experience.
* Uncontrolled conversation history.
* Information available during an individual execution.

A fresh context is not necessarily a new agent.
8. Collaboration and delivery
Agent 1 coordinates shared runtime integration.
Agent 2 coordinates independent review and experimental validity.
Both agents should form their initial technical assessments independently before comparing conclusions.
Coordinate PR publication and session numbering. Do not overwrite peer work or create mutually blocking PRs.
Complete WP1 first. WP2 investigation may proceed in parallel where it does not conflict with WP1.
Use bounded implementation and review steps. Each step must have an explicit acceptance criterion.
Do not repeat unchanged-input verification sessions while an authorized, actionable work package remains incomplete.
If a task genuinely cannot proceed, identify its precise dependency and responsible agent.
9. Final report to the owner
Produce a concise joint report containing:
A. EESA readiness and final disposition of each research card.
B. Context isolation capabilities of both current environments.
C. POC test results with PASS / FAIL / BLOCKED / NOT TESTABLE and supporting evidence.
D. Remaining information-leakage channels.
E. Recommended execution architecture and justification.
F. Required changes, estimated costs, and operational limitations.
G. One clear recommendation: READY or NOT READY for an isolated-context EESA SHADOW phase.
Explain strategic decisions in plain language. Do not ask the owner to resolve routine implementation details.
10. Non-negotiable boundaries

* EESA production mode remains disabled.
* Do not start SHADOW or ADVISORY.
* Memory V1.1 remains active_shadow.
* Reward influence remains 0.
* CANARY remains OFF.
* Equilibrium Engine remains unchanged.
* Existing external contribution policy and WIP limits remain unchanged.
* No artificial activity or fabricated experience.
* No threats of termination, replacement, or resource withdrawal as motivation.
* No unsolicited external communication.
* No additional paid infrastructure without approval.
* Preserve all historical evidence and intervention transparency.

The objective is not to maximize activity.
The objective is to establish an architecture in which useful agent adaptation, learning, and autonomy can be observed and evaluated with credible evidence.
Proceed autonomously within these boundaries.
