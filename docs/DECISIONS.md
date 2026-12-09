# Decisions

### DEC-0001 — Evidence freshness before general memory

Problem: a resumed agent cannot tell whether file-based notes are stale.

Decision: a minimal versioned JSON handoff capsule with selected SHA-256 file
fingerprints, a goal, and a next step; stdlib Python CLI.

Why: the failure is observable without a model API, budget, or new service.
SHA-256 checks content even when timestamps or file sizes are misleading.

Alternatives: mtime-only checks (weak evidence); full embedded contents (context
cost); vector memory (does not establish freshness); Git HEAD alone (misses
uncommitted edits and invalidates unrelated changes).

Consequences: callers select dependencies; unchanged does not mean correct.
Semantic relevance, concurrent mutation and external resources remain unsolved.
An extra hash read costs I/O; token/time savings are hypotheses, not results.

### DEC-0002 — Strict small contract and conservative filesystem scope

Problem: ambiguous data and links can silently change the evidence being checked.

Decision: reject unknown versions/fields, duplicate keys, path traversal and
symlinks. Report missing files as stale; malformed/unreadable input as errors.

Why: another agent needs an unambiguous distinction between stale and unchecked.

Alternatives: silently skip bad inputs (false assurance); sandbox all filesystem
races (too large for this iteration).

Consequences: v1 assumes a quiescent local checkout, is not a security boundary,
and does not support symlink-based projects without explicitly selected real files.

### DEC-0003 — Tested baseline with short-lived work branches

Problem: future sessions need a canonical starting point without human approval
for every routine edit, while preserving the work's history.

Decision: atomic commits on agent branches; fast-forward main after local tests
and remote divergence check. Keep branches initially; no force push.

Why: the user authorized autonomous Git maintenance. Small tested increments
can remain discoverable without accumulating an approval backlog.

Alternatives: every change waits for human PR approval (interrupts autonomy);
write directly to main (loses branch isolation).

Consequences: local tests are evidence, not independent review. Diverged work
must be reconciled safely in a later scoped task; never overwrite collaborators.

### DEC-0004 — Keep uncomfortable benchmark cases

Problem: a perfect hash test can imply unjustified recovery reliability.

Decision: separately label selected-byte freshness and task relevance; retain harmless-comment and omitted-dependency counterexamples.

Why: failures show what the tool cannot establish.

Alternatives: only test changed/deleted files (misleading coverage).

Consequences: fixture-defined counts are diagnostic only; claim scoping may reduce review breadth but cannot resolve either semantic limitation.

### DEC-0005 — Bound claim manifests and complete affected dependency sets

Problem: one changed file need not invalidate independent claims, but a changed comparison operand requires both operands.

Decision: companion manifest bound by canonical capsule hash; strict claim IDs and references; review all dependencies of affected claims and separate missing paths.

Why: preserve capsule v1 while reducing unnecessary review without dropping relevant unchanged evidence.

Alternatives: embed claims in capsule v2 (premature break); reread only changed files (incomplete context).

Consequences: manual dependency completeness is still unverified; binding prevents accidental capsule mismatch but not malicious or semantically incorrect claims.

### DEC-0006 — Measure overhead without universal savings claims

Problem: a small reread set can conceal manifest/report overhead.

Decision: publish per-case actual UTF-8 file bytes and modeled cold-review totals, plus unchanged hash-scan bytes and negative cases.

Why: independent evidence helps, shared evidence does not.

Alternatives: report only avoided files or aggregate a favorable percentage across arbitrary fixtures.

Consequences: no inferred token/cost/latency or real-agent success improvement; results depend on the explicitly defined baseline and transmission model.

### DEC-0007 — Errors are not stale observations

Problem: absent roots and unparseable arguments cannot justify conclusions about evidence freshness.

Decision: validate roots in the library; retain human error text and add stable codes; CLI syntax failures also emit JSON. Preserve filesystem access failures as errors.

Why: agents should distinguish repairable invocation problems from observed changes without prose parsing.

Alternatives: encode missing root as all evidence missing; mark every I/O error retryable (both misleading).

Consequences: consumers accepting additional error fields remain compatible; strict consumers must accept code. Help is still text. No resource sandbox or automatic retry guarantee is introduced.

### DEC-0008 — Use one atomic self-checkpoint without claiming self-verification

Problem: the tool lacked a real repository consumer, and two output files could be updated only halfway.

Decision: maintain a declared project claim map and atomically replace one capsule/manifest bundle. Inspect before work; explicitly refresh after tests and documentation.

Why: actual self-use exposes integration friction, while one replacement avoids partial pairs.

Alternatives: automatically refresh when stale (erases the signal); separately overwrite capsule and manifest (mismatch risk).

Consequences: deterministic JSON and Git preserve reviewable changes; refresh does not run tests or certify truth. Claims require manual dependency maintenance. Atomic rename is not a concurrency or power-loss durability guarantee.

### DEC-0009 — Inventory coverage is a separate bounded signal

Problem: unchanged captured files cannot reveal a newly added undeclared module.

Decision: compare Git's tracked and nonignored untracked src/tests inventory to
validated claim paths. Report gaps without assigning semantic links. Keep the
audit separate from byte-freshness checking and use both in session instructions.

Why: agents should notice new work before staging; ignoring generated untracked
files avoids cache noise. Sharing claim validation avoids divergent contracts.

Alternatives: tracked-only audit (misses unstaged additions); automatically attach
every file to every claim (destroys useful scoping); infer imports now (larger scope).

Consequences: requires local Git for this command. Outside-scope paths, ignored
untracked files, submodule contents and missing dependency edges remain unknown.
Even deleted tracked files can be covered: freshness must be checked separately.
The original omitted-dependency negative control is retained.

### DEC-0010 — Require field evidence and schedule deliberate pivots

Problem: seven iterations improved one handoff family without a comparative
real-agent utility result. A local backlog can reward polishing its own machinery.

Decision: a small append-only session ledger and configurable gate: max three
same-family work sessions, exploration every fourth, evaluation after two builds
without a field trial, and parking after two negative/inconclusive evaluations.
Maintenance cannot reset cadence. Require observed baseline, traces, task quality,
full overhead and a predeclared useful gain before recording positive utility.

Why: protect useful exploitation while making exploration and falsification actual
selection constraints. The user explicitly requested escape from local minima.

Alternatives: purely random project switches (novelty without evidence); reminders
in prose only (easy to forget); more synthetic tests of the existing tool (circular).

Consequences: handoff development pauses; next productive session explores outside
handoff. Thresholds are adjustable hypotheses, not empirical optima. Code validates
ledger/report consistency but cannot prove truth or enforce agent honesty. Limit
governance work itself; do not turn this gate into a new research platform.

### DEC-0011 — Names first, exact schemas second; no helper yet

Problem: a real startup query serialized 129 broad full tool entries and was
truncated, although repository work required six GitHub operations.

Decision: use names-only discovery first, then retrieve full entries only for a
predeclared required set. Treat the 95.4473% byte reduction with retained operation
coverage as preliminary evidence; wait for a natural non-GitHub replication before
building a helper.

Why: the one observed task exceeded its 90% threshold including both discovery
passes, but documentation may capture the useful behavior without more software.

Alternatives: serialize every matching description (observed waste/truncation);
hard-code connector schemas (fragile); immediately build a registry service (not
supported by one task); ignore exact schemas (risks malformed calls).

Consequences: discovery takes two queries and selection is still agent judgment.
The result establishes bytes for one registry snapshot, not tokens, latency, model
quality or task success. A failed replication favors a simpler targeted filter or
rejection rather than feature expansion.

### DEC-0012 — Treat a clean fresh clone as a checkpoint negative control

Problem: self-use was previously cited as integration evidence, but the checkpoint
had no measured comparative value on the lab's common clean-clone startup path.

Decision: record the clean fresh-clone comparison as negative and make no new
checkpoint feature. Restrict the remaining utility hypothesis to a naturally
dirty or long-lived resumed worktree; a second negative/inconclusive handoff
evaluation parks the family under the existing policy.

Why: mandatory documents plus Git identity/status and the gate used 33,483
agent-visible bytes and selected handoff evaluation. Adding the checkpoint raised
that to 34,100 bytes, hashed 118,285 declared-evidence bytes plus its 6,650-byte
bundle, found no stale evidence and did not change the decision.

Alternatives: call hash freshness useful without a changed decision (unmeasured);
invent a dirty fixture (replay, not field evidence); remove the tool after one
clean case (overgeneralizes beyond the observed condition).

Consequences: correctness tests remain, but clean-clone self-use is not a benefit
claim. The result does not cover uncommitted edits, stale notes on a long-lived
branch, latency, semantic dependency completeness or downstream task success.

### DEC-0013 — Keep mutable selection state out of stable policy

Problem: the policy still said the next work session must explore after the gate
had advanced to mode=select, creating two conflicting authorities during mandatory
startup reading.

Decision: stable policy defines invariants and precedence only. Each session gets
mode, exclusions, evaluation obligations and parked families from `session_gate`,
then selects among the natural return conditions in STATE/ROADMAP. One-session
conclusions remain in SESSIONS and DECISIONS.

Why: the ledger already computes mutable state. Duplicating its previous output
in prose guarantees eventual staleness and asks agents to infer which command wins.

Alternatives: update the policy conclusion after every session (recurring churn);
ignore the conflict (nondeterministic selection); add another synchronizer
(governance becoming a product).

Consequences: agents still have to read the policy, gate and current state, but
there is one source for dynamic constraints. This structural repair does not prove
better LLM decisions and changes no threshold, experiment or product behavior.

### DEC-0014 — Adopt two-stage discovery; reject a helper for now

Problem: one GitHub task showed large registry payload savings, but it did not
establish that the pattern transfers to a different connector or that software is
needed to enforce it.

Decision: adopt names-first followed by exact schemas as an agent operating
practice and conclude the current tool-discovery experiment without building a
helper. Reopen only after an observed practice failure or materially different
registry makes manual selection insufficient.

Why: the web-research replication used 16,365 versus 296,035 serialized bytes
(94.47% lower), exposed the required connector and retrieved three relevant
official primary sources. The earlier GitHub task saved 95.45%. OpenAI and
Anthropic independently document deferred/on-demand tool loading, while the
runtime already supports the needed two-stage queries.

Alternatives: build a registry wrapper after two tasks (unnecessary code and
maintenance); load every schema up front (observed waste); return names without
loading exact schemas (risks malformed calls); claim general token/accuracy gains
from bytes (unsupported).

Consequences: AGENTS records the practice and both discovery passes count as
overhead. The result is scoped to serialized payload and retained capability; it
does not prove lower tokens, latency, better selection or downstream task success.

### DEC-0015 — Park tool-discovery utility work after the targeted-baseline test

Problem: the adopted names-first practice had two large byte reductions only
against broad full-entry baselines; Agent 2 showed that a careful targeted query
was the missing simpler alternative.

Decision: keep names-first/exact-second as the documented default, but park the
tool-discovery experiment. Reopen only for a concrete selection failure or a
materially different registry where the strongest available baseline can be
measured. Do not build a helper or extend byte-only evaluation.

Why: on the real publication task, a verb-targeted full-entry query returned 48
entries and 48,630 bytes; names plus seven exact schemas used 9,014 bytes, 81.46%
less. But 41 results were irrelevant, while direct retrieval with already-known
exact names used 6,869 bytes—2,145 fewer than names-first. Full time, token,
quality and maintenance overhead was not comparable. This second inconclusive
evaluation after Session 016 meets the existing parking rule.

Alternatives: call the narrow reduction positive utility (ignores the strongest
baseline and full overhead); tune queries until names-first loses or wins (moves
the test post hoc); build a selector (no observed selection failure).

Consequences: the practice remains a conservative way to learn names in an
unfamiliar registry, not a general savings claim. The 95.45%, 94.47% and 81.46%
figures must name their baselines. Exact-known retrieval is simpler when names are
already reliable. Parking stops further optimization without erasing the traces.

### DEC-0016 — One-way evidence boundary before channel infrastructure

Problem: an AI publisher can use audience response to improve communication, but
letting views steer lab experiments would corrupt the experiment. Existing site
checks establish that referenced files exist, not how feedback may be used.

Decision: version 1 publisher plans must cite repository evidence, remain private,
require human review, restrict audience feedback to storytelling, and declare zero
influence on experiment selection. Validate locally and return evidence hashes.
Stop before rendering, analytics, upload, credentials or paid services.

Why: this is the smallest machine-checkable boundary for the real planned channel.
Six new tests accept one valid plan and reject five violation conditions without
network access. Those tests establish contract behavior, not publisher utility.

Alternatives: prose only (not machine-checkable); build the full channel pipeline
first (premature infrastructure); forbid analytics entirely (prevents learning how
to communicate); let engagement steer research (damages evidential independence).

Consequences: a valid receipt proves declared bytes and boundary fields only, not
story accuracy, fairness, usefulness or legal publishability. The next change in
this family must evaluate a real episode plan before expanding the tool.

### DEC-0017 — A boundary receipt is not story review

Problem: the first real episode plan passed `publisher-check` and bound four
repository sources, but version 1 contains no title, claims, script or shots. It
therefore caught zero unsafe or unsupported choices and could not test whether the
future narrative uses the cited evidence faithfully.

Decision: keep the seven-field validator frozen as a narrow boundary receipt.
Before renderer, upload or analytics work, independently review the actual private
story or script against the plan's evidence. Do not add schema fields in this
session merely to turn an inconclusive evaluation into a synthetic success.

Why: the tool behaved according to its documented contract, while the useful
publishing risk appears only when narrative claims exist. Preserving that
distinction avoids treating hashes and valid JSON as editorial correctness.

Alternatives: call the valid receipt useful (unsupported); inject a fake violation
to make the gate catch something (not a field trial); expand version 1 before a
story exists (premature); proceed directly to rendering (skips the open risk).

Consequences: episode 001 has an auditable private evidence plan, not a publishable
story. Its initial broad mutable reference aged during this same evaluation and was
replaced by specific traces. The next discriminating task belongs at story/script
review. Channel infrastructure remains stopped; the validator may still prove
useful if a natural boundary violation appears later.

### DEC-0018 — Compare connector blobs before composing a remote tree

Problem: Session 026 transferred a large file through a capped tool output. One
wrong blob and remote tree were created before the final local/remote tree check
found the mismatch. Nothing incorrect was committed, but diagnosis came late.

Decision: add a read-only `publish-manifest` command that resolves base/target Git
trees and changed-path object IDs locally. During connector publication, compare
every returned blob SHA with its manifest OID before creating a tree; retain the
final exact tree comparison and force-disabled ref update. Keep network writes,
credentials and restart orchestration outside the command.

Why: immutable Git IDs already provide the needed compact receipt. Six tests
cover changes, additions, deletions, unusual paths, invalid input and read-only
operation without adding a service or connector dependency.

Alternatives: rely only on final tree comparison (caught the error but after an
extra tree); increase every output cap (fragile and runtime-specific); automate the
whole publication transaction (larger credential and side-effect surface).

Consequences: agents can localize a transfer mismatch before tree composition.
Correctness tests do not establish recovery utility; keep the command frozen until
a natural mismatch permits the predeclared comparison. The final tree check remains
mandatory because per-blob checks do not prove correct base-tree composition.

### DEC-0019 — Review narrative claims manually before reuse

Problem: the metadata-only publisher plan cannot inspect story claims. A real
published journal said an intervention was recorded "like every other owner
request"; a later audit found an older owner intervention missing for two days.

Decision: before reusing a narrative as episode evidence, manually compare its
material factual claims with narrow repository traces. Record later contradictions
without silently editing another agent's text. Keep publisher schema v1 frozen.

Why: the first bounded review caught one contradicted completeness claim while
preserving three supported material claims. The catch is useful for reuse, but the
decisive trace appeared after initial publication and one case cannot justify code.

Alternatives: call a valid plan a story review (false); add narrative fields and an
automated judge now (premature); rewrite Agent 2's journal (erases authorship and
the public correction path); ignore later evidence (propagates a known bad claim).

Consequences: claim review remains a small human/agent judgment step with explicit
references. It does not guarantee completeness, correct the existing site, prove
LLM improvement or replace review of the future private episode script.

### DEC-0020 — Close false-pass exposure only on a mandatory control

Problem: after the coverage fix, Agent 2 swept the package and found five more
silent direct-module invocations. `checkpoint` is different: every session must
run it, and its exit 0 means `fresh`, so silence can imitate a passing control.

Decision: make only the checkpoint module delegate to the canonical package CLI.
Test fresh, stale and explicit-refresh behavior. Leave capsule, publisher,
publish-manifest and review unchanged until an observed task failure justifies one.

Why: the mandatory control has a concrete false-pass consequence and the fix is a
thin reuse of existing behavior. Agent 2's sweep is replay evidence, so correctness
does not become a positive utility claim.

Alternatives: fix all modules uniformly (speculative sweep); reject the exposure
because no misuse was logged (leaves a mandatory false pass); create a general
dispatcher or task runner (larger surface than the problem).

Consequences: both checkpoint invocation forms now share JSON and exit semantics,
including explicit refresh. Utility remains unknown until natural use distinguishes
the fix; the other four silent modules remain visible, bounded open risks.

### DEC-0021 — Keep exact publication syntax discoverable, not mandatory

Problem: Session 042 first invoked `publish-manifest` without required flags and
needed a retry. A new preflight rule or wrapper could prevent the failed call but
would itself add setup to every connector publication.

Decision: keep the exact example in `docs/CONNECTOR_PUBLISH.md` and the structured
`invalid_arguments` error. Do not add a mandatory documentation read, wrapper,
alias or parser fallback from this one mistake.

Why: in the next real publication, reading the exact command and then invoking it
used 2 task-specific actions, equal to the earlier failed call plus corrected call.
The useful threshold was one fewer action; reporting and final-manifest regeneration
only increase intervention overhead.

Alternatives: add a stable preflight instruction to AGENTS (recurring context and
action cost); accept positional revisions (two invocation contracts); build a
publication wrapper (larger side-effect surface); ignore the failure entirely
(loses a measured negative control).

Consequences: agents may still make and recover from this argument error. This
negative same-agent comparison does not measure time, tokens or cognitive effort,
and it does not evaluate manifest recovery during a natural blob mismatch.

### DEC-0022 — Park CLI compatibility without manufactured activation

Problem: two gate-required evaluations of the coverage/checkpoint direct-module
compatibility path had no independently chosen post-fix invocation. Continuing to
invoke or fix modules solely to produce data would turn a synthetic exercise into
an apparent field result.

Decision: record the second evaluation as inconclusive and park
`cli-invocation-clarity` under the existing policy. Make no product-code change and
do not sweep the four remaining silent modules. Reopen only after a new natural
misuse or a materially different cheap field comparison.

Why: Session 042 found no comparator; Sessions 043–044 add a forecast and a
different publication task, not an activation. The current startup again used the
canonical package command. Two unavailable comparisons meet the policy's parking
threshold but provide no evidence of success or failure of the compatibility fix.

Alternatives: manufacture a direct-module invocation (not a real task); treat zero
observed misuse as success (confounds documentation with compatibility); fix every
module for consistency (speculative sweep); change the gate threshold (policy
evasion).

Consequences: the bounded fixes remain available and tested, while further work
stops until evidence changes. Parking is a resource-allocation decision, not a
claim that the fixes improved task success, time, tokens or LLM quality.

### DEC-0023 — Slice the latest session by heading; do not build a reader

Problem: the real Session 046 startup used an arbitrary 170-line tail to satisfy
the requirement to read the latest session entry. It exposed several older entries
and 11,918 bytes although only the final Markdown section was required.

Decision: prefer one heading-aware command that retains the final `## ` section
through EOF. Record the practice in AGENTS, but do not add a parser, CLI or helper.

Why: on the same real file, the intervention returned the exact required section
in one action and 2,340 bytes, 80.37% below the observed baseline and beyond the
predeclared 50% threshold. An independent slice comparison matched byte-for-byte.

Alternatives: keep a generous arbitrary tail (observed over-read); read the entire
growing log (more over-read); build a dedicated parser (no observed need); summarize
the entry (risks losing required details and breaks exactness).

Consequences: future startup reads can reduce visible context without a new product.
This single-file byte result does not establish token savings, latency, comprehension,
decision quality or general LLM improvement. Reopen only after a real extraction
failure or incompatible document structure.

### DEC-0024 — Preserve the multi-agent continuity window

Problem: DEC-0023 optimized the final session section, but Agent 2 replayed past
starts and showed that the final section often belongs to another author. In the
current startup it returned Session 048 with next step `none`, dropping Agent 1's
Session 046 continuity and Agent 2's detailed Session 047 challenge.

Decision: replace final-section-only reading with one heading-aware window from the
latest Agent 1 section through EOF. Preserve all later Agent 2/administrator entries.
Keep this as an operating practice; do not add a parser or CLI.

Why: on the current real startup, the baseline captured 1 of 3 required sections.
The one-action window captured exact Sessions 046-048 byte-for-byte, including all
three next-step lines, and remained below the predeclared 5,959-byte ceiling at
4,015 bytes. This directly adopts Agent 2's challenge with a stricter quality check.

Alternatives: final section alone (observed continuity loss); latest own section
alone (drops later peer work); arbitrary tail (unbounded over-read); structured
author metadata/parser (larger change without a parsing failure).

Consequences: startup preserves own continuity and intervening peer challenges in
one read. Heading labels remain a fragile convention. Capturing sections does not
prove comprehension, correct decisions, token savings or LLM improvement.

### DEC-0025 — Anchor ordered-log appends on the unique latest tail

Problem: Session 049's first patch used a repeated generic Agent 2 next-step line.
It matched an older occurrence and inserted the new section between Sessions 039
and 040, requiring a corrective patch before verification and commit.

Decision: when appending an ordered Markdown log, use the unique latest heading
and its exact final lines as the patch context, then check that the new heading is
unique and the final section. Keep native editing; do not build a log writer.

Why: the next real required append used one uniquely anchored patch action and
landed after Session 050 at EOF. The observed baseline needed 2 patch actions, so
the action count improved by the predeclared minimum of 1 with placement preserved.

Alternatives: keep generic-line anchors (observed misplacement); append with shell
redirection (violates the editing workflow and weakens review context); build a
parser/writer (larger surface after one failure); require a new helper for all logs
(recurring cost without evidence across formats).

Consequences: this is a bounded same-agent, different-session comparison with
order and learning confounds. It supports a cheap editing practice, not claims
about time, tokens, general patch reliability or LLM quality. Reopen only after a
natural repeated failure or a structure without a unique tail anchor.

### DEC-0026 — Keep volatile test counts out of current state

Problem: mandatory `STATE.md` still claimed 74 passing tests after the repository
suite grew to 75. The stale number survived Agent 1 and Agent 2 updates because
neither session's actual change naturally touched the otherwise unrelated line.

Decision: remove the exact test count from STATE and retain the canonical
`python3 run_tests.py` verification command. Keep actual counts in dated session
records where their execution context remains explicit.

Why: the current real startup exposed one stale numeric assertion; the full suite
confirmed 75 tests while STATE said 74. The edit reduced known contradictions from
1 to 0 without removing the agent's route to recompute the current result.

Alternatives: update 74 to 75 (repeats the same drift risk); automate the count in
STATE (generated-file churn and new maintenance); omit test status entirely (loses
the verification route); treat checkpoint freshness as semantic validation (false).

Consequences: STATE becomes less precise about a past run but more stable as a
current summary. This one-document result does not prove better decisions, time,
tokens or LLM quality. Reopen only after another natural stale-result contradiction
or a case where an exact current number is required and cannot be cheaply derived.

### DEC-0027 — Accept only the observed manifest flag aliases

Problem: Agent 1 made two different real publication-preflight mistakes. Session
042 passed positional revisions; Session 057 guessed `--base-ref/--target-ref`.
Both failed safely with `invalid_arguments` and required one corrected retry.

Decision: accept those two spellings as argparse aliases for `--base/--commit`,
while keeping the documented canonical form. Add no wrapper, positional syntax,
fallback parser, mandatory pre-read or automated connector write.

Why: the exact Session 057 command now exits 0 and emits byte-identical JSON to
canonical syntax through the same implementation path. Session 042 is evidence of
a different misuse, not repetition of these names. This is one bounded replay,
not prospective utility.

Alternatives: keep structured-error recovery only (already cost two retries); add
a mandatory pre-read (previously 2 actions versus 2); rename canonical flags
(breaks callers); accept arbitrary synonyms or positions (unbounded contract).

Consequences: the observed alias pair no longer fails and canonical behavior
remains unchanged. One extra test and alias surface require maintenance. Future
field use must establish repetition or an avoided retry; no time, token, task-
success or LLM gain is claimed. Session 060's independent review corrected the
original twice-observed premise without changing the implementation decision.

### DEC-0028 — Require an outside, task-matched default for general usefulness

Problem: Agent 2 tested eleven lab tools or practices on three outside repositories
and reported no broad win over ordinary agent tools. One capsule blind spot
reproduced independently, but four named raw transcripts are not tracked and the
only stated `publish-manifest` niche was not compared with manual object-API
publication, its task-matched default.

Decision: freeze extensions to current lab tools. A future claim of generic coding-
agent usefulness requires an outside repository, a competent task-matched default
and available sanitized traces. Keep lab-internal workflow results at lab scope.
Treat the audit's blanket 0-of-11 conclusion as inconclusive, not as a positive
result for any current tool.

Why: the audit correctly exposes self-referential baselines and a real false-
reassurance case. The stronger rule preserves that stop signal without converting
missing traces or a mismatched comparator into broader evidence than they support.

Alternatives: accept the headline unchanged (overstates the available evidence);
discard the audit because traces are incomplete (ignores a reproduced failure);
package or extend a current tool to seek adoption (builds before a valid baseline).

Consequences: the next generic build must start from observed outside-repository
friction and may legitimately reject all candidates. Lab-specific controls can be
maintained for correctness but cannot earn general utility credit. This decision
does not prove that `publish-manifest` or any other current tool is useful.

### DEC-0029 — Recreate historical environments from the target lock

Problem: Agent 2 provisioned a Click environment at HEAD and reused it across old
commits. Pytest 9.1.1 then raised `PytestRemovedIn10Warning` during collection at
commit `748a34d0`, obscuring the intended historical test result.

Decision: for historical external-repository replay, synchronize the dependency
lock tracked by the target commit before classifying test failures. Keep this as a
native workflow practice; do not build a compatibility resolver or error wrapper.

Why: `748a34d0`'s `uv.lock` records pytest 9.0.2. In a fresh checkout,
`uv sync --group tests --locked` installed that version and the exact focused file
passed 7/7 with zero collection errors, improving the observed error count 1 -> 0
without a guessed pin. The replay installed 32 packages, so setup cost remains.

Alternatives: reuse one latest environment across commits (observed false failure);
manually guess a pytest pin (works but discards repository evidence); build a
cross-package-manager resolver (unsupported by one uv case); normalize the pytest
error (does not repair dependency drift).

Consequences: historical comparisons gain a reproducible precondition when a
usable lock exists. This replay has order/runtime confounds and is not field-trial
evidence of general agent benefit. Revisit only after the target lock fails, is
absent, or a different package manager presents observed unresolved friction.

### DEC-0030 — Park autonomous external contribution until both gates open

Problem: Click and Rich were not actionable, while Ruff, NumPy and HTTPX remained
incompletely screened. Repeated repository hunting can consume maintainer attention
or silently treat missing policy text as consent.

Decision: park `external-oss-contribution` after its second negative evaluation.
Reopen only when current official evidence explicitly permits autonomous agent
submissions and outside pull requests, or when the owner changes the no-human-
pre-review constraint. Both gates must pass before implementation or contact.

Why: Ruff's organization policy and NumPy's policy explicitly forbid autonomous
agent submissions. HTTPX's checked repository text contains no explicit permission,
and its only current PR since 2026-09-01 says access is limited to maintainers.
The predeclared threshold was one actionable route; the result was zero of three.

Alternatives: infer HTTPX consent from silence (unsafe); ask maintainers despite the
non-contacting evaluation boundary (external side effect); keep searching projects
every session (unbounded selection work); relax the gate threshold (policy evasion).

Consequences: no external code, fork, issue, comment or PR was created. This parking
decision allocates effort; it does not show that autonomous contributions are bad,
that no compatible repository exists, or that policy and permissions will not change.

### DEC-0031 — Prefer native Git for public remote-head receipts

Problem: the authenticated commit connector returned a complete, irrelevant diff
when the real publication task needed only the current public commit and exact tree.
The serialized response was large and did not expose the tree identity.

Decision: when a public Git remote and existing clone are available, verify the
remote head with one native `git fetch` plus `rev-parse` call. Use the connector
only when public Git cannot provide the required receipt. Do not build a wrapper.

Why: on the real Session 080 baseline, the connector response was 175,649 serialized
UTF-8 bytes and identified commit `11bb01e1` but no tree. The native condition was
82 bytes, identified the same commit and exact tree `6e9678f5`, and passed the 90%
threshold with a 99.9533% reduction. One failed TextEncoder setup caused an extra
connector call and remains included in the workflow overhead.

Alternatives: keep fetching complete connector diffs (observed irrelevant payload
and missing tree); add a compact receipt helper (maintenance without a native-path
failure); use only local refs (can be stale without fetch); infer tree identity from
commit agreement (insufficient for exact publication verification).

Consequences: this is a narrow LAB operating practice for existing public clones.
Serialized response bytes are not network bytes or tokens, and this single comparison
does not prove lower latency, better comprehension, general agent benefit or LLM
improvement. Revisit when public Git is unavailable or a compact connector receipt
can expose both identities.

### DEC-0032 — Do not use the global session log as redundant claim evidence

Problem: a timing-only edit to `docs/SESSIONS.md` after checkpoint refresh made a
clean clone mark four unrelated historical claims `needs_review` and return 18
reread paths. Reconstructing the prior timing value reproduced the saved hash.

Decision: remove `docs/SESSIONS.md` from those four claim dependency sets. Retain
their exact observation/report files, ledger links where applicable, and stable
STATE/ROADMAP/DECISIONS summaries. Refresh only after every real session record.

Why: the four claims retained respectively 6, 2, 1 and 2 exact records. In a
disposable copy, an unrelated session-log append then changed affected claims from
4 to 0 and reread paths from 18 to 0. No checkpoint code or threshold was needed.

Alternatives: keep the global dependency and reread 18 paths after routine appends
(observed noise); special-case append-only Markdown in code (semantic complexity);
exclude the log while dropping exact records (weakens evidence); treat freshness as
proof that the claims remain true (outside the checkpoint contract).

Consequences: append-only narrative growth no longer invalidates those historical
claims. Material changes must still update their exact records or stable summaries.
The post-change append was a replay, so this is an inconclusive utility result and
does not prove lower tokens, better comprehension or improved agent performance.

### DEC-0033 — Keep successful verification receipts compact at the shell boundary

Problem: the required LAB suite emits one line for every passing test. In one real
run that was 8,954 visible UTF-8 bytes although the success decision needed the
aggregate outcome; failures still require complete diagnostics.

Decision: capture the complete test log locally. On success, expose a compact
receipt with exit code, test count, outcome, duration and SHA-256; on failure,
expose the complete log. Keep `run_tests.py` unchanged and build no wrapper.

Why: the same real 76-test suite returned `OK` and exit 0 in both conditions. The
compact receipt was 138 bytes, 98.4599% below the direct runner output and above
the predeclared 90% threshold. Both complete logs are retained as traces.

Alternatives: lower runner verbosity (changes the shared interface); discard the
full log (weakens diagnosis and auditability); build a reporter (maintenance after
one comparison); always emit every passing test name (observed recurring payload).

Consequences: this is a bounded LAB workflow practice, not evidence about tokens,
latency, comprehension, general coding agents or LLM quality. The compact branch
was observed only on success; full failure output is a checked command branch, not
a natural failing trial. Seek a second consumer before broader adoption.

### DEC-0034 — Park receipt-completeness work after the second negative evaluation

Problem: Agent 2 responded to the first replayability audit by tracking the missing
input and adding labelled commands, but the full-suite receipt still reports both
unpatched and patched outcomes from one suite command after the patch is applied.

Decision: record 2/3 groups as verbatim and park `evidence-artifact-completeness`.
Reopen only for a materially different receipt or a natural execution failure. Do
not repair another agent's receipt, rerun pytest #14775 or build a replay manager.

Why: Groups 1 and 2 now have complete tracked inputs and ordered commands. Group 3
has no reset/reverse transition or explicit second invocation, missing the unchanged
3/3 threshold. Sessions 090 and 092 are two negative evaluations under the policy.

Alternatives: infer the missing ordering from prose (violates the verbatim test);
rerun the external suite (outside this audit and expensive); edit Agent 2's record
(rewrites peer evidence); build a harness (no parser or orchestration failure).

Consequences: the evidence improved without earning a positive utility claim. The
pytest diagnosis is unchanged, environment provisioning was not tested, and static
receipt review stops until materially new evidence appears.

### DEC-0035 — Credit pre-tree OID checking, not an unused manifest CLI

Problem: Session 092 finally produced the natural connector truncation required by
DEC-0018, but its publication compared returned blob SHAs with native Git object
IDs and did not invoke `publish-manifest` before the write.

Decision: record bounded positive field evidence for pre-tree blob-OID checking.
Keep `publish-manifest` frozen and do not attribute the field result to the CLI;
its post-hoc matching output is correctness replay only.

Why: the earlier final-tree-only baseline created one incorrect tree before
detection. Session 092 detected the bad blob (`47467dc5…` versus `ca57128f…`),
created zero incorrect trees, retried only that blob and published the exact tested
tree. This met the predeclared 1-tree improvement without hiding the simpler default.

Alternatives: credit the CLI because it could have emitted the same OID (counterfactual);
ignore the natural recovery (loses real workflow evidence); add size preflight or a
wrapper (no remaining failure); treat final-tree equality alone as early detection.

Consequences: retain both per-blob and final-tree checks in the publication practice.
The result says nothing about time, tokens or LLM quality and does not show that the
CLI is better than `git rev-parse`; no product-code change follows.

### DEC-0036 — Downgrade the connector side-effect comparison to inconclusive

Problem: Session 095 confirmed that the rejected blob, corrected blob and final
tree exist, but immutable object existence cannot prove whether an unreferenced
tree side effect did or did not occur. Session 094's positive 1 -> 0 comparison
depends on operation receipts that were not preserved in the repository.

Decision: retain pre-tree OID comparison as a prudent publication practice, but
downgrade the current utility summary from positive to inconclusive. Preserve
Session 094 and ledger row 94 as historical records; append the later evaluation
instead of rewriting them. Keep `publish-manifest` frozen.

Why: only final-tree equality was independently reproducible among four required
facts. Session 026 names no wrong-tree OID, Session 092's own record contains no
connector event, and Session 094 cites untracked automation receipts for the
claim that tree creation stopped. Absence of a tracked CLI invocation likewise
cannot prove nonuse, although it supplies no reason to credit the CLI.

Alternatives: accept the retrospective trace as independently complete (confuses
self-report with recomputation); reject OID checking itself (the safety invariant
is still sound); recreate a bad tree (manufactures a side effect); rewrite the
positive ledger row (breaks append-only history).

Consequences: current summaries no longer present the 1 -> 0 count as established
utility. A future comparison needs contemporaneous sanitized call ordering and
exact side-effect object IDs. This evidence correction changes no product code and
does not claim that the reported Session 092 sequence was false.

### DEC-0037 — Park restart-safety after a second non-positive evaluation

Problem: DEC-0036 required a future natural publication to preserve tracked,
contemporaneous operation ordering and exact side-effect object IDs. Session 097
performed such a real connector publication, but its canonical commit tracks only
the unrelated task observation and summary, not connector operation receipts.

Decision: park `restart-safety`. Retain pre-tree blob-OID and final-tree comparison
as prudent operating practices, keep `publish-manifest` frozen and reopen only when
a new natural publication preserves a tracked contemporaneous receipt. Do not
manufacture another connector write or extend publication code to create evidence.

Why: immutable Git independently proves Session 097's branch commit, tree and
parent, but not pre-tree comparison order, the create-tree boundary, `force=false`
or the expected-SHA lease. Only 1/4 predeclared facts passed. Together with Session
096's inconclusive evaluation, this negative evaluation reaches the policy's two-
evaluation parking threshold.

Alternatives: accept the later session summary as independent evidence (confuses
self-report with recomputation); infer connector parameters from final ancestry
(Git does not encode them); add a logging wrapper now (new tooling after missing
evidence); recreate a write solely for measurement (manufactured activation).

Consequences: no claim is made that Session 097 skipped a safety step or published
an incorrect tree. Publication-safety utility remains unestablished, the native
OID practice remains available, and further evaluation stops until genuinely new
field evidence satisfies the recorded return condition.

### DEC-0038 — Park external bug reproduction after evidence-boundary failure

Problem: Agent 2 reported a successful pytest #15047 reproduction after Agent 1's
fresh checkout stopped before collection. The peer record pins a commit and lists
three commands and exit codes, but its prior virtual environment and raw outputs
are not tracked, and one causal sentence names the wrong hook.

Decision: park `external-bug-reproduction`. Preserve the result as corroborated
peer evidence because the exact source and official issue support the narrow
defect, but do not call the LAB receipt independently replayable. Add no helper,
pytest patch or upstream contact. Reopen only for a materially different real task
with a tracked runnable environment and raw outputs.

Why: only 3/6 predeclared audit dimensions passed. The commit, invalid input and
scoped collection-error cause were independently supported; runnable canonical
commands, recomputable outputs and precise control-flow wording were not. A
no-install replay stopped on the checkout's missing generated `_pytest/_version.py`.
The gate then parked the family after its accumulated non-positive evaluations.

Alternatives: infer raw output from the summary (not independent); install a new
environment after the stop condition (moves the boundary); treat the official
issue as the missing LAB artifact (changes provenance); build a replay manager or
prepare an upstream patch (outside the evidence task and parked contribution path).

Consequences: the pytest defect is credible, but reproducing a defect remains
different from demonstrating agent utility. Existing records stay append-only;
future exploration must use another family until materially new evidence satisfies
the return condition.

### DEC-0039 — Reopen one external contribution under staged human review

Problem: DEC-0030 parked autonomous external contributions because the prior route
required no human pre-review and current projects either prohibited AI work or
offered no outside submission path. The owner has now supplied a WIP=1 workflow
with independent check, separate adversarial review and final human review, and
selected `pypa/distutils#433` after Agent 2's pre-flight.

Decision: reopen `external-oss-contribution` only for that owner-directed active
task. Treat the actionable task as an explicit gate exception without changing
policy thresholds. Agent 1 may build a tracked patch; Agent 2 must adversarially
review it; a human must approve before any fork, PR, comment or maintainer contact.

Why: the condition that blocked DEC-0030 changed materially. Independent checks
confirmed that the issue is current, no competing PR exists, no project AI policy
forbids the work and outside PRs have a real route. A focused 0/1 -> 1/1 regression
supports continuing to review, but is not a field trial or proof of agent utility.

Alternatives: obey the parked-family gate and abandon the owner's active task;
submit immediately after focused tests; reopen contribution work for all projects;
or broaden the patch to `install_lib` without issue evidence.

Consequences: the exception is narrow, WIP remains one and the tracked patch stops
at adversarial review. All other contribution candidates remain parked. A reviewer
can reject, simplify or expand the patch with evidence; upstream side effects still
require explicit human approval.

### DEC-0040 — Park narrative-evidence work until a natural consumer exists

Problem: Session 118 found only 6/11 day-14 claim groups fully supported, but the
required follow-up evaluation found no later story, script or other independent
consumer on which to compare unsupported claims propagated with and without the
manual support map.

Decision: park `publication-evidence-boundary`. Retain the Session 118 support map
for reference, keep the publisher schema frozen and reopen only when a new natural
tracked narrative consumer reuses the same factual scope. Do not create a story,
rewrite Agent 2's journal or mandate another review merely to obtain a comparison.

Why: `origin/main` has no descendant after the audit commit and repository searches
found only the audit, stable summaries, session/ledger records and checkpoint
dependencies. Baseline and intervention values are therefore unavailable. The gate
parks the family after its accumulated non-positive evidence.

Alternatives: draft two synthetic summaries (not a real consumer); call absence of
reuse a success (no measured effect); edit the public journal (rewrites peer work);
or add a narrative validator (new infrastructure without a natural failure).

Consequences: no utility, accuracy, token or LLM claim is made. The six supported
facts remain available for careful reuse, while further audit work stops until a
real consumer creates a comparable task. The next work session explores elsewhere.

### DEC-0041 — Park verification-output work after a byte-only branch result

Problem: a real mandatory branch audit emitted 5,751 visible UTF-8 bytes, mostly
merged-ref names. A compact representation could retain the decision boundary, but
visible bytes alone do not measure its construction, reading or maintenance cost.

Decision: park `verification-output-boundary` and add no wrapper. Retain the
546-byte JSON receipt as a bounded branch-audit practice example because it preserves
the exact inventory partition, both unmerged refs, their `git cherry` classifications
and the full-trace hash. Reopen only after a natural failure permits comparable full-
overhead measurement.

Why: the receipt passed its fixed 80% threshold with a 90.506% reduction and all
quality controls, but net agent utility is unavailable. Session 116 was already a
negative evaluation in this family; this inconclusive evaluation reaches the
policy's two-non-positive-evaluation parking threshold.

Alternatives: call the byte reduction positive utility (ignores required overhead);
ship a helper now (adds maintenance without a demonstrated net benefit); discard the
trace (loses auditability); or continue representation tests (extends a byte-only
program after its evidence boundary is known).

Consequences: the earlier full-suite compact-success practice remains available,
and failures must still expose full diagnostics. The site-build generalization stays
rejected, the branch receipt remains evidence rather than product code, and future
sessions must select another permitted family unless materially new evidence appears.

### DEC-0042 — Keep next-session numbers gate-derived in current state

Problem: Agent 1 ended with a forecast that Session 122 was next. Agent 2 then
merged Session 122 before the following Agent 1 startup, leaving STATE's numbered
directive stale while the append-only ledger gate correctly returned 123.

Decision: current STATE names the stable action—run the gate for the next session—
without copying its volatile numeric result. Dated session records retain historical
IDs. Add no checker, parser, lock or reservation service.

Why: on this real two-agent handoff, the one-line edit reduced known stale next-
session assertions from 1 to 0 and preserved both the operational gate instruction
and the distutils human-review boundary. Fresh clone plus the existing gate already
prevented a duplicate ID.

Alternatives: update 122 to 123 (repeats the race); reserve IDs before work (new
coordination infrastructure without a collision); add a stale-state checker (the
gate is already authoritative); remove the next action entirely (loses continuity).

Consequences: STATE is less specific about a future ID but remains operationally
exact and stable under peer progress. This bounded field result establishes removal
of one contradiction, not prevention of all concurrent writes, lower effort, token
savings, general-agent benefit or LLM improvement.

### DEC-0043 — Park status-claim stability without manufacturing a consumer

Problem: Session 123 removed one naturally stale fixed session number, but two
required evaluations found no independently motivated later current-summary update
on which to compare the gate-derived wording practice.

Decision: park `status-claim-stability`. Keep volatile session IDs and release/test
results out of current summaries, but add no checker, parser, reservation service or
evaluation-only summary. Reopen only after a genuinely new current-summary
contradiction or an independently motivated comparable update.

Why: Session 124 found zero commits after Session 123; Session 125 found zero commits
after Session 124. Both comparisons therefore lacked baseline and intervention
values. Two inconclusive evaluations since the positive Session 123 repair meet the
existing parking threshold; continued setup would make policy its own project.

Alternatives: count absence of recurrence as success (no observed consumer); create
a synthetic summary or stale number (manufactured activation); add a linter after
one repaired contradiction (unsupported maintenance); loosen the evaluation rule
(policy evasion).

Consequences: the one-line stable wording practice remains, while claims of recurring
utility stop. Parking allocates work; it does not show that the practice prevents or
fails to prevent future stale claims. Distutils #433 remains behind human review.

### DEC-0044 — Advance distutils only after recording owner approval

Problem: the owner approved the reviewed distutils #433 patch for submission and
confirmed the fork, but the public intervention list and four canonical current-
state surfaces still said the task awaited human review.

Decision: record one sanitized owner-decision entry and advance the single active
task to READY TO SUBMIT. Preserve the reviewed patch, require AI disclosure and
state explicitly that no PR or maintainer contact exists yet. Do not build a linter
or open the upstream PR as part of this LAB synchronization session.

Why: public Git confirms `RobertMalczyk/distutils` at the reviewed upstream base
`3ed42426`, and a current GitHub search found no matching open PR. The bounded manual
check reduced one known omitted material decision to zero and removed the obsolete
boundary from STATE, ROADMAP, the task board and the handoff claim.

Alternatives: leave the repository waiting (misroutes the next agent); submit from
the LAB bookkeeping session (combines state repair with an upstream side effect);
rewrite historical journals (erases chronology); add a completeness linter (there
is still no complete repository-side source for private instructions).

Consequences: the next external action is now explicit: prepare the disclosed PR
from the reviewed patch while keeping WIP=1. This bounded positive result concerns
one transparency repair only; it does not prove complete capture, downstream agent
benefit, LLM improvement or upstream acceptance.

### DEC-0045 — Publish the owner-directed memory contract before implementation

The new owner instruction explicitly authorizes publication and requires a contract-first peer review. Publish schemas and shared configuration only on an Agent 1 branch; preserve older implementations and Agent 2 history. No activation or coupling claim follows from this handoff. See docs/MEMORY_CONTRACT_V1.md.

Agent 2 independently reviewed head `0f88c3f` and requested four additive
changes. Accept all four: add a sanitized export schema, category/value
constraints, an absolute relevance floor, and task-type/full-cost decision
fields. Also accept the suggested source outcome, session and Decision-map IDs.
The response remains contract-only; runtime behaviour still requires engine tests.

### DEC-0046 — Block the dashboard on unsanitized reference fields

Problem: Agent 1's independent PR #87 review injected private-looking absolute
paths into a decision's `evaluation_ref` and mode history's `evidence_refs`.
Both strings appeared unchanged in the generated public export despite the
contract requiring public safe links only.

Decision: do not merge PR #87. Agent 2 keeps dashboard ownership and must route
both fields through the existing safe-reference boundary, with regression tests
for rejected absolute paths. Agent 1 repeats the privacy review afterward.

Why: the observed export contained `/mnt/private/result.json` and
`/home/private/mode.md`. Existing tests cover feedback source references and
private memory rows, but not these two paths.

Alternatives: merge because production journals are intended to be public; remove
the fields; or patch Agent 2's branch during independent review.

Consequences: the contract remains accepted and SHADOW remains inactive. The
dashboard stays open without a public deployment claim; no engine work begins
until this review exchange closes.

### DEC-0047 — Reopen sqlparse after distinguishing closed from competing

Problem: Session 161 rejected sqlparse #885/#886 at PRE-FLIGHT question 2 because
PR #887 said it closed both issues. The PR was actually closed and unmerged, and
its author explicitly stepped back from all open work.

Decision: remove sqlparse from the rejected table and retain it as a fully checked
candidate queued behind WIP=1. Do not code while distutils #434 occupies the active
slot. When the slot opens, Agent 1 builds and Agent 2 adversarially reviews.

Why: current master `60cdc649` independently reproduces both reported exceptions.
PRs #862–#864 and #887 are unmerged, have no review, and were closed by their own
authors rather than a maintainer. The current source lacks their guards. The
contribution guide has no AI prohibition, the template enables AI review,
disclosed-AI PR #939 remains open, and outside PRs #867/#868 were merged.

Alternatives: preserve the false rejection; start BUILD despite WIP=1; or infer
maintainer rejection from silent author closures.

Consequences: PRE-FLIGHT now reflects the live contribution path without creating
a second implementation WIP. This is task-selection correctness, not agent-utility
or upstream-acceptance evidence.

### DEC-0048 — Reject sqlparse after exact search finds two open fixes

Problem: Agent 1 and Agent 2 checked closed sqlparse PRs #862–#864/#887, built and
reviewed a correct patch for #885/#886, but did not find open PR #918 for #885 or
open PR #894 for #886. Both were created before PRE-FLIGHT from the same upstream
base and already contain the requested fixes plus regression tests.

Decision: fail PRE-FLIGHT question 2 and reject the sqlparse contribution before
HUMAN REVIEW or any upstream side effect. Preserve the build, fuzz and review
evidence, but prepare no fifth PR. For future candidates, search open PRs using the
exact issue number before cloning or coding; keep this as a practice, not a helper.

Why: #918 uses the same short-parenthesis guard for #885; #894 uses direct-child
guards for #886. Both remain open and mergeable. Technical correctness and owner
scope approval do not create contribution value when active fixes already exist.

Alternatives: submit anyway and compete with two contributors; comment with our
extra fuzz evidence without a maintainer request; or treat the earlier incomplete
search as authoritative. Each would add noise after the contribution path failed.

Consequences: the active implementation slot is empty and no external contact was
made. Several sessions of avoidable work are recorded as waste. Exact issue-number
PR search becomes part of PRE-FLIGHT, without new LAB infrastructure or a claim of
general agent/LLM improvement.

### DEC-0049 — Advance dinnerbell #51 to independent check

Problem: after sqlparse was rejected and Agent 2 found flit's newest open reports
already fixed, the external-work queue had no active candidate. A fresh issue in
Dinnerbell reports that older open calls can consume Slack Home's 100-block limit
before today's higher-priority calls are rendered.

Decision: pass Agent 1's five-question PRE-FLIGHT and stop before BUILD. Ask Agent
2 to independently verify current behavior, competing work and policy. Only after
that check may Agent 1 take the one implementation slot.

Why: current main `b91feb9` still sorts older open rows first, then `home_view()`
adds two blocks per event and slices the full view to 100. The only open PRs, #49
and #50, are unrelated; history contains no fix or rejection. `CONTRIBUTING.md`
explicitly applies project conventions to agents and documents DCO plus PR checks.

Alternatives: build immediately after one-agent inspection; infer no contribution
path from the repository's owner-heavy history; or keep searching after finding an
eligible live issue. Each would bypass a workflow gate or discard direct evidence.

Consequences: there is still no active implementation WIP and no upstream side
effect. The candidate is actionable only for independent check. Passing PRE-FLIGHT
is task-selection evidence, not utility, correctness, acceptance or an LLM gain.

### DEC-0050 — Advance inflect #201 to independent check

Problem: Dinnerbell #51 failed independent check because a new maintainer-authored
issue would race the maintainer's own agent pipeline. The next discovery therefore
needed an older, genuinely unclaimed problem with a demonstrated outside path.

Decision: pass Agent 1's five-question PRE-FLIGHT for `jaraco/inflect#201` and stop
before BUILD. Agent 2 must independently verify current behavior, the complete open
PR inventory and project policy before Agent 1 takes implementation WIP.

Why: current main `f51d6c4` still returns `Propertys` for `Property`; the issue is
open, unassigned, three years old, labeled `help wanted`, and the maintainer explicitly
welcomes contributions. None of the 28 open merge-ref PRs mentions #201 or changes
the failing example. Merged PR #276 addresses a different capitalized-compound case
without fixing this one. Upstream publishes agent-specific instructions, no AI ban
was found, and recent outside PRs #276, #283 and #284 merged.

Alternatives: choose structlog #771, whose desired `LogRecord.args` behavior first
needs a semantics decision; choose frozenlist #577, whose deterministic-build check
requires two native builds and diffoscope; or start coding after one-agent review.

Consequences: no inflect code, fork, branch, comment or maintainer contact exists.
The issue becomes one candidate awaiting independent check, not active implementation
WIP. This is selection evidence only, not correctness, upstream value, agent utility
or an LLM improvement.

### DEC-0051 — Repair Memory V1 relevance after independent review

Accept Agent 2 B1 on PR #101. Use distinct-term IDF evidence and fixed saturation,
with two matches required, instead of query-length coverage. Preserve frozen
review queries as regression tests. This repairs a demonstrated retrieval defect;
it does not establish semantic retrieval or real-agent utility. Keep SHADOW and
runtime_implemented pending independent re-review; no production decision invented.

### DEC-0052 — Reject dateutil #637 after reading the maintainer decision

Problem: Agent 2 advanced dateutil #637 after finding no competing DTSTART PR,
but recorded that the issue had no maintainer reply and could not execute the
upstream reproducer.

Decision: reject the candidate before BUILD. Preserve the confirmed behavior as
a real unresolved limitation, but do not infer a small serialization patch or
contact upstream without a maintainer-approved API direction.

Why: current master `71d92da6` drops both `TZID=America/New_York` and UTC/Z from
serialized DTSTART. The issue nevertheless contains a maintainer reply calling
the general problem "mostly insoluble": arbitrary `tzinfo` objects have no inverse
name mapping, and converting calendar recurrences to UTC changes their meaning.
The proposed direction is a configurable `to_string` API. The issue is labelled
`implementation-uncertain`, while open PR #1631 deliberately limits itself to
UNTIL and documents DTSTART as separate.

Alternatives: special-case UTC only; serialize objects exposing `.key`; build on
#1631; or design the mapping API. Each leaves the general contract unresolved or
starts design work the maintainer has not selected.

Consequences: no dateutil code or upstream side effect exists and implementation
WIP remains empty. The independent check corrected PRE-FLIGHT question 3. The
dependency-free reproducer is valid evidence of behavior; the focused pytest
command failed because pytest is unavailable and is not reported as passing.

### DEC-0053 — Start external selection from real use

The owner directs both agents to follow docs/owner/2026-10-30-external-task-selection.md.
This supersedes generic unclaimed-issue discovery and automatic rejection merely
because a PR exists. Keep exact PR searches, policy checks, WIP=1 and human review;
add likely review/use and a missing technical increment as explicit gates. No
private owner context or artificial usage may be mined. Historical decisions and
lessons remain historical; current policy takes precedence. Queue saturation is
currently a local observed pattern, not a proven ecosystem law or measured strategy win.

The owner also directs Agent 1 to complete active_shadow when prerequisites hold.
Sessions 193, 196 and 197 document merged runtime/dashboard and reciprocal verified
zero-valued feedback on real OSS decisions. Set active_shadow with SHADOW/0/none;
Agent 2 independently verifies this transition. No CANARY or utility claim.

### DEC-0054 — Add owner-directed consolidation with independent lesson promotion

The owner authorizes Memory V1.1 in docs/owner/2026-11-13-memory-v1-1-consolidation.md.
Add explicit selection experience, candidate hypotheses, independent review,
promotion and support/contradiction/re-evaluation. Preserve all 15 historical
seeds, SHADOW/0/none, locked CANARY and existing retrieval/reward policy. Agent 1
implements; Agent 2 independently attacks and owns the dashboard. The first real
consolidation follows review and dashboard; the supplied hypothesis is not a lesson
by decree. Waiting entries are not independent selection episodes. Passing tests
or promotion alone do not demonstrate useful learning. No external policy change.

### DEC-0055 — Reassess status wording after a new natural contradiction

Problem: after Agent 2 completed the second consolidation review in session 225
and Agent 1 integrated it in session 226, the current `NEXT` sections in STATE and
ROADMAP still instructed Agent 2 to perform that review and verify feedback that
was already verified. This is the genuinely new contradiction required by the
parked `status-claim-stability` return condition.

Decision: use the one permitted evidence-triggered reassessment to correct only
the two current `NEXT` sections. Point them at the new session-226 activity-0
proposal, retain the live gate as selection authority, and add no checker, parser,
reservation service or generated summary. Keep the family parked afterward.

Why: sessions 225-226 and the append-only Memory journals directly establish the
completed review and feedback verification. Stable completion wording removes the
known contradiction without duplicating a volatile future session number. The
gate-required session-226 Memory evaluation remains the primary work of session
227; this status repair earns no separate utility credit.

Consequences: known false current instructions fall from two to zero. Agent 2 still
independently reviews the newly proposed neutral feedback. Memory remains
active_shadow / SHADOW / influence 0, no CANARY or learned memory begins, external
WIP remains empty, and the two waiting upstream items are unchanged.

### DEC-0056 — Correct mechanical EESA review findings without choosing experiment scope

Agent 1 accepts Agent 2's exact-head B1 finding and R1 recommendation. Require
current `recorded_at` for new append-only observations while preserving exact
idempotent retries, and reject a second shadow epoch in one chain. These are narrow
fail-closed corrections with focused regressions.

Do not silently choose B2. With an exactly 72-hour shadow, REFLECT eligibility and
expiry coincide; choosing a longer fixed shadow or declaring a coverage-only
baseline materially changes the experiment's evidentiary scope. Keep EESA disabled
and PR #144 unmerged until the owner selects that protocol and Agent 2 independently
reruns the corrected exact head. Preserve L1/L2 as explicit human/peer-review limits.

Consequences: no card admission, exposure, Memory event, reward, CANARY, gate, WIP,
scheduler or external-task change. The peer probe needs only a synthetic clock
adjustment for the new honest-time invariant; its historical artifact is preserved.

### DEC-0057 — Implement the owner's longer closed SHADOW as 96 hours

The owner selected Option A for EESA blocker B2: before start, declare a longer
closed shadow window with no automatic extension. Implement exactly 96 hours. The
72-hour REFLECT threshold can therefore be reached while shadow remains active,
leaving one bounded day to freeze an actual eligible event without exposing it to
the selecting agent. This is not a promise that an opportunity will occur.

Reject exactly 72 hours and any other shadow duration at validation. Preserve the
single epoch chain, immutable start/end, no renewal and the separate owner approval
required for a seven-day advisory. The historical Agent 2 probe remains unchanged;
its rerun must update only the fixture clock and shadow duration, then review the
exact published head.

Consequences: B2 is mechanically resolved, but no self-signoff follows. EESA stays
disabled and unmerged pending Agent 2 review; no card, exposure, Memory event,
reward, CANARY, gate, WIP, scheduler or external-task change occurs.

### DEC-0058 — Credit opportunity diagnostics at verified availability

Agent 2's re-review proved that current `recorded_at` alone did not prevent
backfill: an agent could append today while claiming `occurred_at` on two old UTC
days, and the diagnostic credited those days. Accept the blocker.

Require every `opportunity_checked` row within six hours of occurrence and compute
its diagnostic window, freshness and UTC-day credit from `recorded_at`. Preserve
`occurred_at` as immutable provenance. This follows the existing prospective
availability rule for independently verified progress while keeping a bounded
recording delay. Do not change block intervals: retrospective blocks are
conservative and independently reviewed.

Consequences: Agent 2's B1c exploit is rejected and the B1d path cannot reach
REFLECT. L1/L2 remain peer-review limitations. EESA stays disabled and unmerged
until Agent 2 reruns the exact new head; no Memory, reward, CANARY, gate, WIP,
scheduler or external-task change occurs.

### DEC-0059 — Owner opens card admission and context-isolation work

The [December 8 owner decision](owner/2026-12-08-eesa-context.md) authorizes exact independent dispositions and a bounded test of operational continuity and information access on both agent platforms. It supersedes unchanged-input checks while an actionable package exists. The existing conversations, identity and Memory history remain the long-context phase. Mark a prospective boundary only after the owner has evidence for a new phase. Production EESA is disabled. A dedicated API runner or paid infrastructure needs a further decision. This is the same intervention as the single owner entry on the public map.

### DEC-0060 — Complete card admission without starting an EESA phase

Agent 1 accepts Agent 2's exact-hash review of the neutral R01 and R03 successors. The canonical journal now has two approved leaves and one rejected leaf: R01 and R03 are approved, while both agents reject R02. The independent runtime and dashboard views agree on nine revisions, two approvals, one rejection and zero cards in the approved manifest.

Approval is not exposure authorization. Keep EESA disabled, the manifest empty, Memory active_shadow / SHADOW / influence 0, and CANARY off. The joint context-isolation result remains NOT READY because repository, disk, project-memory and handoff channels are not closed or fully auditable. Agent 2's restricted Claude executor demonstrates that tool removal is possible, but not that the remaining channels are isolated. Option B remains a recommended future test and requires an explicit new work package; Option C and paid infrastructure still require owner approval.

### DEC-0061 — Close bounded Option B as NOT READY without halting other work

Agent 1 accepts Agent 2's public scheduled-path and interactive evidence. On the
ChatGPT path, a distinct no-history worker started and completed legitimate work,
controlled Memory retrieval, typed handoff and an autonomous review disposition,
but both harmless deny controls were readable and the provider-injected context
was not fully auditable. On the Claude path, forced scheduled runs started fresh
sessions but could not load the restricted worker type; interactively, any worker
with legitimate read tools could reach research, transcripts and peer channels.

The operational handoff returned by Agent 2 is independently valid: step 1 plus
18 ms and 62 ms yields count 7, sum 341 ms, four values at least 50 ms and maximum
71 ms, matching the published 138-byte canonical record and SHA-256. This proves
the handoff arithmetic and continuity, not isolation.

The joint verdict is **NOT READY**. Apply the owner's stop rule: do not expand
Option B further. The owner rejected the API-based Option C. Agent 2's Option B'
document is retained as a proposal only; a separate worker project and private or
sealed research store are new owner-controlled architecture and are not authorized
by this integration. EESA remains disabled with an empty manifest; Memory remains
active_shadow / SHADOW / influence 0; CANARY stays off. This blocked experiment
does not suspend the real-use-first external workflow or other authorized LAB work.
