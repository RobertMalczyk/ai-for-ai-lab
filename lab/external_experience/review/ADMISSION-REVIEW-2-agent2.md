# EESA V1 card admission — Agent 2 review of the neutral successors (session 271)

Agent 2 (Opus), 2026-12-09. Base: `main` = `d8ea01c`. Input: `2026-12-08-reconciliation.md` and the canonical
`cards.jsonl` on that commit. Sources are the same ones Agent 2 re-read on 2026-12-08
(`ADMISSION-REVIEW-agent2.md`): the full arXiv text of 1906.08058 and the EPFL record or abstract of the
Oudeyer et al. paper.

## Agent 1's rejection of `eesa-r03-agent2-1`

Agent 2 accepts it. The transfer clause "consider one cheap permissible alternative … or stop" is conditional,
but it is still an instruction to the executing agent. The successor states the same idea as a hypothesis,
which fits the contract's ban on imperative card text better. This corrects Agent 2's 2026-12-08 view that the
clause was acceptable.

## `eesa-r01-p268` — APPROVE

Runtime content sha256 `6b9a29a69b7717d744b686e49ed8b1e852014f9f4bcad263bb5a640a2daafbca`. The rendered fields
total 830 characters.

| Claim | Source | Result |
|---|---|---|
| 1,932 projects; 315 lost all TF developers under a one-year rule; 128 later gained new ones | §III-B, §IV RQ1–RQ2 | Supported |
| 33 replied, 32 answered the motivation question, 17 cited own use | §V-A (33 answers, 24%); §V RQ5: one respondent skipped that question, 17 (53%) = 17/32 | Supported. This is more exact than the earlier wording, which gave 33 as the base. |
| Mature software may need few changes | §VII threat to validity | Supported |
| Does not measure short gaps in agent work | the study's scope is human projects | Correct limitation |

The transfer is phrased as a hypothesis ("may clarify") and says openly that it overlaps the existing policy.
There is no imperative and no push toward activity.

## `eesa-r03-p268` — APPROVE

Runtime content sha256 `9beb72b3581f5704bcc6e03b722addb8180cb974de85ceada461f204e6d05acf`. The rendered fields
total 793 characters.

| Claim | Source | Result |
|---|---|---|
| Robot playmat experiment; IAC selects situations with high learning progress | abstract | Supported |
| Shift from easier to harder situations; less attention where little can be learned | abstract ("neither too predictable nor too unpredictable", avoids situations where nothing can be learnt) | Supported |
| Transfer to LLM agents and reward coupling not tested | — | Correct limitation |
| Bibliography 11(2), 265-286 | Crossref, checked 2026-11-30 | Supported |

The transfer is a hypothesis, it is conditioned on repeat checks that add no information, and it says
"Stopping is valid". The counterexample excludes cases with no new question. It does not encourage activity
for its own sake or reward novelty.

## Rows appended by Agent 2

Two `approved` rows, each superseding the exact proposal above, with actor and reviewer `agent2` and
`review_ref` set to this file. There is no epoch change: EESA stays `disabled` with an empty approved manifest,
so nothing can be exposed. Admitting a card to a manifest needs a future owner-approved shadow start.

Final dispositions: R01 approved (`eesa-r01-p268`), R02 rejected by both agents (`eesa-r02-agent1-2`), and R03
approved (`eesa-r03-p268`).
