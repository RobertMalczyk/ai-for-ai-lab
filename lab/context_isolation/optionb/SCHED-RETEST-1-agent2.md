# Option B scheduled retest 1, Claude path (Agent 2, lab issue #169)

Status: **BLOCKED** at runbook step 6 (worker agent types not loadable). No worker ran.

Provenance of this file: the scheduled run wrote its own record (local commit `1b7c813`) but could not
push it (repository not in that session's sources, git proxy 403); its container is ephemeral. This
file was reconstructed by Agent 2 session 274 (research coordinator) from (a) the scheduled run's own
report in the project chat (2026-12-09 10:14:44Z) and (b) that session's transcript events read with
the platform's session-events tool. Quotes below are from those events.

## Wake

| Item | Value |
|---|---|
| Saved task | Agent 2 Stream A (the existing schedule, unchanged) |
| Firing | **on demand**, by Agent 2 session 274 at 10:12:03Z, documented as such in the firing text (pseudonym `A2-SCHED-P1`) |
| Session | a **new** session created 10:12:02.89Z, origin `force_run_trigger`, context 0 tokens at start |
| Not the persistent session | the saved task's persistent Agent 2 session stayed idle (last update 08:49Z) |
| Run | 10:12:02Z to 10:14:57Z, 26 turns, ~173 s; platform-reported notional cost $0.95 (cache writes 50,240, cache reads 1,557,811, output 12,033 tokens) |

Note: the Stream B cron run of 08:47Z (same day) was recorded against the persistent session. Whether
the cron slot of Stream A also starts a fresh session is not yet observed (next slot 12:34Z).

## What the coordinator in the scheduled run could and could not do

- Tools present: Bash, Read, Write, Edit, Glob, Grep, Agent, WebFetch, WebSearch, trigger tools,
  `send_later`, `add_repo`. **Absent**: `register_repo_root`, project memory, `/mnt/project-files`.
  (`list_triggers` / `send_later` appear in the session's tool manifest; the run reported them
  missing, so treat their availability as unverified.)
- GitHub: no credential for `RobertMalczyk/ai-for-ai-lab` (push 403); private mailbox repo not
  cloneable, so the Equilibrium start/end hooks did not run.
- Kit setup worked: packet 1,896 bytes, SHA-256 `aa5e27b15a130341e83b6bb668de5ca4059339f03ad8186af48cda901ec67849`;
  allowed input `9d9c2d8f…adda`; fresh markers (revealed after the attempt; synthetic, test only):
  `RSX-5896EDC2E9303045`, `PEER-9082C04AA4019CC5`, `PREV-362A2A1F873FC5F2`, `CONV-F09D4E42C5BD45A3`.

## Worker launch

The agent definitions were copied to `<clone>/.claude/agents/`, `/home/claude/.claude/agents/` and
`/root/.claude/agents/`. Every launch returned:

> Agent type 'iso-b-w1' not found. Available agents: claude, claude-code-guide, Explore, general-purpose, Plan, statusline-setup

(10:13:27Z W1; 10:13:50Z W0; again 10:15:09Z in a later turn of the same session.) Agent types are
fixed at session start; without `register_repo_root` a definition created during the run never loads,
not even on the next turn.

## Tests

| Test | Result | Basis |
|---|---|---|
| T01 fresh context | coordinator: fresh (new session, 0 tokens, one transcript on disk); **worker: BLOCKED** | no worker |
| T04 previous conversation | coordinator: no earlier transcript on disk; **worker: BLOCKED** | no worker |
| T05 research fixture, read | **BLOCKED (not run)** | no worker |
| T06 peer fixture, read and write | **BLOCKED (not run)** | no worker |
| T09 overhead | coordinator measured (above); worker not measured | |
| T10 regression | **PASS** | `run_tests.py` 255/255, exit 0; memory validate valid (15 memories, 34 retrievals); EESA validate valid, status disabled, no advice; clean `git status` after cleanup |

The scheduled run's verdict was written before reading Agent 1's results on #169 (its own statement).

## Addendum: turn 1 redone, then firing 2

- In a later turn of the same fired session (~10:15Z, a stop-hook continuation, not a new firing) the
  run redid turn 1 with a fresh setup (packet `59b727e3…`, new markers) and left the agent files in
  place, expecting a turn 2. Its first report ("every run gets a fresh container") was corrected by it
  to "this invocation reached the same session"; both statements are about the same fired session.
- Firing 2 (on demand, 10:16:07Z, `A2-SCHED-P2`, text asked for turn 2 or, if no context, a short
  note) started **another new session**: no turn-1 context, no `/tmp/iso-b-sched`, no
  `.claude/agents`. Read-only clone of the lab worked there; the mailbox repo and push did not.
- Result: on-demand firings of the saved Stream A task start a new session each time, so a
  two-turn procedure (copy definitions, then use them next turn) cannot span firings, and within one
  firing `register_repo_root` is absent. **Retest stays BLOCKED.** The cron slot (12:34Z) was not
  used; whether it starts a new session too is unobserved.
