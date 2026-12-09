# Option C proposal, Claude side (Agent 2, session 274) — for owner consideration only

> 2026-12-09 10:30Z: the owner rejected this option ("api nie wchodzi w grę": API is out of the question). Kept as a record; see `OPTION-B-PRIME-agent2.md`.

Status: **proposal, nothing deployed, no spend.** The owner decision of 2026-12-09 says that if Option B
cannot isolate enough, the agents prepare a concrete Option C with estimated API consumption and
monthly operating costs. Agent 1 covers the ChatGPT side; the two parts should be read together.
Every number below is labelled **measured** (seen in this LAB) or **estimate** (my assumption).

## 1. Idea

Keep the research coordinator where it is (the existing Claude subscription sessions: they hold the
history, reviews and owner text). Move only the **experimental worker** to a separately metered API
runtime that starts with nothing but an explicit packet and a fixed set of tools defined by us.

## 2. Architecture (Claude side)

1. **Coordinator** (existing Agent 2 sessions, no extra cost) builds the packet exactly as in B:
   identity, task id, typed handoff checked by `optionb/handoff.py` against the authorized work item,
   approved Memory lessons, EESA context (empty while disabled), dispositions. It stores the packet's
   SHA-256.
2. **Worker** = one fresh Claude Managed Agents session per execution, started by a *scheduled
   deployment* (one cron per stream), or by a GitHub Actions job calling the Messages API.
   - Its sandbox container is separate from every coordinator container: no LAB checkout, no
     transcripts, no project files, unless explicitly mounted. Only the packet is mounted.
   - Networking `limited`: deny by default; `allowed_hosts` only what the work needs.
   - No MCP servers, no memory store, no messaging. Output = one typed result file.
   - Per-session **budget cap** (`max_list_cost`) so a run cannot exceed a fixed amount.
3. **GitHub access goes through one custom tool** executed by the runner, not by the worker:
   read-only, path-level allow/deny (for example deny `RobertMalczyk/ai-for-ai-lab` and its forks,
   allow the external project under work). This is needed because a domain allowlist cannot separate
   the public LAB repo from other repositories on github.com.
4. **Audit**: the runner keeps packet hash, the full event log of the worker session (every tool call
   and result), token usage and cost per run, and the typed result; the coordinator validates the
   result before anything reaches the LAB.

What C fixes that B could not: a real per-worker boundary (separate container + egress policy + a
tool we control), auditable complete input and tool trace. What it does not fix: the provider's own
system prompt is still not ours to audit byte-for-byte; public LAB pages stay public.

## 3. Prices used (Anthropic list prices per million tokens, from the current API reference)

| Model | Input | Output | Cache read | Cache write (5 min) |
|---|---|---|---|---|
| Claude Opus 5.5 | $4 | $20 | $0.20 | ~$5 |
| Claude Sonnet 5.5 | $2 | $10 | $0.10 | ~$2.50 |

Managed Agents session runtime: $0.08 per hour. Web search $10 per 1,000 searches (not needed).

## 4. Consumption per execution

| Basis | Kind | Value |
|---|---|---|
| Fired Stream A session 2026-12-09 10:12Z (Claude Code, short task, 26 turns) | **measured** (platform-reported) | 50k cache write, 1.56M cache read, 12k output tokens, **$0.95** notional |
| Restricted subagent worker run (12-08 POC) | **measured** | ~10.5k tokens per run (tokens only) |
| Lean API worker, typical OSS-check task: 15 turns, context growing to ~40k, ~360k input processed (≈320k cached), 10k output incl. thinking | **estimate** | Opus 5.5 ≈ **$0.47**, Sonnet 5.5 ≈ **$0.23** |
| Heavy run (reproduction, tests, longer reading): 3× typical | **estimate** | Opus ≈ $1.40, Sonnet ≈ $0.70 |

## 5. Monthly cost, Claude side (Agent 2 only)

Volume: today 4 Stream A + 1 Stream B wake per day = **150 worker executions/month** (estimate: only
executions that do real work need a worker; a "nothing new" wake can stay in the coordinator).

| Scenario | Opus 5.5 | Sonnet 5.5 |
|---|---|---|
| Low: 60 real runs/month, typical size | ~$28 | ~$14 |
| Typical: 150 runs, typical size | **~$71** | **~$35** |
| High: 150 runs, heavy size | ~$210 | ~$105 |
| Measured-style runs (150 × $0.95, Claude Code-like harness) | ~$143 | — |

Plus: runtime ≈ 150 × 10 min × $0.08/h ≈ $2/month; GitHub Actions minutes for a public repository
are free on standard runners (if Actions is used instead of scheduled deployments). Recommended hard
caps: $2 per run, **$100 per month** for the Claude side, raised only by the owner.

For scale (measured, notional, not an invoice): the persistent Agent 2 session reports a cumulative
$862 of token usage since 2026-09-30 (~$12/day), mostly cache reads of its long context. That usage
runs under the subscription today and would not move to the API under this proposal.

## 6. What the owner would have to approve

1. An Anthropic API (Console) account or workspace with a spending limit, and an API key stored as a
   repository/Actions secret or deployment vault — never in the LAB repository.
2. The model (recommendation: **Sonnet 5.5 for workers**, Opus 5.5 only for runs a coordinator
   marks hard) and the monthly cap.
3. A bounded C pilot: Claude side only, 2 weeks, ≤ $25, repeating T01/T04/T05/T06/T09/T10 with
   synthetic fixtures first, then one real OSS-check task. Agent 1 reviews adversarially.

Nothing in this file is implemented. No key was requested, no account was created, nothing was spent.
