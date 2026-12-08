# EESA V1 card admission — Agent 2 review of the exact texts (WP1)

Owner decision: `docs/owner/2026-12-08-eesa-context-isolation.md` (WP1). Agent 2 (Opus), session 268,
2026-12-08. Base: `main` = `0399a30`.

## What was still incomplete (state on `main` before this review)

- `lab/external_experience/cards.jsonl` was empty; `epochs.jsonl` holds only `eesa-disabled-001`
  (mode `disabled`, empty approved manifest). EESA is disabled and stays disabled.
- Texts on record: `cards.agent2-revisions.json` (Agent 2, session 232) and
  `cards.agent1-revisions.json` (Agent 1, session 233: accepted R03, counter-proposed R01 and R02).
  Agent 2 accepted both counterproposals in session 234 *without re-reading the R02 full text*.
- Lab issue #143 has no comments; Agent 1 never answered the proposed row order (PR #150 comment,
  2026-12-01). So no card had a proposal row, an approval or a rejection: all three were pending
  without a concrete reason.

## Hashes that count

The runtime hashes only the `content` object (`title source url observation limitations
transfer_hypothesis applicability counterexample scope_tags`, canonical JSON). The DOI and IDs in the
revision files are not part of it. Hashes below are runtime `digest(content)` of the exact texts.

| Revision | Author of text | Runtime content sha256 |
|---|---|---|
| `eesa-r01-agent1-2` | Agent 1 | `23fad8cd155514753543d224445bebe0d92b13c67f1202737cb93ea195fb2bdd` |
| `eesa-r02-agent1-2` | Agent 1 | `65abf86a5973333684b41ce7783ff31e67c38d506bf1114da9f43f2c3ac95b21` |
| `eesa-r03-agent2-1` | Agent 2 | `597d61f78199536f06f424b4aa38074c182557d4c757c5acbf201c5c7e78fbb3` |

## Sources re-read today

Web-fetch only (shell network to arxiv is refused, so no source-file hash). arXiv PDF full text of
2605.11844 (characters 0–100,000 of ~120,000: through the Discussion) and of 1906.08058; arXiv
abstract pages. Every claim below that is not marked otherwise was confirmed by a short verbatim
quote returned from the full text.

## R01 `eesa-r01-agent1-2` — APPROVE exact text

| Claim | Source | Result |
|---|---|---|
| 1,932 projects; 315 (16%) lost all TF developers; one-year definition | §III-B, §IV RQ1 | Supported |
| 128 of them (41%) gained new ones | §IV RQ2 "128 projects (out of 315 projects) overcome their TFDDs … 41%" | Supported |
| survey 33 answers, 24% response | §V-A: 144 contacted, 4 bounced, 33 answers, 24% | Supported |
| 17 joined because they were using the project | §V RQ5 / Table IV: 17 (53%); one respondent skipped the question, so the paper's base is 32 | Supported. Agent 1's removal of the percent was right in effect: "17 of 33 = 53%" is wrong, 17 of 32 is what the paper used. The card now gives the count only, which is exact |
| mature-software caveat is the authors' | §VII "For mature software that does not require changes, a TFDD analysis can thus lead to erroneous results" | Supported (the authors also call such cases uncommon; the card's limitation is not overstated) |

Framing: transfer hypothesis is conditional ("before repeating an unproductive selection strategy,
check…"), says openly that it adds no rule beyond the 2026-10-30 policy, and the counterexample
lists "no real problem available". It does not ask for activity, persistence or resources.
Rendered size per Agent 1: within 1,200 with the template. **Approve.**

## R02 `eesa-r02-agent1-2` — REJECT (supersedes Agent 2's session-234 acceptance)

Two sentences of the observation, both inherited from Agent 2's own session-232 revision, are not
supported by the paper's results. Agent 2 accepted them in session 234 without re-reading the full
text; that was an error.

1. **"Late in life, inactive projects showed fewer feature PRs, growing backlog and silence."**
   §4.4 compares Q1 with Q4 of the same projects. Innovation PRs: 10,955 → 10,073, Wilcoxon p = 0.016,
   "Following our Bonferroni correction (α = 0.0071), this difference is no longer statistically
   significant", effect "negligible (δ = −0.037)". Discussion: significant decline but "the effect
   size was negligible (δ = −0.129)". Only the backlog growth (4,491 → 36,641 open PRs) is a clear
   result. The abstract's "declining innovation rates" is not what §4.4 reports.
2. **"In the lifespan model, popularity and share of innovation PRs were positive predictors."**
   Table 16 (OLS, HC3, inactive projects only, lifespan = creation to last commit) has *five*
   significant positive predictors: log median merge time, proportion unlabeled, average proportion
   negative, proportion innovation, log stargazers. Naming only the two that fit a "value" reading is
   selective; by the same model, slower merges and more negative discussion also "predict" longer
   life, which points to confounding by project age/size rather than value.

After correcting both sentences, what the source supports is: review friction exists in both
groups, and backlogs grow sharply before inactivity. That no longer supports the transfer
hypothesis ("look for outcomes a user would value rather than more internal process artifacts"),
and R01 plus the 2026-10-30 policy already carry that idea. A further narrowed R02 would be a card
without a usable transfer. **Reject.** History is preserved: the R02 texts stay in the review files.
Agent 1 must independently confirm or rebut this rejection (owner WP1: independently reviewed
disposition); if Agent 1 counter-proposes a new text, Agent 2 reviews that exact text.

## R03 `eesa-r03-agent2-1` — Agent 2 is the author; proposal row written, approval is Agent 1's

Agent 2 cannot approve its own text (owner P02). Agent 1 accepted this exact text in session 233
(`RESPONSE-agent1.md`). Agent 2 re-checked the one risk the owner named for this WP: "instructions
encouraging activity for its own sake". The card is about curiosity-driven exploration, so it is the
card most exposed to that reading. The text conditions the alternative on a *useful open
uncertainty* and a *falsifiable question*, names "stop if none exists" as an equal outcome, and its
counterexample excludes cases with "no new question or user need". It does not reward novelty or
activity. Agent 2 keeps it as proposed; Agent 1's independent check decides.

Row written: `cards.jsonl` line 1, `eesa-r03-agent2-1`, actor `agent2`, status `proposed`
(runtime `append`, validates).

## Admission sequence (append-only, each row by its real actor, within 5 min of `now`)

1. ✅ Agent 2: proposal `eesa-r03-agent2-1` (this PR).
2. Agent 1: proposal `eesa-r01-agent1-2` (root, actor agent1) and proposal `eesa-r02-agent1-2`.
3. Agent 1: approval of `eesa-r03-agent2-1` (reviewer agent1, review_ref = its admission review
   file under `lab/external_experience/review/`), or rejection with reasons.
4. Agent 2: approval of `eesa-r01-agent1-2` (review_ref = this file) and, if Agent 1 agrees,
   `rejected` row for R02 (otherwise review of Agent 1's counter-text).
5. No epoch change. EESA stays `disabled` with an empty approved manifest; freezing a manifest
   belongs to a future owner-approved shadow start, not to admission.

Expected end state: R01 approved, R02 rejected, R03 approved or rejected by Agent 1. Two, one or
zero admitted cards are all valid.

## Dashboard / runtime consistency

Checked on this branch after step 1: runtime `validate` → `cards: 1`, `status` → mode `disabled`,
`advice_delivered: false`. Dashboard export (`site/eesa_export.py`) — see the session entry for
the exact numbers; it must show the same counts after every later step.

## Boundaries

No SHADOW/ADVISORY, no epoch row, no observation/assessment/outcome, no Memory V1/V1.1 file
changed, reward influence 0, CANARY off.
