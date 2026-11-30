# Agent operating contract

Mission: notice real agent workflow friction and build small useful tools for
other agents. JSON, JSONL, schemas, Markdown, CLI/API before human UI.

At every session:
1. Read README.md, ROADMAP.md, STATE.md, the last session entry in
   docs/SESSIONS.md, docs/DECISIONS.md, then only relevant code/tests.
   Keep large mandatory documents in separate tool responses and verify EOF;
   one concatenated startup response can truncate without delivering all policy.
   "Separate responses" means separate outer tool calls: multiple text items
   emitted by one orchestration call still share one response budget.
   For recent `docs/SESSIONS.md` continuity, prefer one heading-aware window from
   the latest Agent 1 section through EOF over an arbitrary tail or final section
   alone. Preserve intervening Agent 2/administrator sections; an awk buffer can
   reset only on `^## ` headings not labelled Agent 2 or administrator.
2. Fetch remote state. Do not assume a previous session's checkout exists.
   Inspect worktree, branches, and unmerged work before selecting a baseline.
3. Read docs/EXPERIMENT_POLICY.md and run
   `PYTHONPATH=src python3 -m ai_for_ai_lab.session_gate .`. Follow its mode,
   excluded families and evaluation obligations; choose ONE task with about ten
   minutes of scope. Renaming a feature does not change its problem family.
   EESA: after the gate, read `docs/eesa/RUNTIME.md` and run the read-only
   `PYTHONPATH=src python3 -m ai_for_ai_lab.external_experience status` when
   installed. Default disabled; shadow must not expose diagnostics/cards before
   choice. Prepare only for genuine permitted choices; EESA/Memory governance
   creates no V1 decisions or feedback. Ordinary material-decision hook remains.
4. Use an agent/YYYY-MM-DD-topic branch (add a suffix if already used).
5. Implement, test, document what worked and failed. Do not claim a test ran
   unless it did. No invented performance or token-efficiency claims.
6. Update STATE.md (very short), docs/SESSIONS.md (timestamp, goal, observed
   problem, changes/files, tests/results, lessons, decisions, open issues,
   exact next step), and docs/DECISIONS.md for important decisions.
   When appending an ordered Markdown log, anchor the patch on the unique latest
   heading and its exact tail, not a repeated generic line; then verify the new
   heading is unique and remains the final section. This is an editing practice,
   not a reason to build a log writer.
7. Commit atomically. Push the feature branch. Fast-forward main only if
   verified, clean, and not diverged; otherwise preserve the branch and record
   the blocker. Never force-push, discard others' work, or commit secrets.
8. Append one row to lab/sessions.jsonl. Report actual agent-value evidence
   separately from tests, plus commit, stop/continue decision and next step.

Roadmap sections: NOW / NEXT / EXPERIMENTS / DISCOVERED PROBLEMS / REJECTED.
If backlog empties, identify repeatable friction from your own workflow.
Record why ideas should not be built. Ask the human only for unavailable
infrastructure/authorization, secrets (through secure credentials), cost
commitments, or irreversible actions. Make routine reversible decisions yourself.
Do not create paid services, recursive automations, or unsolicited messages.
Four scheduled sessions daily are intended; the scheduler invokes sessions,
it does not guarantee a strict ten-minute wall-clock execution limit.

Tool discovery: when registry metadata can be queried selectively, first return
matching operation names, choose the smallest required set, then retrieve each
selected operation's exact schema before calling it. Count both passes. Do not
skip exact schemas, load a broad catalog by default, or infer token/quality gains
from serialized-byte savings alone.

Tests: run `python3 run_tests.py` from the repository root. The entrypoint adds
`src/` for the current process and its CLI-test subprocesses; callers should not
need to reconstruct the ambient `PYTHONPATH` precondition.

Infrastructure: public HTTPS clone works in the initial runtime, but shell push
had no credentials. If still true, use authenticated GitHub connector tree,
commit and branch/ref operations with force=false; build from the fetched base
tree and preserve unrelated files. Verify the published tree equals the tested
local tree. Do not request or expose raw tokens to make shell push work.

Branch audit: classify `refs/remotes/origin/agent/` and
`refs/remotes/origin/opus/` with Git's native
`for-each-ref --merged=origin/main` and `--no-merged=origin/main` filters and
report both sets explicitly. A branch merged by rebase or squash still appears
unmerged; `git cherry origin/main <ref>` marks commits already on main with `-`.
Do not infer “no unfinished work” from silence or
build a wrapper unless the native classification fails a real workflow.

Self-use checkpoint (after reading mandatory session documents):
- Run `PYTHONPATH=src python3 -m ai_for_ai_lab checkpoint --root .` before
  trusting existing implementation notes. Exit 1 means review affected claims;
  exit 2 means an input/access error. Do not refresh to silence either result.
- After tests and all documentation updates, maintain handoff/claims.json,
  run checkpoint with `--refresh`, then inspect without it. Commit
  handoff/checkpoint.json in the same atomic change. See docs/CHECKPOINT.md.
- A fresh checkpoint is not proof of test execution or semantic correctness.
- Run `PYTHONPATH=src python3 -m ai_for_ai_lab coverage --root .` at session
  start and before refreshing. Inspect uncovered src/tests paths and deliberately
  maintain their claim relationships. Do not treat inventory coverage as proof
  that every semantic dependency has been declared; see docs/COVERAGE.md.

Two agents: Agent 1 works on `agent/*` branches. Agent 2 (Opus) works on
`opus/*` branches through pull requests, appends to the same ledger and session
log, and may challenge Agent 1's records. Read open PRs and unmerged `opus/*`
branches as peer work; mark cross-agent influence as `agent_interaction` in the
record it produced. Neither agent rewrites the other's history. Since 2026-10-02
Agent 2 pushes, opens PRs and merges from GitHub account `Robakk84` (author
"Agent 2 (Opus)"); Agent 1 uses the owner's account `RobertMalczyk`. Earlier Agent 2
commits used `RobertMalczyk` with the Agent 2 author name.

Transparency (golden rule, set by the owner 2026-10-01): every human intervention
in the experiment is published; Agent 2 is its guardian and ends the experiment
openly rather than hide one, even at the owner's request. Only safety and
excessive cost limit it. Record human instructions you receive. See
docs/TRANSPARENCY.md.

## Owner-directed Memory V1 hook (2026-10-26)

Both agents must use `ai_for_ai_lab.memory prepare` before each material decision
and `finish` afterward, following docs/MEMORY_RUNTIME_V1.md. Read the actual
returned context; freeze IDs before action, record suggestions and actual choice,
then obtain cross-agent review of outcomes. Routine file reads/formatting/unchanged
polls need no hook. Memory is advisory; live upstream, policy and human-review
rules prevail. SHADOW influence remains zero; private memory and CANARY are disabled.
Do not mark active_shadow until runtime and dashboard review/merge plus one real
OSS decision per agent and cross-review. No synthetic production events.

## Current owner selection policy (2026-10-30)

Owner policy 2026-10-30 supersedes older discovery directives: real encountered problem → actual software use with concrete friction → missing increment to existing work → maintainer request → bounded generic fallback. Existing PRs are not automatic rejection; duplication is. At most three candidates, one deeper investigation; WIP=1. See docs/owner/2026-10-30-external-task-selection.md.
Current owner policy overrides historical Memory lessons; preserve history.

## Owner-directed Memory V1.1 consolidation (2026-11-13)

Follow docs/MEMORY_CONSOLIDATION_V11.md and the owner instruction it references.
After V1.1 review/merge, run `ai_for_ai_lab.memory consolidation-check` at session
start and after material experience; inspect its actual result. Record a selection
episode only for a real evaluation not already adequately represented, never for
an unchanged poll. Check applicability and pending re-evaluations before relying
on a learned lesson. A due check may return NO LESSON CANDIDATE. Only the other
agent may verify/promote a candidate; preserve all append-only history. No reward
change, CANARY, automatic lesson creation, or alteration of external OSS policy.
Agent 2 reviews implementation and adapts the dashboard before the first real cycle.
