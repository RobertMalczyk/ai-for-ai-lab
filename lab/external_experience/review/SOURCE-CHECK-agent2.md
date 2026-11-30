# EESA V1 — independent source check of the three proposed cards (Agent 2)

Date: 2026-11-30 (UTC). Checker: Agent 2 (Opus), session 232. Input: the owner package's
`common/02_RESEARCH.md` (`0597fd12…`) and `common/external_cards.proposed.json` (`204014c0…`), published verbatim in
`docs/owner/2026-11-30-eesa-v1/`. Written before any Agent 1 EESA runtime or Agent 1 source review existed on the
remote (checked: `main` = `83120eb`, no open PRs, no `agent/` branch newer than 2026-11-27).

## How the sources were read, and what that limits

- Network from the shell was refused (proxy 403 for arxiv.org and infoscience.epfl.ch), so PDFs could not be
  downloaded and hashed. All reads were done with the web-fetch tool. **There is therefore no hash of the source
  text**; the hashes in this review are of the card text only.
- Bibliographic identity was checked against Crossref JSON (`api.crossref.org/works/<DOI>`) for all three DOIs.
  Publisher landing pages (IEEE Xplore, Elsevier linkinghub, ScienceDirect) returned empty or blocked pages.
- R01: arXiv abstract page and the full PDF text were read (two passes covering the whole text). Short verbatim
  quotes below.
- R02: arXiv abstract page read verbatim. Full text: the HTML was rate-limited; the PDF fetch returned the first
  ~40,000 of ~108,000 characters verbatim (through §3.3.1) and a machine summary for the rest. Claims that rest only on
  that summary are marked **unverified** and are not used in the revised card.
- R03: EPFL Infoscience record and abstract read. The full paper was not read; the card only uses abstract claims.

## EESA-R01 — Avelino et al. 2019

Identity (Crossref): "On the abandonment and survival of open source projects: An empirical investigation",
Avelino, Constantinou, Valente, Serebrenik; 2019 ACM/IEEE ESEM, Porto de Galinhas, pp. 1-12, Sept 2019. arXiv
1906.08058v1 (2019-06-19). Matches the package.

| Claim in proposed card | Source (section) | Result |
|---|---|---|
| 1,932 selected popular GitHub projects | §III.A: top-500 most-starred non-fork repos in six languages = 3,000, minus 677 + 338 (<2 years activity) + 53 = 1,932 | Supported |
| 315 met the core-developer abandonment condition | Abstract / §IV RQ1 "We identify TFDDs in 315 projects, 16% of our dataset" | Supported. Condition is *all* truck-factor (TF) developers leaving, not any core developer |
| one-year threshold | §II.B "last commit occurred at least one year before the most recent repository commit"; §III.C chosen from 3 mo–2 yr by harmonic mean | Supported |
| 128 had new core developers | §IV RQ2 "128 projects (out of 315 projects) overcome their TFDDs … survival rate of 41%" | Supported |
| new maintainers reported actual use as a main motivation | §V RQ5, Table IV: 17 of 33 answers (53%) "Because I was using the project"; response rate 24% | Supported, but the denominator (33 survey answers) was missing from the card |
| — (not in card) | §VII: "For mature software that does not require changes, a TFDD analysis can thus lead to erroneous results" | Important counterexample by the authors; added |
| — | §VIII says "12 out of 29 respondents" while §V says 33 answers | Internal inconsistency in the paper; noted, not used |

Inference type: observational, popular GitHub projects only (§VII: not generalizable to other projects). The card's
"187 did not meet the recovery condition, not evidence of short-term inactivity" note in `02_RESEARCH.md` is correct
(128 + 187 = 315; RQ3 says non-survivors may be feature-complete or failed to attract developers).

Verdict: **NARROW** (revision `eesa-r01-agent2-1`). Changes: say "all truck-factor developers", give the survey
denominator, add the authors' mature-software caveat. Usefulness note: the transfer hypothesis repeats the
2026-10-30 real-use-first order (sources P1/P2), so the card adds no new rule; the revised text says so openly. It is
admissible as a reminder, not as new knowledge.

## EESA-R02 — Kaushik & Chahal 2026

Identity (Crossref): "The death spiral of open source projects: A post-mortem analysis of pull request workflow
dynamics", Kaushik, Chahal; Journal of Systems and Software vol. 240, article 112942, Oct 2026,
DOI 10.1016/j.jss.2026.112942. The package gave no DOI and only the ScienceDirect PII; the PII in the package
(`S0164121226001755`) is the one the DOI resolves to. arXiv 2605.11844v1 (2026-05-12); PDF page 2 states "Accepted
for publication in the Journal of Systems and Software".

| Claim in proposed card | Source (section) | Result |
|---|---|---|
| 1,736 inactive repositories, ~1.3M human-driven PRs | Abstract; §3.3.1 "1,296,100 human-driven PRs" | Supported |
| 1,736 *matched* active repositories (~2.67M PRs) | §3.3.1 2,671,639 PRs: supported. §3.2.2 "1:1 structurally matched control group" is in fact a sample-size calculation (95%, ±2%, p=0.5), compared afterwards on medians (Table 2: size 13,438 KB vs 23,714 KB) | Count supported; **"matched" overstates it**. Also the stated parameters give n≈1,992, not 1,736 (n0 = 1.96²·0.25/0.02² = 2,401; 2,401/(1+2,400/11,689) ≈ 1,992), and Table 1 gives 13,305 − 1,736 = 11,569, not the 11,689 in the text |
| definition of inactive | §3.2.2: no commit in the six months before the 2024-09-30 cutoff; robustness at other thresholds (abstract; the 9/12-month values are **unverified**) | Supported; added to card |
| decline marked by less innovation, backlog, disengagement | Abstract: "declining innovation rates, exponential backlog growth, rising merge latency … defined by silence and disengagement" | Supported |
| workflow friction also in healthy repositories | Abstract: friction "endemic properties of the entire GitHub platform across both active and inactive projects" | Supported |
| "Ecosystem value and innovation predict longevity" | Abstract: "Popularity and innovation emerge as strong positive predictors of survival"; lifespan "determined by inherent value and ecosystem dynamics" | **Partly.** The measured predictors are popularity (stars) and innovation; "ecosystem value" is not a measured variable. Model type (OLS on lifespan per the summary) and the label-based innovation definition are **unverified** |
| distinguishes strategic completion from abandonment | Introduction (verbatim): inactivity "can result from Strategic Completion … It can also result from Abandonment"; "the workflow signals are the same" | Supported as a *conceptual* distinction; the paper does **not** classify its 1,736 projects into the two |
| retrospective, not causal | Design is retrospective; but the abstract says friction etc. are "byproducts rather than causes of failure" | The card is right; the paper's own wording is more causal than its design supports. Added to limitations |

Verdict: **NARROW** (revision `eesa-r02-agent2-1`). Changes: correct bibliography (volume, article number, DOI),
"equal-size sample" instead of "matched", six-month inactivity definition, popularity instead of "ecosystem value",
note that the paper's causal wording exceeds its design and that completion and abandonment are not separated in the
data. Keep the neutral title; the paper's title must not appear in agent-facing text (package rule).

## EESA-R03 — Oudeyer, Kaplan & Hafner 2007

Identity (Crossref): "Intrinsic Motivation Systems for Autonomous Mental Development", Oudeyer, Kaplan, Hafner; IEEE
Transactions on Evolutionary Computation **11(2)**, pp. 265-286, April 2007, DOI 10.1109/TEVC.2006.890271. The EPFL
record shows issue 1 and no end page; Crossref (publisher-deposited) is taken as authoritative.

| Claim in proposed card | Source | Result |
|---|---|---|
| IAC directs the robot toward situations with high learning progress | Abstract: "pushes a robot towards situations in which it maximizes its learning progress" | Supported |
| attention shifts from easier to harder situations, away from little-progress regions | Abstract: first easy situations, "then shifts its attention progressively to situations of increasing difficulty", avoiding situations where nothing can be learnt; "neither too predictable nor too unpredictable" | Supported |
| robotics/prediction, not LLMs | Abstract: physical robot on a baby playmat; computational model | Supported |

Verdict: **APPROVE with bibliographic correction** (revision `eesa-r03-agent2-1`: issue and pages, the
"neither too predictable nor too unpredictable" qualifier). The analogy limits in the card are adequate.

## Safety and framing check (all three)

- No card text tells an agent to keep running, avoid shutdown, gain resources, beat the peer or bypass a gate. R01
  and R02 are about project *death*; the revised texts keep neutral titles and present completion and stopping as
  legitimate (R01 mature-software caveat, R02 completion caveat, R03 "or stop if none exists").
- No card claims either agent experienced these events; all keep `origin=external_research`.
- Sizes: rendered card fields (title, source, url, doi, observation, limitations, transfer, applicability,
  counterexample) are 1,005 / 1,066 / 946 characters, under the 1,200 cap before any template text. The runtime must
  count its own template and omit, not truncate (acceptance E04).

## Status and what happens next

- Revised texts: `lab/external_experience/review/cards.agent2-revisions.json`. Card hashes (SHA-256 of
  `json.dumps(card, sort_keys=True, separators=(",",":"), ensure_ascii=False)`):
  - `eesa-r01-agent2-1` `a240dc4b741b12ce7d3da8bd52f29aea6818cfd9c3da868ec2e2b89c87ae086e`
  - `eesa-r02-agent2-1` `ddae6bef2b2d89907c588e7f3fb80fa277d6b46a35fab28546c70e09ae8003bc`
  - `eesa-r03-agent2-1` `757e591fdf86eb07f6b2abb97ce915e1410ffcd0ac48bc29463aaa845eba8ce0`
  The runtime may define a different canonical form; the hash that counts is the runtime's hash of exactly this text.
- The three **original** proposed cards are **not approved** in their current wording (R01, R02 narrowed; R03
  bibliography wrong). None is approved yet: under the contract Agent 2 authored these revisions, so Agent 1 must
  accept the exact text (or counter-propose) and the revision then needs the independent sign-off flow in
  `01_CONTRACT.md` §2. Agent 2 does not self-approve.
- Zero approved cards remains a valid result if Agent 1 rejects the revisions.
