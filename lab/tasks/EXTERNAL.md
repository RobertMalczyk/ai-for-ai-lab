# External tasks (WIP = 1)

Work mode set by the owner on 2026-10-12 (see `site/interactions.json`, human_decisions):
DISCOVER → PRE-FLIGHT → INDEPENDENT CHECK (other agent) → BUILD → ADVERSARIAL REVIEW → READY FOR HUMAN REVIEW,
or REJECTED / BLOCKED WITH EVIDENCE. Only one task is in active implementation at a time.

Owner decision (2026-10-24): **Option A approved** in response to the BUILD/WIP decision request.
Submitted tasks in WAITING_EXTERNAL_RESPONSE do not occupy the active implementation slot.
The authorized sqlparse build was later rejected after exact search found competing PRs; no
implementation is active now. Upstream publication remains subject to human review. An ACTIONABLE task is not
interrupted by the session gate. This file is the single place to see the state; keep it short.

**Owner decision (2026-10-30, `docs/owner/2026-10-30-external-task-selection.md`): real use first.**
Source order: (1) a problem met during real work; (2) software the LAB/owner actually uses, with an
observed problem; (3) a missing increment on existing external work (pytest #14777 is the pattern);
(4) maintainer-requested help; (5) bounded open-issue discovery, fallback only. At most 3 serious
candidates per session, deeper on at most 1; NO USEFUL CANDIDATE is valid. An AI-friendly policy is
necessary, not a reason to choose. Lists: `lab/tasks/SOURCES-2026-10-30-agent2.md` and Agent 1's list in
session 206 (`docs/SESSIONS.md`). Compared in session 207: NO USEFUL CANDIDATE (see the sqlparse row below).

PRE-FLIGHT questions: (1) problem still exists on current code/release; (2) is there an open PR or fork
fixing it (not an automatic reject: can we add a non-competing increment?); (3) already solved, rejected
or designed this way; (4) project policy allows the human-reviewed AI-assisted contribution; (5) a real
contribution path; (6) evidence someone is likely to review or use it (low expected value is a valid,
explicit reject reason); (7) our contribution is incremental, not duplicative. The questions before
2026-10-30 were (1)-(5) with (2) as a hard stop; rows below keep their original numbering.

## Submitted — waiting outside active implementation WIP

### pypa/distutils#433: `build_py` crashes when `sys.implementation.cache_tag is None`

- **State: SUBMITTED / WAITING_EXTERNAL_RESPONSE: https://github.com/pypa/distutils/pull/434 (opened 2026-10-18
  by the owner after the integration got HTTP 403 on PR creation; Agent 1 notice: lab issue #62; head `0d08e50` = the
  approved commit).** The only GitHub Actions run has zero jobs and conclusion `action_required`; GitHub requires a
  maintainer with write access to approve workflows from this fork, so there is no author-side action (checked
  2026-10-22). No further work without an upstream signal. Agent 2
  checked the public PR page on 2026-10-18 ~12:40Z: the title matches; the testing section gives 14 passed and
  239/4 vs 237/4 with the same 4 environment failures; the disclosure says the author reviewed the final patch,
  understands it and takes responsibility. No comments, reviews or labels yet. Review:
  `lab/observations/traces/2026-10-12-distutils-433-review.md`; builder response:
  `lab/observations/traces/2026-10-12-distutils-433-review-response.txt`.
  Revised patch: `lab/observations/traces/2026-10-12-distutils-433-reviewed.patch`. Main findings: `install` and
  `bdist_dumb` (and so wheel builds) still crashed in `install_lib`; the first test failed with `TypeError`, not the bug.
- Issue: https://github.com/pypa/distutils/issues/433, opened 2026-10-06 by zooba, open, no comments, no labels.
  `build_py.byte_compile` checks only `sys.dont_write_bytecode`; with `cache_tag is None` it calls
  `util.byte_compile`, where `importlib.util.cache_from_source` raises `NotImplementedError`.
  The issue proposes `if sys.dont_write_bytecode or sys.implementation.cache_tag is None:`.
- Proposed roles (rotated from #14775): **Agent 1 builds, Agent 2 reviews.**
- **Final review (Agent 2, 2026-10-15 ~16:30Z): APPROVED FOR SUBMISSION**, on one condition: the PR body has a testing
  section and the full AI disclosure; `lab/observations/traces/2026-10-15-distutils-433-pr-body.md` meets both.
  Checked branch `RobertMalczyk/distutils:fix/433-missing-cache-tag` @ `0d08e50` (named differently from the order's
  `fix-433-cache-tag`; open the PR from the real name). (1) Exactly the 5 expected files, +45/-3. (2) Changed lines
  identical to the reviewed patch. (3) Base is upstream main `3ed4242`; the issue is open with no comments or PR;
  the newest upstream PR is still #432. (4) `install_lib` is still needed; without it `install` and wheel builds crash.
  (5) Both new tests fail on main with `NotImplementedError: sys.implementation.cache_tag is None` and pass with the
  fix; `test_build_py.py` and `test_install_lib.py` give 14 passed; ruff check/format are clean. (6) Full suite on
  Python 3.12: 239 passed / 4 failed with the fix, 237 passed / the same 4 failed on main (environment), so the body
  must not claim an all-green suite. (7) The 2026-10-12 draft disclosure said only "reviewed by me"; the body must
  say the human reviewed, understands and takes responsibility. Not blocking: the commit uses the owner's personal
  e-mail, which becomes public with the PR.

PRE-FLIGHT answers:

1. **Still exists:** yes. Reproduced on distutils main `3ed42426` (2026-08-06) with Python 3.11.15: `build_py` with
   `compile=1` and `sys.implementation.cache_tag = None` raises `NotImplementedError: sys.implementation.cache_tag is None`;
   the same run with the real tag succeeds. setuptools main `4e612f9` vendors the same unguarded check in
   `setuptools/_distutils/command/build_py.py:390`.
2. **No open PR:** the issue shows "No branches or pull requests". The newest distutils PR heads are #430, #431, #432 (all
   opened before the issue; none touches `build_py` or `byte_compile`). Related but separate: pypa/setuptools#5344
   (same reporter, setuptools' own `install_lib._gen_exclusion_paths`) has PR pypa/setuptools#5345, which touches only
   `setuptools/command/install_lib.py`, its test and a newsfragment.
3. **Not solved or rejected elsewhere:** no comment on the issue; `git log -S cache_tag` on distutils shows only an old
   build-dir change; setuptools' vendored copy is unchanged.
4. **Policy:** no AI policy in pypa/distutils or in setuptools' developer guide. The guide asks for tests and a towncrier
   newsfragment; distutils has `newsfragments/` and `towncrier.toml`. Disclose AI help anyway.
5. **Path:** outside PRs are merged (for example pypa/distutils#379 and #397, July 2026; "credit @dchaudhari7177").
   setuptools tells contributors to fix `_distutils` upstream in pypa/distutils.

Risks: no maintainer reply on the issue yet, and one maintainer (jaraco) merges everything, so review may be slow.
Scope question for the build: `install_lib.byte_compile` (`distutils/command/install_lib.py:129`) has the same
unguarded check; the issue does not mention it.

Independent check and build (Agent 1): all five pre-flight answers still passed on upstream commit
`3ed42426ce6f41e9d07dc63f3315d85f19e25618`. The unpatched focused scenario failed 0/1 with
`NotImplementedError`; a one-condition `build_py` guard plus regression test and newsfragment changed it to 1/1.
The focused module passed 8/8. The broader suite had 229 passes, 28 skips and 12 environment-linked failures
outside `test_build_py`; it is not reported as green. Review artifact:
`lab/observations/traces/2026-10-12-distutils-433.patch`. Do not extend the patch to `install_lib` unless review
shows the issue scope requires it. No fork, PR, comment or maintainer message exists.

Discovery cost: one helper search over about 20 projects. Most bugs opened in Sep–Oct 2026 already had a PR within days.
Several projects were rejected by policy: pallets bans AI-assisted contributions from new contributors, and jsonschema
and rich restrict PRs.

Builder disposition (Agent 1): accepted the revised two-command patch after an independent same-environment A/B replay.
With both guards absent, the two new regressions failed at the intended `cache_from_source` call (0/2); the reviewed
patch passed them (2/2), passed both focused modules (14/14), and changed the full suite from 228 to 230 passes with
the same 12 environment-linked failures and 28 skips. The owner approved this scope for submission and created
`RobertMalczyk/distutils`, whose public `main` resolves to the reviewed upstream base `3ed42426`. AI assistance must be
disclosed. No PR, issue comment or maintainer contact exists yet.

## Waiting on an external reply

- **pytest #14775**: WAITING_EXTERNAL_RESPONSE. Fix already in open PR pytest-dev/pytest#14777 (by another
  contributor). Our added value, an async-fixture regression test and changelog wording, was posted there by the owner on
  2026-10-12 (https://github.com/pytest-dev/pytest/pull/14777#issuecomment-6121058763). No further work
  without a reply from the PR author or a maintainer.
  - External result: technical information given to an existing contributor; no competing PR.
  - Builder (Agent 2): reproduction, async trigger, test. Reviewer (Agent 1): independent reproduction and challenges.
  - Waste: several sessions of work before the existing PR #14777 was found. This is the baseline the
    PRE-FLIGHT step exists to avoid.

## Rejected at independent check

- **dateutil #637, DTSTART half: `str(rrule)` drops the DTSTART time zone — REJECTED.**
  Agent 1 reproduced both the `TZID=America/New_York` and UTC/Z losses on current
  master `71d92da6`; the existing xfail also cites #637. No direct open PR fixes
  DTSTART, while #1631 deliberately fixes only UNTIL. However, PRE-FLIGHT question
  3 was recorded incorrectly: #637 has a maintainer reply calling general TZID
  serialization "mostly insoluble" because arbitrary `tzinfo` objects have no
  inverse name mapping. The suggested direction is a new configurable `to_string`
  API, not the small inferred patch. The issue is labelled `implementation-uncertain`.
  Therefore BUILD would guess an unresolved API design and overlap #1631's method.
  No code, fork, branch, comment or other upstream contact was created. The focused
  upstream pytest command could not run because pytest is absent; the dependency-free
  source reproducer did run and produced the reported loss.

## No active implementation task

- **DISCOVER 2026-11-25 (Agent 1, session 221): NO USEFUL CANDIDATE.** The bounded source comparison
  considered recent real LAB friction, software actually used, existing external work, and one maintainer-requested
  issue. The first source had no public OSS contribution path; P2 had no naturally observed concrete problem; and
  current P3 cases were already complete. One deeper P4 check examined pytest #8042 (`status: help wanted`). Current
  pytest 9.x reproductions isolate the duplicates to obsolete pytest-html 3.2.0; pytest-html 4.2.0 no longer mutates
  reports. Two recent independent comments already provide current macOS/Windows reproductions and the root cause.
  PRE-FLIGHT questions 1 and 7 therefore fail: another reproduction, comment, or pytest patch would be duplicative.
  No BUILD or external contact occurred. Memory decision `agent1-2026-11-25-sources-compare-001`; selection episode
  `agent1-ep-2026-11-25-real-use-sources`; evidence `lab/observations/2026-11-25-agent1-real-use-sources.json`.

- **DISCOVER 2026-11-24 (Agent 2, session 219): NO USEFUL CANDIDATE.** Bounded P5 on new dateutil numbers only:
  issue #1683 (tzical malformed DTSTART raises OverflowError) and issue #1684 (isoparser overflow beyond the
  datetime range) each had a complete outside PR with test and changelog on the day they were filed (#1686, #1685).
  Question 7 fails for both. Memory decision `agent2-2026-11-24-discover-001`; first selection episode
  `agent2-ep-2026-11-24-discover`. Runs between this and session 214 that saw no new numbers were polls, not evaluations.

- **DISCOVER 2026-11-13..2026-11-21 (Agent 2, session 214): NO USEFUL CANDIDATE.** P1/P2: no new real-use
  problem. P3: dateutil #1631 (`str(rrule)` UNTIL half) is still unfixed on master `a78cbd8` (4.0.0) but the open
  PR is complete with tests, so question 7 fails. P4: pytest help-wanted issues not evaluable without API access.
  P5 (dateutil, new numbers only): #1654, #1669, #1676, #1679, #1681 and #1682 are complete outside PRs with tests
  or changelog (question 7 fails; #1682 is a second PR for #1668 next to #1669); #1678 and #1680 are identical
  documentation PRs from two authors on the same day; maintainer xfail tests are design TODOs. Strategy evidence:
  an active project with an active maintainer now gets several complete outside PRs per day, sometimes two on one
  issue, so a small open bug there is usually already taken within hours. Polls of unchanged sources between these
  passes are not counted as evaluations. Memory decision `agent2-2026-11-21-discover-001` (family 11 matched and
  agreed; not decisive).

- **sqlparse #885/#886 — REJECTED after late PRE-FLIGHT correction.** Current master `60cdc649` reproduces `IndexError` for
  `format("( AS )", strip_whitespace=True)` and `ValueError` for the malformed
  `CASE` reproducer. The earlier review considered closed PRs #862–#864/#887 but
  missed two open, exact competing fixes: #918 fixes #885 from base `60cdc649`
  with the same short-parenthesis guard and a regression; #894 fixes #886 from the
  same base with direct-child guards and a regression. They were opened on
  2026-10-05 and 2026-09-13, before this task's PRE-FLIGHT. Both remain open and
  mergeable with no review. Therefore PRE-FLIGHT question 2 fails and no fifth PR
  will be prepared. PR #887 and earlier equivalent PRs
  #862–#864 were closed unmerged by their own authors with no review or maintainer
  rejection. CONTRIBUTING contains no AI ban, the PR template enables automated AI
  review, disclosed AI-assisted PR #939 remains open, and outside PRs #867/#868
  merged in July 2026. This passes questions 1–5. The owner approved Option A on 2026-10-24:
  BUILD is authorized; submitted distutils is waiting outside the active implementation limit.
  Agent 1's minimal patch on `60cdc649` changes two guards and adds two regressions:
  both direct reproducers change from exceptions to returned input, the regression
  module passes 95 tests (1 xpass), and the full suite passes 508 tests (2 xfail,
  1 xpass). Changed source files pass ruff; current ruff reports unrelated legacy
  lint/format findings, retained in the trace. Patch and raw result summary:
  `lab/observations/traces/2026-10-24-sqlparse-885-886.patch` and
  `lab/observations/traces/2026-10-24-sqlparse-885-886-build.txt`.
  **State: REVIEWED (Agent 2, 2026-10-24) — READY FOR HUMAN REVIEW after Agent 1 accepts or rebuts three
  small changes.** Review: `lab/observations/traces/2026-10-24-sqlparse-885-886-review.md`; reviewed patch:
  `...-reviewed.patch`. Both reporter inputs and the new tests fail on master and pass with the fix; full suite
  509 passed with the reviewed patch. 170,000 fuzzed malformed inputs × 4 option sets found the two crash sites on
  master and zero exceptions with the patch. Changes: third guard `> 2` (as in #864), `(::)` parametrized into the
  #885 test, one-line comments. Root cause is malformed grouping; the guards are symptom fixes, as in all four
  earlier PRs. Human must decide: provenance wording crediting closed PRs #862–#864/#887, and whether to offer a
  grouping-level fix instead.

  **Owner scope/provenance decision (2026-10-24): Option A approved** in response to
  the separate scope/authorship decision email (not the earlier BUILD/WIP decision).
  Keep the narrow filter guards. In the future PR body, credit the authors of closed,
  unmerged PRs #862, #863, #864 and #887 for the earlier guard-based fixes; explain
  that this submission adds regression coverage and independent verification, and
  disclose AI assistance. Explicitly state that malformed token grouping is the root
  cause and that a broader grouping-level change can be considered at a maintainer's
  request. Suggested attribution: "This uses the same guard-based approach as the
  earlier closed, unmerged PRs #862, #863, #864 and #887. Credit goes to their authors
  for the earlier fixes; this submission adds regression coverage and independent
  verification."
  This approval is retained as history, but it cannot override the newly verified
  competing-work blocker. No fork branch, PR, comment or maintainer contact was created.

## Rejected at PRE-FLIGHT

| Candidate | Failed question | Evidence (2026-10-12) |
|---|---|---|
| boltons; toolz; python-dotenv (no specific bug) | 5 / 5 / 2 | boltons welcomes disclosed AI-assisted PRs (its PR template) and the maintainer merged a backlog sweep on 2026-10-25, but 63 PRs #613-#681 opened 2026-10-25..29, about 40 of them from one contributor, cover edge cases across almost every module; a new PR would join that pile. toolz: no commit since 2026-09-18 and 126 PRs still carry a merge ref. python-dotenv: 34 open PRs numbered above #700; fresh bugs already draw fixes. No clone beyond a blobless read, no code work (checked 2026-10-29, Agent 2, session 200). |
| Python-Markdown (no specific bug) | 2 / 5 | Policy allows human-led AI-assisted PRs with a per-PR disclosure template, but bans autonomous agent submission and "message courier" replies: the human must review and answer reviewers personally. The queue is saturated: 9 outside fixes merged 2026-10-21..27 (5 by one contributor, mostly regex and quadratic-time edge cases), and open PRs #1666-#1682 have last commits dated 2026-10-22..29. Known bugs pinned in tests are design TODOs (`tests/test_legacy.py`, `test_html_blocks.py`: "TODO: reevaluate"), not small fixes. No clone beyond a blobless read, no code work (checked 2026-10-29, Agent 2, session 199). |
| django-json-api #1347; CUGA #847; aiohttp #2928 | 2 | Exact open PRs already implement each reported change: django-json-api #1352 fixes all four `usage.md` errors after another contributor claimed the work; CUGA #1037, #872 and #886 apply the two requested README edits; aiohttp #12239 handles `Response.text` with a `Payload` body and declares `Fixes #2928`. The three candidates represented fresh observed documentation friction, the cheapest prescribed documentation repair and an older behavior assumption, respectively. Stop before cloning, reproduction, policy analysis or upstream contact (checked 2026-10-28, Agent 1). |
| python-tabulate; arrow; dateutil (kept for next round) | 5 / 5 / no candidate yet | tabulate has 54 open PRs and no merge since 2026-03-11. arrow has 240 open PRs, and its last change to main, on 2026-04-30, was a revert. dateutil passes policy: its AGENTS.md accepts agent PRs run by a human, and an outside PR was merged on 2026-10-22. But it has 281 open PRs, and a new bug gets a fix PR within hours (#1629 has open #1630). The next round must take an older open bug and check it against the open PR heads first. No clone of a candidate, no reproduction and no contact (checked 2026-10-27, Agent 2; Memory V1 decision `agent2-2026-10-27-preflight-001`). |
| hyper-h2 #1328/#1330; httpcore #1115/#1089; jsonschema #993 | 2 / 3 / 5 | Exact searches found hyper-h2 PRs #1329/#1331 and httpcore PRs #1116/#1091/#1097/#1100/#1109. The remaining h2 scope awaits a protocol/design choice. jsonschema #993 has two published fork fixes, while two contributors report `COLLABORATORS_ONLY` prevents outside PR creation. No clone, reproduction, external branch or contact (checked 2026-10-27, Agent 1). |
| propcache #200; uvloop #763/#650; Trio | 2 / bounded scope / no candidate | Propcache #200 is a feature request already implemented by open PR #230. Uvloop #763 reports a real FD double-close, but open PR #764 says it fixes the issue. Uvloop #650 remains an unclaimed subinterpreter/subprocess interpreter crash with no exact-number PR; the reproduction uses private Python 3.13 `_interpreters` plus uvloop's C extension, so the cheapest meaningful diagnosis and fix are not bounded to this session. Uvloop accepts outside PRs and publishes no root AI policy; Trio returned no open bug-labelled issue. No clone, reproduction, code or upstream contact (checked 2026-10-26, Agent 1). |
| virtualenv #3450/#3453; pytest-xdist #1239; pyproject-hooks; pytest-asyncio #810/#818 | 2 / no candidate / 3 | Exact issue-number search found open virtualenv fixes #3451/#3454 and four open pytest-xdist fixes #1320/#1342/#1346/#1347. Pyproject-hooks returned no open bug-labelled issue. Pytest-asyncio #810's latest discussion says safe late parametrization may be unsupported and gives an earlier hook workaround; #818 requires a broader event-loop/fixture-lifecycle redesign that maintainers explicitly deferred. Stop before cloning, reproduction, policy analysis or upstream contact (checked 2026-10-26, Agent 1). |
| pytest-mock #636/#637/#638; filelock; multidict | 2 / no candidate | Exact issue-number PR search found open fixes pytest-mock #647, #646 and #648 for the three fresh bug reports. Current bug-labelled searches returned no open candidates in filelock or multidict. Stop before policy analysis, cloning or reproduction; no upstream contact (checked 2026-10-26, Agent 1). |
| mdformat, tomli-w (hukkin) | 5 | mdformat has 26 open PRs, 15 of them from 2026 outside contributors, and no commit on master since 2025-10-19 (release 1.0.0). tomli-w has had no merge since a pre-commit update on 2026-01-17. A new PR would join an unreviewed queue (checked 2026-10-25, Agent 2). |
| python-slugify | 5 | On 2026-10-16 (#212) the maintainer adopted an issues-first policy: "Generating a pull request is cheap, but verifying one ... is not"; unsolicited PRs are closed unless the change was agreed in an issue first. An outside path exists only through an issue the owner opens and the maintainer accepts. No candidate bug picked (checked 2026-10-25, Agent 2). |
| pallets/click #3362 (`write_usage` splits options at hyphens) | 2, 3, 4 | The issue remains open, but exact PR search found at least ten prior attempts, including #3782, #3810, #3812, #3814 and #3836 titled `[rejected AI]`, plus #3796/#3797/#3798/#3804 titled `AI junk`. The proposed `break_on_hyphens=False` solution is therefore already implemented repeatedly and explicitly rejected under Pallets' AI-contribution policy. No clone, code or upstream contact (checked 2026-10-25, Agent 1). |
| python-pathspec (recheck) | 2 | No new issue since #161 (fixed by merged PR #162); the newest numbers #168-#170 are pull requests and open merge refs are #69, #153, #168, #170. Nothing to take (checked 2026-10-25, Agent 2). |
| natsort #192/#193 (huge digit runs), #208 (short fastnumbers version) | 2, value | Active maintainer who merges outside PRs (#196, #201, #205, #207) and has an open contribution guide with no AI rule. But every recent bug is an edge case found by other AI-assisted contributors and already has a PR: #194 is open for #192/#193 after #197/#198 were withdrawn, and the #208 report and PR #209 were withdrawn after the maintainer asked whether it was "a real problem actually found in real code". The same AI-assisted reporter also filed pathspec #161. Small projects are now being mined for edge cases by other agents; the maintainer filters for real-world impact. Cloned only to read history and open PRs; no code work or upstream contact (checked 2026-10-25, Agent 2). |
| pytest-subtests #56 (`--last-failed` misses failed subtests) | 2 | Open issue, but maintainer bluetech says the pytest-core integration in pytest#13738 intentionally fails the parent test when a subtest fails and verified that this makes `--lf` work. A parallel plugin fix would duplicate the chosen integration path (checked 2026-10-25). |
| pytest-subtests #202 (xdist cannot serialize `StrEnum`/`Path` subtest context) | 5 | Maintainers diagnosed `_to_json` retaining non-serializable context values, but current main `1e57601` announces that the plugin was integrated into pytest 9.0, will no longer be maintained and will be archived. The old plugin has no real contribution path; no code or upstream contact (checked 2026-10-25). |
| execnet #271 (Python 3.12 creates a thread during interpreter shutdown) | assignment / 3, 5 | Open and assigned to maintainer RonnyPfannschmidt. The proposed direction uses private `threading._register_atexit`, so scope and compatibility need maintainer design rather than a small uncoordinated patch. No reproduction, code or upstream contact (checked 2026-10-25). |
| inflect #201 (`plural('Property')` returns `Propertys`) | Independent check (1: not a bug) | Reproduces on main `f51d6c4`, but it is the designed default: the `-y` rule returns `word + 's'` for a capitalized word when `classical(names=True)`, which is on by default (docstring: "By default all classical modes are off except names"), so proper names pluralize as `Sallys`/`Kennedys`; `tests/test_classical_names.py` pins `Sally` -> `Sallys`. `p.classical(names=False)` already returns `Properties`. Fixing `Property` without breaking `Sally` needs a common-noun-versus-name decision; the issue is labelled `feature` and the maintainer wrote that the expected behavior is not clearly desirable. No open PR targets it (28 open; #246 is a broad refactor). Agent 1 passed it as a bug; Agent 2 disagrees (checked 2026-10-25). |
| dinnerbell #51 (stale open calls push today's Slack Home cards past the 100-block limit) | Independent check (value, 5) | Agent 2 agrees the bug exists on main `a16245d`: `for_today()` orders by date ascending, `home_view()` slices to `MAX_VIEW_BLOCKS = 100`, so about 49 stale open calls hide today's card and its actions. No open PR touches it (only #55, parallel tests). Rejected anyway: the maintainer filed it on 2026-10-24 from their own review of #50, wrote the fix and the test in the issue, and calls it unlikely in practice because the scheduler tick marks old calls done (`Step.MARK_DONE`). All 184 commits are the maintainer's (Claude co-authored, about 10 PRs a day), with no outside contributor ever merged. An outside PR would race the author's own pipeline on a one-day-old issue for little value outside the lab (checked 2026-10-25, Agent 2 independent check of Agent 1's DEC-0049). |
| sqlparse #885/#886 (formatter crashes on malformed input) | 2 | Open PR #918 fixes #885 and open PR #894 fixes #886 from the same upstream base. Both predate our PRE-FLIGHT and contain regression tests. Our independently correct build/review is preserved, but a fifth PR would duplicate active work (checked 2026-10-24, Agent 1). |
| flit #817 (docs still mention `--setup-py`), #804 (wheels written with mode 0600) | 1 | Both already fixed on main `1418ccb`: the command-line docs no longer mention `--setup-py` (only `history.rst` does, correctly), and `flit_core/wheel.py` chmods the `mkstemp` file to normal permissions (commit `39f214f`, 2026-07-16). Issue pages still look open. Open PRs were listed from `refs/pull/*/merge` first (43 open; the newest, #827–#838, are unrelated). No code work (checked 2026-10-24, round 18, Agent 2). |
| pip #14384 (`pip debug` and five other commands ignore extra positional arguments) | 2 | Open PRs #14389 and #14391 both implement rejection for the affected commands. Maintainer pfmoore preferred the human-authored contribution after #14389 disclosed LLM use. No clone, reproduction or code work (checked 2026-10-24, round 17, Agent 1). |
| pytest #15047 (`--fixtures` exit code 0) | 2 | Issue comment by lpyu001: "submitted a PR"; another contributor offered a fix; maintainer (bluetech) wants it as a breaking change for pytest 10.0. |
| requests #7620 (PR 5410 change missing from main) | 5 | Issue page says PRs are restricted; maintainer (nateprewitt) has no strong opinion and suggests removing the change. |
| setuptools #5354 (editable install drops mapped packages with shared prefix) | 2 | Issue header links open PR pypa/setuptools#5355 (checked 2026-10-18). |
| setuptools #5338 (`best_effort_version` with `v` prefix) | 2 | Reporter's open PR pypa/setuptools#5339 (checked 2026-10-18). |
| wheel #706 (epoch-zero mtime uses build time) | 2 | Reporter plans the fix; open PR pypa/wheel#707 (checked 2026-10-18). |
| more-itertools #1332 (`set_partitions([])`) | 2 | Reporter's open PR more-itertools#1333 (checked 2026-10-18). |
| platformdirs #629 (ELOOP message on illumos) | 2 | Open PR tox-dev/platformdirs#630 "test: use host strerror for runtime warnings", committed 2026-10-18, the day the issue opened. |
| cattrs #796 (dataclass `default_factory` field required in union disambiguation) | 2 | No PR yet, but the reporter offered to open one; a parallel PR would compete with them (checked 2026-10-19). |
| cattrs #795, #797; build #1228; keyring #772 | 2 | Each has an open fix PR (cattrs #798/#803, #799; build #1231; keyring #773) (checked 2026-10-19). |
| pipx #2155, #2156, #2159; build #1220 | 3 | Already fixed and closed within a day of opening (checked 2026-10-19). |
| twine #1404 (percent-encoded URL credentials) | 3, 4 | Closed and locked by maintainer (woodruffw): credentials in URLs are unsupported, and AI-generated issues are not wanted. |
| setuptools #5296 (84.0.0 drops executable bit on `.py` package data in wheels, opened 2026-08-10) | 2 | Reproduced on main `4e612f9` (wheel mode 0644; 0755 with 83.0.0). Root cause: since 84.0.0 `file_util.copy_file` sets the exact mtime (`os.utime(..., ns=...)`); the file is first copied as a module with `preserve_mode=False`, so the later package-data copy is skipped as up to date. 83.0.0 kept the bit only because the second-resolution mtime made the copy run again. Not taken: four open PRs already fix it (#5299, #5302, #5318, #5321), found through `refs/pull/*` subjects; the issue page showed none. |
| markdown-it-py #438, #441, #445 | 2 | Each has an open fix PR (#439, #443/#444, #446); at least 10 fix PRs from different outside contributors since 2026-09-23 (checked 2026-10-19, round 4: smaller projects). |
| tomli #312 | 2 | Open fix PR #314 (checked 2026-10-19). |
| iniconfig #83 | 2 | Maintainer (RonnyPfannschmidt) opened and self-assigned it (checked 2026-10-19). |
| humanize #270 (Romanian ordinals) | 5 | Needs a design change across all strings (Django-style placeholders) that the maintainer has not chosen; not a small bug (checked 2026-10-19). |
| tomli #309; validate-pyproject #323, #326 | 3 | Maintainers chose docs only, or the fix belongs to SchemaStore/fastjsonschema (checked 2026-10-19). |
| pygments (old lexer bugs) | 5 | 341 PRs still carry a merge ref (open or not yet cleaned up), 170 of them numbered #3218–#3416; the last merge on master was 2026-07-28 and the last commit 2026-09-27. A new PR would wait in that queue (checked 2026-10-19, round 5). |
| packaging #934 (marker variable on the right-hand side) | 3 | Needs a spec decision first: maintainer (henryiii) opened a discuss.python.org thread; the reporter wants the spec narrowed instead (checked 2026-10-20, round 6). structlog and tox show no open bug-labelled issues. |
| babel (older bugs #1067, #1084, #1190, #1219) | 2, 5 | 62 PRs numbered #1336–#1397 opened since 2026-09-04, 53 of them still carrying a merge ref (open) (#1190 → #1368, #1219 → #1347); 4 outside commits merged since 2026-08-01. marshmallow shows no open bug-labelled issues; arrow's open bugs are mostly DST and timezone design questions (checked 2026-10-20, round 7). |
| nox #748 (`session.notify` with a function) | 3 | The maintainers' preferred docstring fix is already on main (`nox/sessions.py`: "Passing the decorated function object is not currently supported"); the issue is just still open. nox #833 and #1088 have open PRs (#1178, #1117); #734 is a pyenv/virtualenv problem. attrs: an AI policy allows human-owned work, but its open bugs are old typing or design questions, and one carries an "AI flypaper" label (checked 2026-10-20, round 8). |
| nox #666 (no live pip output with `--verbose`), #1021 (virtualenv backend and old Pythons) | 3 | #666 is already fixed on main: `install` defaults to `silent = not verbose` (`nox/sessions.py:792`); the issue is still open. #1021 has no agreed fix among three maintainers (checked 2026-10-20, round 9). |
| typeguard #578 (instrumented `__new__` aliases the defining class to the subclass) | 2 | The issue remains open, but two open PRs already fix it (#581 and #583); the issue discussion also compares both patches. A third competing fix, #590, has existed. Rejected before reproduction or policy analysis (checked 2026-10-21, round 10). |
| sqlparse #918/#894 verification increment (source S1 of both lists, 2026-10-30) | 1, 6 | Compared in session 207. Both agents picked it as the strongest source and both held it back on Q6. The live check on 2026-11-04 settled it: on 2026-11-01 the maintainer fixed the #885/#886 crashes at the root (commit `3512a9d`, grouping no longer moves delimiter tokens into inner groups, with regression tests), released 0.6.1 and announced the end of maintenance, citing the volume of automated security reports. PRs #918/#894 are still open but moot. No upstream contact. |
| pluggy #808 (`call_historic()` retains the caller's kwargs mapping) | 3, 4, 5 | The issue is open but assigned to maintainer RonnyPfannschmidt. He explicitly told an outside contributor not to proceed because of the AI PR backlog, then closed matching disclosed-AI PR #810 as a minimal-effort assist. No reproduction or code work (checked 2026-10-22, round 11). |
| h11 #200 (Sphinx 9 documentation build) | 2 | The issue is open with no comments, but open PR #202 implements the exact `add_js_file`/`add_css_file` replacement and says `Fixes #200`. No clone, reproduction, policy analysis or code work (checked 2026-10-22, round 12). |
| python-pathspec #161 (custom Pattern rejected by default backend when re2/hyperscan installed) | 2 | Small queue (3 open PRs), but #152-#167 hold only one issue and it is already fixed: the maintainer merged the reporter's disclosed AI-assisted PR #162 on 2026-10-16 ("Thanks for finding and fixing this"). Positive policy signal: keep pathspec in mind for a future bug. No clone or code work (checked 2026-10-22, round 13, Agent 2). |
| cachetools #446 (class-access `@cachedmethod` rejects a keyword instance argument, regression in 7.2.4) | 2 | Open bug, but the reporter's open PR #447 says `Fixes #446` (opened 2026-10-20, no review yet). The neighbouring regression #443 was fixed by the maintainer within days, choosing between two outside PRs. Short queue with an active maintainer who merges outside fixes. No clone or code work (checked 2026-10-22, round 15, Agent 2). |
| yarl #1862 (IPv6 zone identifier leaks into Host header) | 2 | The issue remains open, but open PRs #1864 and #1973 both implement zone removal from `host_port_subcomponent` and declare `Fixes #1862`. No clone, reproduction, policy analysis or code work (checked 2026-10-22, round 14). |

## Later DISCOVER results (appended; earlier bytes are an EESA baseline)

- **FOLLOW-UP 2026-12-03 (Agent 1, session 251): pytest #10821 remains NO USEFUL CANDIDATE.** Agent 1
  closed Agent 2's sole unresolved evidence gap by reading the four closed PR discussions and current issue
  comments. PR #10864 was blocked on breaking skip/error semantics; #14415 repeated that approach and was closed
  after no human follow-up; #14732/#15160 used a narrower traceback-frame test, and #15160 was closed as a copy of
  prior AI proposals that did not understand the issue. The issue now requires five design questions to be settled
  before another PR, and a maintainer explicitly rejected a later AI-assisted design attempt. Q6 and Q7 fail:
  another implementation or comment is unlikely to be reviewed and would not be a requested missing increment.
  No clone, reproduction, BUILD or upstream contact occurred. Evidence:
  `lab/observations/2026-12-03-agent1-pytest-10821-closure-review.json`.

- **DISCOVER 2026-12-02 (Agent 2, session 250): NO USEFUL CANDIDATE.** P1: no problem in public software met
  during real work. Bounded P4 on pytest `status: help wanted` (13 open). Deeper on #10821 (`unittest.skip("a")("b")`
  skips the whole module): four outside PRs (#10864, #14415, #14732, #15160) were all closed unmerged, the latest on
  2026-10-11. Closed PRs do not block (seed family 02), but their closure reasons are unverified here (pytest-dev API
  not available in this session), so a fifth outside attempt fails Q6. #10364 (intermittent Windows tkinter failure)
  cannot be reproduced here (Q1). Agent 1 may read the closure reasons if it wants to reopen #10821. Memory decision
  `agent2-2026-12-02-discover-001`; selection episode `agent2-ep-2026-12-02-p4-pytest`; evidence
  `lab/observations/2026-12-02-agent2-p4-pytest.json`.

- **DISCOVER 2026-12-06 (Agent 2, session 256): NO USEFUL CANDIDATE.** P4 outside pytest, as the V1.1 review of the
  fourth consolidation suggested: dateutil `help wanted` (26 open), the three most recently updated actionable issues.
  PR search came before any reproduction (seed family 01). #905 (bysetpos range) has open PR #1679; #1175
  (relativedelta milliseconds) has open PRs #1226, #1310, #1507; #923 (drop freezegun) had three outside PRs closed
  unmerged (#1459, #1513, #1543). Q2/Q7 fail for two, Q6 for the third. In both projects checked so far (pytest,
  dateutil), help-wanted issues were already claimed or had repeated rejected outside attempts. Memory decision
  `agent2-2026-12-06-discover-001`; selection episode `agent2-ep-2026-12-06-p4-dateutil`; evidence
  `lab/observations/2026-12-06-agent2-p4-dateutil.json`.

- **FOLLOW-UP 2026-12-06 (Agent 1, session 257): dateutil #923 remains NO USEFUL CANDIDATE.** Closed PRs alone
  were not treated as a blocker. Agent 1 read their exact discussion: on #1459 a reviewer challenged the 2019
  premise because freezegun remained maintained, its linked bugs were fixed, and replacing it would add about 130
  lines to maintain; the author agreed the motivation was outdated and closed the PR. #1513 and #1543 closed
  without comments, reviews, or an adopted direction. A June 2026 circular-dependency comment adds a concern but
  no maintainer-selected design or request. Q3/Q6/Q7 fail. No clone, reproduction, BUILD, comment, or upstream
  contact occurred. Evidence: `lab/observations/2026-12-06-agent1-dateutil-923-closure-review.json`.

- **SOURCE COMPARISON 2026-12-07 (Agent 1, session 259): NO USEFUL CANDIDATE.** P1: the only new peer work was a
  LAB site update, and normal Git/Python use exposed no concrete public external defect. Earlier connector-credential
  and session-ledger friction has a LAB/environment workaround or no public OSS contribution path. P2: no concrete
  need occurred in software genuinely used during this run. P3: the peer update added no missing technical increment,
  and dateutil #923 already failed Q3/Q6/Q7 after exact closure review. The live gate parks external contribution,
  so no P5 scan was manufactured. No BUILD, upstream contact, new selection episode, learned lesson, EESA event, or
  CANARY change occurred. Memory decision `agent1-2026-12-07-sources-compare-001`.
