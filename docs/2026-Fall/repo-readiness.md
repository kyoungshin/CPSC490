# Group repository status: Sprint 4 readiness (the whole paper, §0–§8, and a fully functional prototype)

## Word export check (Dec 16): fix these in `proposal.md`

You submitted the Preview (Sun Nov 29) and you submit the Final (Sun Dec 20) as Word files made from `proposal/proposal.md`. I converted every group's `proposal.md` (both `main` and `develop`) with pandoc and the course converter, using the command in [README §3](https://github.com/kyoungshin/CPSC490#3-the-proposal-proposalproposalmd). All 20 convert without errors. The table below lists what still comes out wrong in Word, on the branch with your fuller proposal.

**Three groups still need the updated converter: G13, G18 and G19. As of Dec 16, sixteen groups have it: G02, G03, G04, G05, G06, G07, G08, G09, G10, G11, G12, G14, G15, G16, G17 and G20** (G01 runs its own edited copy). Since Nov 18, [`proposal/to-word.lua`](https://github.com/kyoungshin/CPSC490/blob/main/proposal/to-word.lua) scales every picture to fit the page: at most 6.5 in wide and 8.5 in tall, aspect ratio kept. With an older copy, a tall diagram runs off the bottom of the page. Copy it, and [`proposal/reference.docx`](https://github.com/kyoungshin/CPSC490/blob/main/proposal/reference.docx), into your `proposal/` folder, replacing your old copies. Then run the README command again.

**〈placeholders〉:** the converter warns about any 〈…〉 left outside the guidance quotes, and Word prints it as typed. Sprint 4 finishes the whole paper, so none may remain: clear every one before the Final. Sixteen groups have none left as of Dec 16.

**Fix the paper in `proposal.md`, not in Word.** Don't fix the Word file by hand: change `proposal.md` and convert again. Only image adjustment is allowed in Word.

| Group | Branch | Converter in your repo | What comes out wrong in Word |
|---|---|---|---|
| G01 | `main` | Your own edited copy (it adds a text style for table cells) | Clean. If you take a later course update of `to-word.lua`, carry your edit over. |
| G02 | `develop` | Current | Clean. |
| G03 | `develop` | Current, but `reference.docx` is missing: add it | 〈…〉 in §1, §4, §7 and §8. |
| G04 | `develop` | Current | Clean. |
| G05 | `develop` | Current | Clean. |
| G06 | `main` | Current | Clean. |
| G07 | `main` | Current | Clean. |
| G08 | `develop` | Current | Clean. |
| G09 | `develop` | Current | Clean. |
| G10 | `main` | Current | Clean. |
| G11 | `main` | Current | 〈…〉 in §1 and §4. |
| G12 | `develop` | Current | Clean. |
| G13 | `develop` | Old copy: replace it | Clean. |
| G14 | `develop` | Current | Clean. |
| G15 | `develop` | Current | Clean. |
| G16 | `main` | Current | Clean. |
| G17 | `main` | Current | 〈…〉 in §6–§8. |
| G18 | `develop` | Old copy: replace it | Clean. |
| G19 | `develop` | Old copy: replace it | 〈…〉 in §4. |
| G20 | `develop` | Current, but `reference.docx` is missing: add it | Clean. |

> [!IMPORTANT]
> **New (Nov 20): this page now checks Sprint 4 readiness.** Every group has had its Sprint 3 review and is in Sprint 4. Sprint 4 asks for the same three rules of thumb, taken to the finish: **finalize `proposal.md` as the whole paper, §0–§8, more than 50 pages** without the Appendix, and **complete the prototype so it is fully functional**. You run Sprint 4 on the board as usual, and I grade it on the same five rubric lenses; this page is a readiness check, not your sprint grade. Find your group's card below: it says what's missing and what to do, in order.
>
> **The marks now measure against the Sprint 4 bar.** Rule 2 used to ask for §0–§4 and now asks for the whole paper; rule 3 used to ask for one working slice and now asks for the complete prototype. A mark can read lower than in the last edition with nothing in your repository having gone backwards.

**CPSC 490 · Fall 2026 · swept Dec 16, 12:40 PM PST.** Earlier editions are kept in this file's git history.

**Jump to your group:**

| [**G01**](#g01) | [**G02**](#g02) | [**G03**](#g03) | [**G04**](#g04) | [**G05**](#g05) | [**G06**](#g06) | [**G07**](#g07) | [**G08**](#g08) | [**G09**](#g09) | [**G10**](#g10) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| [**G11**](#g11) | [**G12**](#g12) | [**G13**](#g13) | [**G14**](#g14) | [**G15**](#g15) | [**G16**](#g16) | [**G17**](#g17) | [**G18**](#g18) | [**G19**](#g19) | [**G20**](#g20) |

## What's due, and when

| Groups | Sprint 4 | Sprint 4 ends | Presentation and prototype demo (Zoom, 7 PM) |
|---|---|---|---|
| G01–G05 | Nov 10 – 30 | **Mon Nov 30** | Tue Dec 1 |
| G11–G15 | Nov 12 – Dec 2 | **Wed Dec 2** | Thu Dec 3 |
| G06–G10 | Nov 17 – Dec 7 | **Mon Dec 7** | Tue Dec 8 |
| G16–G20 | Nov 19 – Dec 9 | **Wed Dec 9** | Thu Dec 10 |

- **Sun Nov 29 (past): Preview Project Proposal Paper.** It was due with every section drafted and §0–§4 complete. The page counts below are the bar for the Final (Dec 20), not for the Preview.
- **The day before your presentation: Sprint 4 ends.** Sprint 4 is one week longer for every group because of Thanksgiving week (updated Nov 19).
- **Your presentation: the prototype demo.** You demo the finished prototype there, and every member speaks.
- **Sun Dec 20: Final Project Proposal Paper.** §5–§8 complete, more than 50 pages without the Appendix (more than 45 of them in §0–§4; §5–§8 can be written in 5–6 pages), Preview feedback addressed. No late submissions.

The full calendar is on the [sprint schedule](https://github.com/kyoungshin/CPSC490/blob/main/docs/2026-Fall/sprint-schedule.md).

## The three rules of thumb, at the Sprint 4 bar

1. **Every PR references its issue, and every issue is linked from `proposal/proposal.md`.** Each PR says `Closes #N`. Epics and stories are cited in §2; every feature, task and sub-task is cited in §4 as a typed reference such as `[feature:#23]`. Every user story is broken down on the board into sub-issues: story → feature (or enhancement or bug) → task → sub-task. **Story points go on the user story only, once**; don't point its features or tasks. Every child issue has one assignee and the Sprint milestone, and moves across the board as you work. If your group uses `main` and `develop`, keep the two streams apart: develop on `develop` during the sprint, and release from `develop` to `main` at the end of the sprint. Steps: [git-workflow.md](https://github.com/kyoungshin/CPSC490/blob/main/docs/git-workflow.md); worked example: [#1 → #3 → #6 → #5 → #7](https://github.com/kyoungshin/CPSC490/issues/1).
2. **The proposal is the whole paper, §0–§8, and it stands on its own.** The final paper runs more than 50 pages in Times New Roman 11 pt, 1.5 spacing. **At the Final (Dec 20), every group needs more than 45 pages in §0–§4; the rest, §5–§8, can be written in 5–6 pages** (added Nov 27; it applies at the Final only, not at the Preview). The Appendix doesn't count toward that, and issue links move into the Appendix when `proposal.md` is converted to Word, so a table of issue links adds no pages. Write full paragraphs that explain the work and end each one with its issue references. No template text or 〈placeholder〉 may remain.
   - §0 Abstract, §1 Introduction, §1.1 Related Work (a pros-and-cons table across existing work, then prose on what you do differently), §1.2 Problem Statements, §2 Goals and Objectives, §3 Proposed Approaches.
   - **§4, the largest section, where most of your pages come from:**
     - Environment and resources, with the reason for each choice.
     - One specification per epic: scope, functional and non-functional requirements, acceptance criteria and open questions ([model](https://github.com/kyoungshin/CPSC490/blob/main/docs/specs/example-spec.md)).
     - Design documents: context, components, data model, data flow, key decisions with the alternatives you rejected, and what isn't designed yet ([model](https://github.com/kyoungshin/CPSC490/blob/main/docs/design/example-design.md)).
     - Diagrams, each with prose that explains it.
     - Implementation details of what the prototype does.
     - The planned activities, written in prose.
   - Every spec, design section and diagram must be in `proposal.md`, either in full or summarized and linked from §4.
   - **§5 Project Outcomes:** one or two paragraphs on what exists when the project is finished, naming the deliverables, what the prototype demonstrates and how to run it.
   - **§6 Project Timeline:** your plan for CPSC 491 next semester, not this fall's sprints: the tasks (your §2 objectives), milestones, estimated hours and the assumptions behind them.
   - **§7 AI Usage:** which tools, for which tasks, about what fraction of each artifact, and how you verified the result. Naming a tool is not a disclosure.
   - **§8 References:** numbered in the order first cited, cited in the text as [1], [2]; every source in §1.1 appears here.
3. **The code under `prototype/` must always work, and by the end of Sprint 4 it is complete.** Whatever is in it has to install, run and pass CI (the *Prototype build & tests* job). Every story you put in scope works end to end, with a test for each of its acceptance criteria, ready to demo at your presentation. The folders mirror your architecture diagram, and `prototype/README.md` has run commands that work from a clean clone ([CI gate](https://github.com/kyoungshin/CPSC490/blob/main/.github/workflows/ci.yml)).

4. **Your proposal converts to Word.** You submit the Preview and the Final as Word files, so I convert each group's `proposal/proposal.md` with pandoc and the course converter, using the one command in [README §3](https://github.com/kyoungshin/CPSC490#3-the-proposal-proposalproposalmd). The converter (`proposal/to-word.lua` in the course repo) pulls every GitHub issue link out of the text and lists it in *Appendix A. Issue References*, as tables grouped by type. In the text, each link becomes a small citation such as `[task:#23]` that jumps to its row. To fill in the Title column, first export your issue titles with `gh issue list --state all --limit 1000 --json number,title > proposal/issues.json`. A reference only moves to the appendix if it's written as a link: `[task:#23](https://github.com/OWNER/REPO/issues/23)`. The Word export check at the top of this page lists what comes out wrong for your group.

As before, it only counts once it's **merged into `develop` or `main`**. Work left in a branch or an open pull request doesn't count yet.

## Class at a glance

✅ done · ⚠️ partial · ❌ not there yet. **Pages so far** are Word pages: I convert your `proposal.md` on the branch named in your card with the course converter, and Word counts the pages; the cover page and the Appendix are not counted. At the Final (Dec 20), every group needs more than 45 pages in §0–§4, and §5–§8 can be written in 5–6 pages. The §0–§4 column carries a ✅ once it passes 45.

| Group | Sprint 4 ends | 1. PRs ↔ issues ↔ proposal | 2. Paper §0–§8 | §0–§4 pages so far (target 45+) | §5–§8 pages so far (5–6) | §0–§8 pages so far (target 50+) | 3. Prototype complete | 4. Word export | Ready to present |
|---|---|---|---|---|---|---|---|---|---|
| [G01](#g01) BGAF | Mon Nov 30 | ⚠️ | ✅ | ✅ 51 | 7 | ✅ 58 | ⚠️ | ⚠️ | ⚠️ |
| [G02](#g02) Linux Larpers | Mon Nov 30 | ⚠️ | ⚠️ | 23 | 8 | 31 | ⚠️ | ✅ | ❌ |
| [G03](#g03) California | Mon Nov 30 | ⚠️ | ⚠️ | 30 | 5 | 35 | ⚠️ | ⚠️ | ❌ |
| [G04](#g04) Epic Engineers | Mon Nov 30 | ✅ | ⚠️ | ✅ 79 | 7 | ✅ 86 | ⚠️ | ✅ | ⚠️ |
| [G05](#g05) Fighting Mongooses | Mon Nov 30 | ⚠️ | ⚠️ | 41 | 6 | 47 | ⚠️ | ✅ | ❌ |
| [G06](#g06) GapWise | Mon Dec 7 | ⚠️ | ⚠️ | 29 | 13 | 42 | ⚠️ | ✅ | ⚠️ |
| [G07](#g07) Mighty Morphins | Mon Dec 7 | ⚠️ | ⚠️ | ✅ 72 | 7 | ✅ 79 | ⚠️ | ✅ | ⚠️ |
| [G08](#g08) Crime Busters | Mon Dec 7 | ⚠️ | ⚠️ | 22 | 7 | 29 | ⚠️ | ✅ | ⚠️ |
| [G09](#g09) Sigma Squad | Mon Dec 7 | ⚠️ | ⚠️ | 38 | 6 | 44 | ⚠️ | ✅ | ⚠️ |
| [G10](#g10) Team Jiddak | Mon Dec 7 | ⚠️ | ⚠️ | 42 | 17 | ✅ 59 | ✅ | ✅ | ⚠️ |
| [G11](#g11) 5 Guys | Wed Dec 2 | ⚠️ | ⚠️ | 25 | 3 | 28 | ⚠️ | ⚠️ | ⚠️ |
| [G12](#g12) ACJMM | Wed Dec 2 | ⚠️ | ⚠️ | 43 | 8 | ✅ 51 | ⚠️ | ✅ | ⚠️ |
| [G13](#g13) BYKX | Wed Dec 2 | ⚠️ | ⚠️ | 15 | 2 | 17 | ⚠️ | ⚠️ | ❌ |
| [G14](#g14) G14 | Wed Dec 2 | ⚠️ | ✅ | 27 | 4 | 31 | ⚠️ | ✅ | ⚠️ |
| [G15](#g15) HIBBI-01 | Wed Dec 2 | ⚠️ | ⚠️ | 30 | 1 | 31 | ⚠️ | ✅ | ❌ |
| [G16](#g16) G16 | Wed Dec 9 | ⚠️ | ✅ | 39 | 8 | 47 | ⚠️ | ✅ | ⚠️ |
| [G17](#g17) G17 | Wed Dec 9 | ⚠️ | ⚠️ | 34 | 2 | 36 | ⚠️ | ⚠️ | ❌ |
| [G18](#g18) G18 | Wed Dec 9 | ⚠️ | ⚠️ | 13 | 7 | 20 | ⚠️ | ⚠️ | ⚠️ |
| [G19](#g19) G19 | Wed Dec 9 | ⚠️ | ⚠️ | 45 | 3 | 48 | ⚠️ | ⚠️ | ❌ |
| [G20](#g20) G20 | Wed Dec 9 | ⚠️ | ⚠️ | ✅ 73 | 3 | ✅ 76 | ⚠️ | ⚠️ | ⚠️ |

- **Rule 1 met:** 1 of 20 (G04).
- **Epic or story links outside §2:** 8 of 20 (G03 5, G05 5, G06 6, G08 4, G10 4, G11 2, G18 15, G19 7). Epics and stories are cited in §2 only. Each card lists them.
- **Issues under no story that carry no `sp:`:** 16 of 20 (G02 12, G03 18, G04 1, G05 16, G06 3, G07 11, G08 14, G10 4, G12 11, G13 35, G14 8, G15 6, G17 3, G18 5, G19 6, G20 1). An issue can stand without a story, but then it carries its own points. Each card lists them.
- **Issues under no epic that `proposal.md` doesn't link anywhere:** 15 of 20 (G01 1, G03 21, G04 1, G05 7, G07 1, G08 2, G09 13, G11 7, G12 5, G13 7, G14 1, G15 3, G18 10, G19 3, G20 1). Each card lists them.
- **Whole paper §0–§8 complete:** 3 of 20 (G01, G14, G16).
- **Past 45 pages in §0–§4:** 4 of 20 (G01, G04, G07, G20).
- **Past 50 pages in §0–§8, without the Appendix:** 6 of 20 (G01, G04, G07, G10, G12, G20).
- **Template text 〈…〉 still in the paper:** 4 of 20 (G03, G11, G17, G19).
- **Prototype complete, working and tested:** 1 of 20 (G10).
- **Ready to present both today:** 0 of 20 (none).

**What changed since the last edition:**

- **The page counts are now real Word pages.** Until Dec 10 the figures were an estimate from the word count (words ÷ 500), and it read low. From this edition I convert each paper to Word and count its pages, without the cover page and the Appendix. So the page numbers went up for every group without the papers changing. The bars are the same: more than 45 pages in §0–§4 and more than 50 in all.
- **Ten repositories changed since Dec 10** (G01, G02, G03, G09, G10, G12, G15, G16, G17, G20); their cards were re-read against today's `main` and `develop`. The other ten keep their Dec 10 cards.
- **Where the class stands today (Wed Dec 16):** all four sprints and every presentation are over. The one thing still due is the Final paper, Sun Dec 20. The to-do lists are for the Final paper and for leaving the prototype working in the repository.
- **No overall mark moved in this edition.** Section marks moved for two groups. G03 on `develop`: §4 Design is done, §4 Implementation is started, and §6 Timeline is done (PR #99). G10 on `main`: §1.1 Related Work, §4 Specs, §4 Design, §4 Implementation and §5 Outcomes are done.
- **Released to `main`:** G10 released `develop` to `main` (PR #115) and then proofread the paper there; `main` is green and now holds its fuller paper, with every issue linked from `proposal.md` (PR #120). G02 merged PR #133, so `main` carries §3–§7 and the prototype; two later PRs (#156, #157) are on `develop` only.
- **Merged since Dec 10:** G01 merged order book replay with its tests (PRs #449, #452, #454). G03 merged six PRs into `develop` (#99, #104, #108, #109, #112, #114). G16 merged result charts, two design diagrams and dashboard screenshots into `develop` (#158, #159, #160); the paper doesn't use them yet. G20 merged game over and maze expansion into `develop` (#110).
- **Open, not merged yet, so it does not count yet:** G03 (#106, and #116 with the §7 AI disclosure), G05 (#62 and #72), G09 (#138, #142, #143, #145, #156 and #157), G11 (#111), G12 (#194), G13 (#155), G17 (#80, changes to `proposal.md` opened Dec 16). Merge them before Dec 20 if the Final paper should include them.
- **`develop` not released to `main`:** G03, G04, G05, G08, G09, G12, G13, G15, G16 (six commits ahead again), G18, G19 and G20, and G02 for its last two PRs. The Nov 19 rule is a release from `develop` to `main` at the end of the sprint: do it before the Final paper.
- **New issues to link:** G01 #453; G03 #105, #107, #110, #111, #113 and #115; G09 #146–#155 (its open PR #156 links them); G12 #195 (no `sp:` either); G15 #119; G16 #155–#157 (no Sprint milestone either).
- **CI:** G01 and G10 are green on `main` again. G02 turned red on `main` at the Repository harness job after its release (its Prototype job is green, and `develop` is green). G05 is still red on `main`, and G06 on both branches, at the same job.
- **Word export:** G10 now has the current converter and a filled-in cover page, and G03 cleared the template text in §6. Sixteen groups have the current converter and sixteen have no 〈…〉 left. The table at the top of this page has today's result for every group.

<a name="groups" id="groups"></a>

## Your group

Each card covers the three rules and the Word export, using the best of `main` and `develop` (the branch is named), and ends with a numbered to-do list in the order to do it.

<a name="g01" id="g01"></a>

### G01 · BGAF: Hyperliquid order book reconstruction and backtesting (SNX-4)

*Pipeline that rebuilds Hyperliquid order books from SNX-4 data, validates them, and backtests strategies behind a gate.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/LeDuy23/CPSC490-G01-BGAF)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 58): more than 45 pages in §0–§4 (now 51) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**From my Nov 27 email:** Every section is complete and drafted. Please trim the paper down by many pages, by consolidating and de-duplicating, to something like 50 pages.

**Start here:** Link #453 from the proposal and remove the double-counted `sp:` on #89 or #118; those are the only chain gaps left.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 14 of 15 stories have child issues (#58 is dropped and has none); 251 of 252 issues linked from the proposal. New sub-task #453 (created Dec 13) is not linked from the proposal; #441, #444, #446, #448 and #450 now are; Closed Sprint 2 task #89 carries `sp: 1`, so its child #118 (`sp: 1`) is double counted; PR #438 (README name fix, merged) has no `Closes #N`; PRs #449, #452 and #454 do; Old PRs without `Closes #N` (#126, #57, #38, #37, #29) and three early direct commits on main. |
| 2. Paper §0–§8 (`main`, 51 of 45+ pages in §0–§4, 7 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: The §2 objective status table, the §6 hours table and the §5 deliverables table sit beside real prose; they do not replace it. |
| 3. Prototype complete | ⚠️ partial | DuckDB storage, cleaning, `replay.py` (one market's book from an L4 snapshot), `gate.py`, report metrics, look-ahead refusal, L2 snapshot loader; front end shows L1-L4 views, depth chart, replay and backtest tabs on synthetic data. Not built or not tested yet: Validation match rate (#25), a book rebuilt and run on real data, strategies and results (#28) moved to CPSC 491; front end runs on fixtures only. CI: Latest main run 12/12 23:05 PST green: Repository harness and Prototype job (Python install and pytest) passed. The front end has its own `frontend.yml`, not in my data. Tests: 174 Python tests per §5 (storage, cleaning, replay, gate, report, backtest); front-end `*.test.ts(x)` for book, depth, filters, replay, workspace, and new `dataContract.test.ts` for fixtures. |
| 4. Word export (`main`) | ⚠️ partial | 381 issue citation(s) become small in-text tags; 251 issue(s) fill 6 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ⚠️ partial | Whole paper §0–§8 is on `main` and main CI is green, but the prototype runs on synthetic data, with no validation match rate and no book rebuilt from real data. |

**Issues outside your epics, not linked yet:** 94 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #453. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** PR #427 (rewrites of the AI-flagged passages) is merged; §4 storage and test claims now match the code (#431, #433); PR #449 merged: §5 now says the replay of one market's book from an L4 snapshot is built and the validation match rate is not; README and code agree; PR #454 (#453) credits the team's rewrites in §7 and Appendix VI; §7 is split into labeled parts with fractions per artifact; The paper is long: check the Word export for §0–§4 stays above the 45-page bar and consolidate repeated passages if it grows; §5–§8 are at the length I set; do not add more there.

**Merge first** (it doesn't count until it's in `develop` or `main`): Branch 271 and branch `272-readme-demo`: one commit each not in `main`; merge or delete.

**To do in Sprint 4:**

1. Link #453 from the proposal and put `Closes #N` in every PR from now on, for the Final paper (Sun Dec 20).
2. Remove `sp:` from #89 or #118 so the points are counted once, for the Final paper (Sun Dec 20).
3. Confirm `frontend.yml` is green on `main` and keep `main` green; the prototype must still run from a fresh clone on the day you submit.
4. Merge or delete the two unmerged branches (271 and `272-readme-demo`) so `main` is the one version of the repository.
5. If you change the prototype before Dec 20, update `prototype/README.md` and §5 in the same PR so they say what the code does.
6. Recheck the Word export for the Final (Sun Dec 20): §0–§4 above 45 pages, §5–§8 about 5–6 pages; fix text in `proposal.md`, not in Word.

[↑ Back to all groups](#groups)

<a name="g02" id="g02"></a>

### G02 · Linux Larpers: Distributed signal capture for multi-node analysis

*ESP32 nodes capture Wi-Fi and Bluetooth metadata, stored and shown on a dashboard to identify recording devices.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/eliThomass/CPSC490-G02-Linux-Larpers)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 31): more than 45 pages in §0–§4 (now 23, about 23 to go) and 5–6 pages for §5–§8 (now 8); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Open the red `main` CI run of 12/15 (step 'Run gates') and fix it, then merge `develop` into `main`.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 6 of 15 stories have child issues (#16, #45, #46, #48, #49, #57); 9 stories (#51-#55, #58-#61) have none. Nine of 15 user stories have no child issues; break each into feature, task, sub-task on the board; Eight tasks #148-#155 (created Dec 10) hang straight under epic #20, carry `sp:` and are not linked in the proposal; #149-#154 have no assignee; 22 tasks carry `sp:` under a story (double counting): #118, #95, #92, #91, #86, #84 ; Child issues #17, #18 and #139 have no assignee; six meeting issues (#101, #80, #79, #72, #70, #6) have no type label; [task:#6], [task:#17] and [task:#18] use the wrong type for the issue; PRs #3, #4, #5, #14 lack `Closes #N`; one early direct commit on `main` and `develop`; every Sprint 4 PR has one. |
| 2. Paper §0–§8 (`develop`, 23 of 45+ pages in §0–§4, 8 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ⚠️ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 'Specification and design documents' is a table beside two summary paragraphs; §2 uses bullets with refs; §4 Planned activities is prose. |
| 3. Prototype complete | ⚠️ partial | FastAPI `/health`, `/observations`, scanners and sessions, `GET /devices` on PostgreSQL via Compose; Angular device list page (#140); ESP32 `main.cpp` is a skeleton with no capture. Not built or not tested yet: Wi-Fi and Bluetooth capture (1.1, 1.2), identification, location, real-time updates (Goal 3); no ESP32 observation reaches the dashboard. CI: Develop run 12/15 11:38 PST green: Prototype job ran Python install and pytest on the backend. Main run 11:28 PST: Prototype job green but Repository harness failed at 'Run gates'. Angular and ESP32 are not built in CI. Tests: Backend `test_main`, `test_observations`, `test_observation_model`, `test_restart`, `test_scanners_sessions`, `test_devices`; Angular `device-list.spec.ts` and `app.spec.ts` are not run in CI. |
| 4. Word export (`develop`) | ✅ done | 118 issue citation(s) become small in-text tags; 82 issue(s) fill 5 table(s) in Appendix A. |
| Ready to present | ❌ not ready | The paper is on both branches but has no Implementation subsection and a short §0–§4; the prototype shows API storage and a device list, with no capture on hardware. |

**Issues under no story, without points:** 12: #25, #75, #99, #101, #104, #105, #117, #119, #130, #132, #136, #145. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** §0–§4 is far from the 45-page Final bar; grow §4 specs and design summaries, §1.2 and §3; §4 has no Implementation subsection; the built backend, tables and dashboard are told in the Sprint 2 to 4 paragraphs of Planned activities. Add one; §1.2 is bullets and a table; write each problem as a full paragraph with the evidence for it; §7 names tools, tasks and verification per artifact (PRs #137, #156) but gives no fractions; add roughly how much of each was AI-assisted (#153); PR #133 merged, so `main` now holds §3-§7; PRs #156 and #157 (rewrites, writing fixes) are on `develop` only.

**Merge first** (it doesn't count until it's in `develop` or `main`): Branch develop: PRs #156 and #157 (AI-draft rewrites, writing fixes) are not in `main`; merge into `main` once CI is green.

**To do in Sprint 4:**

1. Open the red `main` run of 12/15 (11:28 PST, step 'Run gates'), fix it, and keep CI green on both branches for the Final paper (Sun Dec 20).
2. Merge `develop` into `main` so the rewrites in #156 and #157 are on `main` with the paper and the working prototype, for the Final paper (Sun Dec 20).
3. Write a §4 Implementation subsection from `prototype/backend`, the PostgreSQL tables, the dashboard page and the firmware skeleton, ending each paragraph with task refs.
4. Grow §0–§4 toward 45 pages: expand §1.2 and each epic's spec summary (scope, functional and non-functional requirements, open questions) in prose.
5. Get one ESP32 observation onto the dashboard through the API, with a test per acceptance criterion, and add a CI job for `prototype/dashboard`.
6. Create child issues for stories #51-#55 and #58-#61, remove `sp:` from the 22 tasks, assign #17, #18, #139 and #149-#154, and move #148-#155 under a story, for the Final paper (Sun Dec 20).
7. Add §7 fractions per artifact (#153) and link #148-#155 in §4, for the Final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g03" id="g03"></a>

### G03 · California: Three AIs and Literate Programming

*Transcribe a handwritten equation, generate code and a training dataset, and train a model in a notebook.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/eccortes4/CPSC490-G03-California)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 35): more than 45 pages in §0–§4 (now 30, about 16 to go) and 5–6 pages for §5–§8 (now 5); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §7 and merge PR #116, then delete the template text left in §4, §1.2, §6 and §8, for the Final paper (Sun Dec 20).

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 5 of 13 stories have child issues; 8 stories (#30, #31, #33, #35, #36, #37, #45, #47) have none. Eight of 13 user stories have no child issues; break each into feature, task, sub-task on the board; Issues created since Sprint 2 are not in the proposal (#115, #113, #111, #110, #107, #105, #103 ...); 23 issues carry no type label; 20 lack `sp:` or a Sprint milestone; Open #105, #110, #111, #113, #115 have no assignee; #115, #89, #85, #75, #68 and story #45 have no Sprint milestone; #107 and #65 sit under epic #28; Five story refs (#34, #35, #36, #48) are cited in §4; story refs belong in §2 only. Six refs in §2 are bare; `[task:#50]` points at story #50; PRs #81 and #77 lack `Closes #N`; one direct commit on main and develop; PRs #106 and #116 are open on develop. |
| 2. Paper §0–§8 (`develop`, 30 of 45+ pages in §0–§4, 5 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ⚠️ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in §1, §4, §7, §8 (4). Link tables in place of prose: §2 is a bullet list with refs; §4 'Specification and design documents' and 'Planned activities' (8 task rows, no prose) are tables, not prose. |
| 3. Prototype complete | ⚠️ partial | Transcriber with recognizer and verifier, dataset generation, SQLite storage (#101), dataset viewer notebook (#92), PyTorch training, plotting, and a pipeline notebook. Not built or not tested yet: Code generation and round-trip check (no objective yet), raw human text (#86), workbook output (Goal 4); #87 and #84 open (PR #106). CI: Develop run 12/16 10:12 PST green: harness and Prototype job ran Python install and pytest on team code. Main run 10/27 is older and green. Tests: `tests/` has transcriber, recognize, verifier, pipeline, train, plot_equation and database tests; none for dataset generate or display. |
| 4. Word export (`develop`) | ⚠️ partial | 43 issue citation(s) become small in-text tags; 33 issue(s) fill 3 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo; 4 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | §7 is still template and §4, §1.2 and §8 hold template text; the prototype runs the transcriber, dataset, database and training, but Goal 4 and code generation are missing. |

**Epic and story links outside §2:** 5 on `develop`: `[story:#36]` in §4, `[story:#35]` in §4, `[story:#34]` in §4, `[story:#48]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 18: #1, #20, #24, #42, #53, #68, #75, #85, #89, #102, #103, #107, #2, #39, #55, #60, #65, #97. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 23 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 21 of them aren't linked anywhere yet: #42, #53, #68, #71, #75, #85, #89, #91, #94, #100, #102, #105, #110, #111, #113, #115, #39, #41, #55, #60, and more. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4 now has long prose on the transcriber, verifier, data set, database and plotting (PRs #104, #108, #112, #114), but opens with the template prompt and a 〈…〉 line; delete them; §4 Environment lists install steps only; add why Jupyter, Python, SQLite and Mathpix were chosen. Planned activities is a table; write it as prose ending in refs; Implementation: describe model training as built and put plotting in past tense; name the notebook layout. Specs: summarize each spec's scope, FRs, NFRs and criteria; §5 and §6 are real prose now (#95, #99); remove the prompt quote at the top of §6, fix the raw heading text, and state what the plan assumes; §7 is still the unfilled template (PR #116 is open); §1.2 is a two-row table with a 〈…〉 placeholder; §8 ends with a template 〈…〉 prompt.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #116 (open, develop): team AI use disclosure for §7; write the fractions, remove template text, then merge; PR #106 (open, develop): database creation, `database_stored.py` and tests, closes #67; Branch develop: transcriber, training, database, notebooks, specs, §4-§6; merge into main, which has none of it; Branches docs/ai-disclosure (PR #116), docs/sprint-3-review and feature/34-database-creation (PR #106): commits not in develop.

**To do in Sprint 4:**

1. Write §7 (tools, tasks, fraction of each artifact, how you verified it) in `proposal.md` and merge #116, for the Final paper (Sun Dec 20).
2. Delete the template prompt and 〈…〉 line at the top of §4, the prompt quote in §6 and the 〈…〉 note at the end of §8; fill the §1.2 table and write a paragraph per problem.
3. Rewrite §4 Planned activities as prose ending in refs, add the reason for each tool to Environment, and describe training and plotting as built; link #105, #107, #110, #111, #113, #115.
4. Grow §0–§4 toward 45 pages: summarize the three specs and `docs/design/architecture.md` with scope, FRs, NFRs and criteria, and expand §1 and §1.2.
5. Delete the `login.py` template text at the end of `prototype/README.md`, add tests for dataset generate and display, merge #106, then merge develop into main with CI green.
6. Create child issues for the eight stories without breakdown, each with one assignee and a Sprint milestone; assign #105, #110, #111, #113, #115 and type every issue.
7. Move the story refs cited in §4 (#34, #35, #36, #48) to §2 and cite their tasks in §4 instead, for the Final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g04" id="g04"></a>

### G04 · Epic Engineers: Polymarket PNL and trader profitability analytics

*Compute profit and loss per Polymarket wallet from SonarX Polygon data, rank traders, and show them on a dashboard.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/Bryancostco/CPSC490-G04-EpicEngineers)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 86): more than 45 pages in §0–§4 (now 79) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge develop into main; the finished paper and the demo dataset are only on develop today.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ✅ done | 12 of 12 stories have child issues (feature, task, sub-task); 114 issues in total. Task #191 (leaderboard criteria) is still not linked from the proposal and has no `sp:`; Branch `55-pnl-calculation-spec` has 3 commits not in develop; merge or delete it; PR #4 (Sprint 1 team README) has no `Closes #N`; every Sprint 4 PR has one, and there are no direct commits on main or develop. |
| 2. Paper §0–§8 (`develop`, 79 of 45+ pages in §0–§4, 7 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §1.1 and §1.2 each hold a table beside prose paragraphs; the §6 table carries hours with assumptions in prose around it. None stands in for prose. |
| 3. Prototype complete | ⚠️ partial | Pipeline from extract to FIFO PNL, ROI and PNL ranking, win rate and behavior metrics, SQLite results; FastAPI rankings API; leaderboard and wallet pages on a 151-wallet synthetic dataset. Not built or not tested yet: No run on live SonarX rows (credentials pending); validation against 25 wallets (1.4), top-100 comparison (2.3) and the 3-second load check not done. CI: Develop run 11/29 22:48 PST green: Prototype job ran Python install and pytest on team code; main run 11/9 is older. Live-Snowflake integration test is skipped without credentials. Tests: Unit test files under `tests/unit/`: positions, PNL, rankings, metrics, extract, API, leaderboard, wallet lookup, pipeline, demo dataset and its pages; integration smoke test skipped. |
| 4. Word export (`develop`) | ✅ done | 141 issue citation(s) become small in-text tags; 115 issue(s) fill 6 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The paper is complete on develop except template quote blocks, and the prototype runs on demo data, not live SonarX data; main still holds the older code and paper. |

**Issues under no story, without points:** 1: #191. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 22 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #191. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5, §6 and §7 still carry the template's quote-block guidance; delete it before the Word export; §5 now covers the leaderboard, wallet lookup, SQLite store and synthetic demo dataset, and how to run them (#202); keep it in step with the code; §7 fractions were measured on Nov 7; re-measure after the Sprint 4 code; The finished paper is on develop only; main still holds the template §5-§7 because develop was not merged at the end of Sprint 4; §0–§4 is about 22,000 words, enough for the 45-page bar; §5–§8 need no more length.

**Merge first** (it doesn't count until it's in `develop` or `main`): Branch develop: all Sprint 4 paper and prototype work; merge into main; Branch 55-pnl-calculation-spec: 3 commits not in develop; merge or delete.

**To do in Sprint 4:**

1. Merge develop into main so main CI runs the finished code and paper, and leave `prototype/` working in the repository for the Final (Sun Dec 20).
2. Delete the template quote blocks in §5-§7 of `proposal.md` and re-measure the §7 AI fractions after the Sprint 4 code.
3. Link #191 in §4 and give it `sp:`; delete the stale branch `55-pnl-calculation-spec`.
4. Get SonarX credentials, run `python src/app/run_pipeline.py` on real rows and show one wallet's PNL; otherwise say plainly in §5 that the demo uses fixtures.
5. Add a test or measurement for the 3-second page load and a test per acceptance criterion of the Goal 3 specification.
6. Address the Preview feedback in `proposal.md` only; do not fix the Word file by hand.

[↑ Back to all groups](#groups)

<a name="g05" id="g05"></a>

### G05 · Fighting Mongooses: WILS, whale identification and location system

*Detect whale calls with an AI model and locate them from hydrophone recordings.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 47): more than 45 pages in §0–§4 (now 41, about 5 to go) and 5–6 pages for §5–§8 (now 6); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Delete the template quote blocks and front-matter 〈…〉 from `proposal.md`, then merge develop into main so main CI runs the finished work.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 3 of 14 stories have child issues; #10-#13, #16, #18 and the new Goal 3 stories #96-#100 have none. Eleven of 14 user stories have no child issues; break each into feature, task, sub-task; Tasks #101 and #102 hang directly under epic #95, and seven older tasks under epics #8 and #14, instead of under a story; `sp: 3` on #50 sits under story #15 (double counting); epic and story refs sit in §4 (5 refs outside §2); 16 standalone tasks carry no `sp:`; #92, #91, #86, #81, #73, #69, #47, #23 are not linked; open #67, #56 have no assignee; PRs #72 and #62 are open on develop; two direct commits on develop; every merged PR has `Closes #N`. |
| 2. Paper §0–§8 (`develop`, 41 of 45+ pages in §0–§4, 6 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ⚠️ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4 Planned activities is a long issue-link table, but a prose paragraph and per-goal CPSC 491 plans sit beside it; the §4 document index is a table. |
| 3. Prototype complete | ⚠️ partial | Locator: TDOA direction and distance, 20-scenario and 288-case sweep checks, interactive demo, call saving; detector train and detect scripts; Postgres schema and seed in `db/init/`. Not built or not tested yet: Detector is untested and not tied to the locator; the database holds no data and nothing connects to it; no recording-to-location run; boat-noise story #12 and #11 open. CI: Develop run 11/29 22:08 PST green: harness and Prototype job ran Python install and pytest on team code. Main run 11/8 16:01 PST is red on the harness `Run gates` step. Tests: `tests/` test_tdoa, test_locate, test_save_call, test_speed_of_sound, test_scenarios (49 tests per §5); `ai-detector/` scripts and `db/init/` untested. |
| 4. Word export (`develop`) | ✅ done | 74 issue citation(s) become small in-text tags; 59 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ❌ not ready | §4 is now substantial, but template blocks remain, §5 and §6 omit the detector, and the detector, database and locator are not connected; main holds none of it. |

**Epic and story links outside §2:** 5 on `develop`: `[epic:#8]` in §4, `[story:#10]` in §4, `[story:#11]` in §4, `[story:#12]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 16: #57, #61, #66, #67, #68, #71, #84, #87, #23, #47, #58, #63, #69, #70, #81, #86. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 26 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #23, #47, #69, #81, #86, #91, #92. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §0–§4 is about 14,800 words, close to but under the 45-page Final bar; the detector section lacks a diagram; Template quote blocks and the front-matter 〈bracket〉 guidance remain in §4 and §6; delete every one; §4 has 7 captioned figures for the locator and database; add a system architecture diagram and a detector diagram, each with prose; §5's first paragraph says the prototype runs end to end, but §5 and §4 say the detector is not connected; §5 and §6 omit the detector's tasks and hours; §8 skips [3] and [4]; number sources in order of first citation. §7 gives no fractions for one member.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #72 (open, develop): fills proposal §4, branch `fill-section-4-proposal.md`, 4 commits; PR #62 (open, develop): remerge main into develop (schema and ER diagram); Branch develop: §3-§7, three goal sections, tests, database schema; merge into main, where CI is red; Branch task/81-fill-abstract: 4 commits not in develop; merge or delete.

**To do in Sprint 4:**

1. Delete every template quote block and front-matter 〈…〉 in `proposal.md`, then merge develop into main and fix the harness `Run gates` failure, for the Final (Sun Dec 20).
2. Add a system architecture diagram and a detector diagram to §4, each with a caption and prose; extend §5 and §6 with the detector's tasks, hours and assumptions.
3. Correct §5's first paragraph to match the prototype, add rough fractions for every member in §7, and renumber §8 so [3] and [4] are not skipped.
4. Remove the `python login.py` line from `prototype/README.md`, add detector and database tests, and connect detector output to the locator and the database.
5. Create child issues under stories #10-#13, #16, #18, #96-#100; move #101 and #102 under a story; remove `sp:` from #50; link the eight unlinked tasks.
6. Merge or close PRs #72 and #62, and make every text fix in `proposal.md`, not in the Word file.

[↑ Back to all groups](#groups)

<a name="g06" id="g06"></a>

### G06 · GapWise: LLM study assistant with adaptive weak-spot tracking

*Turns a student's notes into practice questions and tracks per-concept mastery and forgetting to target weak spots.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/Joshbolus/CPSC490-G06-GapWise)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 42): more than 45 pages in §0–§4 (now 29, about 17 to go) and 5–6 pages for §5–§8 (now 13); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Fix the red Repository harness job on `develop` and `main`, then wire the mastery tracker, selector and grader into the demo so the adaptive loop runs end to end.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 9 of 17 stories have child issues; #14, #18, #19, #21, #29, #31 have none (#5, #6 are old closed leftovers). Feature PRs close stories directly (#39 for #21, #53 for #18, #54 for #19, #56 for #29); no feature, task or sub-task between; Seven issues created since Oct 20 are not linked in the proposal: #43, #49, #51, #58, #60, #83, #93; Six epic refs (`[epic:#13]`, `#20`, `#27`, each twice) sit in §1.2; epics and stories belong in §2 only; §4 Planned activities uses bare `#10`, `#36`, `#41` instead of typed refs; tasks #81 and #93 have no assignee; Stories #5, #6 have no assignee and #5, #6, #48 no `sp:`; Sprint 3 stories #24, #26, #48 are still open past due; PR #91 was merged straight into `main` while `develop` exists; keep the two streams apart. |
| 2. Paper §0–§8 (`develop`, 29 of 45+ pages in §0–§4, 13 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Planned activities is now a 22-row table (most rows Done, three bare refs) with no prose; the §4 Implementation status table sits beside its prose. |
| 3. Prototype complete | ⚠️ partial | `run_demo.py` takes a notes file through document processing, concept extraction and question generation (template mode, no API key); `app.py` serves a Flask homepage. Not built or not tested yet: Flask pages beyond the homepage, accounts, SQLite storage, mastery/selector/grader in the demo, live LLM mode, reminders UI, #31 user study, response-time check. CI: Latest develop and main (Dec 7 PST) runs are red: the Repository harness job fails at its gates step. The Prototype job is green and ran Install and test (Python) on team tests. Tests: 13 team pytest files on develop (adds `test_app.py`: processor, concepts, questions, selector, mastery, forgetting, grader, override, summary, timer, calendar, demo); JS flashcards test not in CI. |
| 4. Word export (`develop`) | ✅ done | 44 issue citation(s) become small in-text tags; 35 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The paper is drafted in full and a command-line demo plus a Flask homepage run on main, but Planned activities is a table, the CI harness job is red, and SQLite and the adaptive loop are not built. |

**Epic and story links outside §2:** 6 on `develop`: `[epic:#13]` in §1, `[epic:#20]` in §1, `[epic:#27]` in §1. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 3: #48, #5, #6. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** §4 Planned activities: replace the 22-row table with paragraphs on the remaining work, each ending in typed refs, and give `#10`, `#36`, `#41` typed refs; §7: the last table row still says three teammates' own work and Figures 1 and 2 are "being confirmed"; finish it with tool, share and verification; §4 specs: the three milestone specs give requirements and targets but no per-epic non-functional requirements, acceptance criteria or open questions; add them for Goals 1 to 3; §0-§4 is about 9,200 words, short of the Final bar (more than 45 pages in §0-§4); grow §4 specs, design and implementation prose, mostly §4; §5 and §6 together run about 3,100 words, enough for the 5-6 pages asked for §5-§8; do not add length there, put new pages in §4.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #94 (merged): develop released to main; fill the PR template body next time; 18 unmerged branches (86-proposal-expansion, 82-proposal-section-1-and-3, 73-fill-proposal-5-6-7, feature/25-flashcard-system and more): merge or delete.

**To do in Sprint 4:**

1. Replace the §4 Planned activities table with paragraphs on the remaining work, each ending in typed refs, for the Final paper (Sun Dec 20).
2. Finish the last §7 row (teammates' work, Figures 1 and 2 "being confirmed") with tool, share and verification, for the Final paper (Sun Dec 20).
3. Grow §4 toward the Final bar of more than 45 pages in §0-§4: acceptance criteria and open questions per epic spec, more design and implementation prose, for the Final paper (Sun Dec 20).
4. Fix the red Repository harness job (gates step) on `develop` and `main`, and keep env files out of git, for the Final paper (Sun Dec 20).
5. Wire `mastery_tracker`, `question_selector` and `grader` into `run_demo.py` and the Flask app, with a test per acceptance criterion, and update `prototype/README.md`, for the Final paper (Sun Dec 20).
6. Move the six epic refs out of §1.2, link #43, #49, #51, #58, #60, #83, #93 in §4, assign #81 and #93, and add `sp:` to story #48, for the Final paper (Sun Dec 20).
7. Create child issues under stories #14, #18, #19, #21, #29, #31, each with one assignee and a Sprint milestone, and merge or delete the 18 stale branches, for the Final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g07" id="g07"></a>

### G07 · Mighty Morphins: Online Material Database (EL-1)

*Extracts material data from vendor certificates and test reports, stores it after human review, and supports analysis.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/CPSC490-Team-Proj/CPSC490-G07-MightyMorphin)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 79): more than 45 pages in §0–§4 (now 72) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Connect search and analysis to approved records so the prototype shows one real path from the new upload through validation to analysis.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 16 of 16 stories have child issues; all stories have an assignee and a Sprint milestone. 36 open features (#151-#167, #212-#234) have no assignee; `sp:` sits on #214, #217 and #224 under pointed parents #210, #199 and #214 (double counting); Bugs and a feature are cited as tasks: `[task:#63]`, `[task:#103]`, `[task:#134]`-`[task:#136]`, `[task:#43]`; Tasks #53, #54 and #178 are not linked now that the planned-activities table is gone; Standalone #28, #63, #67, #137-#139, #147-#149, #177, #178 have no `sp:`; #214 and #215 have no milestone; Fifteen early tasks (#5, #6, #37, #51-#55, #63 and others) hang straight under epics #1, #4, #45. |
| 2. Paper §0–§8 (`main`, 72 of 45+ pages in §0–§4, 7 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Specification and design documents is a 15-row document table beside the goal summaries; the 100-row planned-activities table is gone (replaced by prose and feature paragraphs). |
| 3. Prototype complete | ⚠️ partial | Five static screens on synthetic data plus a FastAPI/SQLite backend: PDF upload with local storage and job reference, validation (checks, approval, audit), material detail view, shared navigation. Not built or not tested yet: OCR/extraction, Snowflake, S3, sign-in; search and analysis not connected to approved records; processing queue simulated. CI: main 12/3 17:46 PST green; Prototype job ran Python install and pytest on team tests; Node tests skipped, so the JS tests are not in CI. Tests: `test_validation.py`, `test_uploads.py`, `test_material_detail.py`, `test_shared_navigation.py`, `test_source_references.py`; two node tests outside CI; course `test_login.py`. |
| 4. Word export (`main`) | ✅ done | 319 issue citation(s) become small in-text tags; 156 issue(s) fill 5 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Five screens, a real upload and validation backend can be shown and the paper is drafted in full, but extraction and storage are not built and template text remains. |

**Issues under no story, without points:** 11: #28, #63, #67, #137, #138, #139, #147, #148, #149, #177, #178. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 45 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #178. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 and §7 still open with the template's quote block (timeline prompt, AI-policy reminder); delete both, because template text keeps a section from ok; §7 ends by asking each member to review and correct the disclosure before submission; do that review and delete the sentence; §4 Environment still lists "React/Vue" and "tool not chosen" while the prototype is plain HTML with FastAPI; update the table and reasons to the choices made; §4 figures are numbered 1-4, 6.5, 5.1-5.5, 6.2-6.4 out of order; renumber in sequence. Page 2 has 197 words and page 4 has no implementation paragraph; page 1 now has one; §0-§4 is about 14,500 words; check the builder's page count against the 45-page Final bar and consolidate repeated passages rather than add length.

**Merge first** (it doesn't count until it's in `develop` or `main`): no open PRs; branches tasl/171-prototype-page-4-documentation (8 commits), feature/connected-workflow-mockup (4), task/134-update-goal-1-spec, task/172-link-proposal-reference: merge or delete.

**To do in Sprint 4:**

1. Delete the template quote blocks at the top of §6 and §7 and the member-review sentence at the end of §7, for the Final paper (Sun Dec 20).
2. Update the §4 Environment table to what the prototype uses, renumber the figures in order, and add the page 2 and page 4 implementation paragraphs, for the Final paper (Sun Dec 20).
3. Assign the 36 open features (#151-#167, #212-#234), remove `sp:` from #214, #217, #224, link #53, #54, #178, and give #214, #215 a Sprint 4 milestone.
4. Correct the six ref kinds (`[task:#63]`, `#103`, `#134`-`#136`, `[task:#43]`) and add `sp:` to #28, #63, #67, #137-#139, #147-#149, #177, #178.
5. Connect search and analysis to approved records and show one path from upload to analysis, with a test per acceptance criterion, for the Final paper (Sun Dec 20).
6. Replace `login.py`, `test_login.py` and the template text in `prototype/README.md`, and run the Node tests in CI, for the Final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g08" id="g08"></a>

### G08 · Crime Busters: interactive crime map and database

*Normalizes public Orange County crime-call data into SQLite and shows it on a filterable Leaflet map with area summaries.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/miketruong91/CPSC490-G08-Crime-Busters)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 29): more than 45 pages in §0–§4 (now 22, about 24 to go) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge the #29 filter branch and build filters #30-#31 and marker selection #27 with tests: they are the open stories that keep the prototype from being fully functional.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 8 stories have child tasks. Tasks #100 and #113 are not linked in the proposal; Standalone tasks #49, #62, #79, #80, #83, #89, #95, #97, #100 carry no `sp:`; Goal 1 text in §4 on develop cites `[epic:#3]`, `[story:#4]`, `[story:#5]` and `[story:#28]`; epics and stories belong in §2 only; Tasks #66, #68-#70 and #95 hang straight under epics #3 and #12; closed legacy #45-#47, #6, #7 have no Sprint milestone; #27 is open under past-due Sprint 3; Sprint 1 PRs #37, #39, #40 lack `Closes #N` (every later PR has one). |
| 2. Paper §0–§8 (`develop`, 22 of 45+ pages in §0–§4, 7 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: none; §4 is prose with typed refs at the end of each part; §6 uses one hours table per goal, which is fine. |
| 3. Prototype complete | ⚠️ partial | Flask and Leaflet map of 353 mapped records from three cities: city and type filters, grouped markers, popups, radius around a map center now shown on the map, frequency table and category bar chart. Not built or not tested yet: Filters #30-#31 and marker selection #27 still open; #29 is closed but its branch is unmerged; confirm the `chart_browser.js` check runs in CI. CI: develop 12/3 22:47 PST green; Prototype job ran Install and test (Python) on team tests; Node steps still skipped. main 11/17 19:49 PST green. Tests: Nine team pytest files (normalize, load_db, area_filter, crime_frequency, app routes, multi-city map, geocoding) plus `tests/chart_browser.js`. |
| 4. Word export (`develop`) | ✅ done | 68 issue citation(s) become small in-text tags; 53 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The Flask and Leaflet map with radius, summaries and a chart runs from a fresh clone with tests, but filter and marker stories are open and the paper still holds template text. |

**Epic and story links outside §2:** 4 on `develop`: `[epic:#3]` in §4, `[story:#4]` in §4, `[story:#5]` in §4, `[story:#28]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 14: #100, #6, #7, #45, #46, #47, #49, #62, #79, #80, #83, #89, #95, #97. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 18 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 2 of them aren't linked anywhere yet: #100, #113. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** The front matter still holds the template quote block ("Delete the quote blocks and every 〈bracket〉 before submitting"); delete it before the Word conversion; §4 Goal 3 requirements are 229 words against 2,025 for Goal 1; add requirements, non-functional requirements, acceptance criteria and open questions for Goal 3; §6 is now a CPSC 491 plan with hours, but Goal 1 and Goal 3 hours are "provisional until confirmed" and Goal 2 is for one contributor; confirm with all owners; §7 reports about 100% ChatGPT-drafted proposal prose; the prose must be your own writing, so rewrite it in your own words and state the real fraction; §0-§4 is about 7,200 words, far from the Final bar (more than 45 pages in §0-§4); grow §1, §3, §4 Goal 3 and the design prose.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop is ahead of main (#94-#115); release to main by PR is still pending; Branch feature/29-search-filter-controls (1 commit): search and filter controls, not in develop although #29 is closed; branches 83-update-prototype-readme, feature/word-to-lua (4 commits each) are not in develop; merge or delete.

**To do in Sprint 4:**

1. Delete the template quote block at the top of `proposal/proposal.md` and rewrite §7 with the true AI share in your own wording, for the Final paper (Sun Dec 20).
2. Bring §4 Goal 3 requirements (229 words) to Goal 1's depth, with acceptance criteria and open questions, and grow §0-§4 toward the Final bar, for the Final paper (Sun Dec 20).
3. Confirm the §6 hours and dates for Goals 1 and 3 with their owners and state who builds what, for the Final paper (Sun Dec 20).
4. Merge `feature/29-search-filter-controls`, build filters #30-#31 and marker selection #27 with a test per criterion, and confirm the chart check runs in CI, for the Final paper (Sun Dec 20).
5. Move `[epic:#3]`, `[story:#4]`, `[story:#5]`, `[story:#28]` out of §4, link #100 and #113, add `sp:` to the nine standalone tasks, and move #27 to Sprint 4, for the Final paper (Sun Dec 20).
6. Release `develop` to main by PR with `Closes #N`, and delete branches 83-update-prototype-readme and feature/word-to-lua, for the Final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g09" id="g09"></a>

### G09 · Sigma Squad: Vehicle Maintenance Logger

*A web app that records vehicle service history and recommends next service by mileage rules.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 44): more than 45 pages in §0–§4 (now 38, about 8 to go) and 5–6 pages for §5–§8 (now 6); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #142 and PR #143, then release develop to main so the finished prototype and paper are on the default branch.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 10 of 10 stories have child issues (#37 has #117, #118, both closed; #38 has #119, still open). Five task refs (`[task:#59]`, `[task:#49]` four times) remain in §3; work items belong in §4. PR #136 cleared the epic and story refs; `sp:` sits under pointed parents on #144, #137, #135, #129, #122, #120, #115, #112, #111, #101 and #57 (double counting); #137, #139, #141, #144 and the ten new tasks #146-#155 are not linked in the proposal; PRs #145 and #156 (both open) add the §4 rows; #59 hangs off epic #28, and #101, #112, #122 hang off task #49, not under a story; PRs #138, #142, #143, #145, #156 and #157 still have the template body; old draft PR #20 has no Closes line. |
| 2. Paper §0–§8 (`main`, 38 of 45+ pages in §0–§4, 6 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Planned activities is a 57-row issue-link table under a template paragraph (CI gate G8); the document table in Specification and design documents is an index only. |
| 3. Prototype complete | ⚠️ partial | Vehicle selection, service-record API and CRUD, manual entry and CSV import, dashboard with edit/delete, mileage window and Due Soon/Due Now/Overdue alerts, four status labels, five-scenario engine validation. Not built or not tested yet: Nickname editing #125 (PR #142 open); stories #36, #38 and #32 still open; README test order wrong on a fresh clone (#141, PR #143 open); develop not yet released to main. CI: develop 12/7 green: Repository harness and Prototype jobs passed, with Install and test for Node and Python executed. main 12/2 green but behind develop. Tests: Ten pytest files (APIs, label, engine, intervals, `test_dashboard_alerts.py`, `test_five_scenario_validation.py`), seven `tests/ui/*.test.js` page tests and `smoke_test.py`. |
| 4. Word export (`main`) | ✅ done | 232 issue citation(s) become small in-text tags; 68 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Develop has the paper and a green-CI prototype with alerts, mileage window and end-to-end tests, but §1.2 and Planned activities need prose, nickname editing is open and main is behind develop. |

**Issues outside your epics, not linked yet:** 33 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 13 of them aren't linked anywhere yet: #137, #141, #144, #146, #147, #148, #149, #150, #151, #152, #153, #154, #155. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §1.2 is a few short paragraphs (template line removed by PR #136); task #148 plans cited evidence, so expand P1 and P2 with the user's situation and consequences; §4 Planned activities and Specification and design documents still open with template sentences about CI gates G8 and G9; replace the table with prose on remaining work; §6 is a CPSC 491 plan but gives every objective a flat 10 hours and two sentences of assumptions; task #150 covers it, so estimate each objective and name the risks; §7 gives one overall AI figure (10%) and never mentions the prototype code or tests; add shares and verification for them; §0-§4 is still below the Final bar (more than 45 pages in §0-§4); PR #157 (open) adds §4 specs and Figures 3-5, so also add data-model and rejected-alternative prose.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #142 (open, develop): vehicle nickname editing on the dashboard (#125); fill its template body; PR #143 (open, develop): fixes the prototype README test order (#141); fill its template body; PR #138 (open, develop): Sprint 4 review skeleton `docs/sprint-reviews/sprint-4.md`; fill its template body; PR #145 (open, develop): §4 rows linking #137, #139, #141, #144; closes #144; PR #156 (open, develop): §4 rows linking #146-#154 through #155; fill its template body; PR #157 (open, develop): §4 specs (alerts, CSV import, recommendation) and Figures 3-5, `Closes #154`; fill its template body; develop is ahead of main; release by PR with `Closes #N`; branches feature/59-four-labels, feature/98-sprint-3-review and others are not in develop.

**To do in Sprint 4:**

1. Merge PR #142 and PR #143, close stories #36 and #38 once each acceptance criterion has a passing test, for the Final paper (Sun Dec 20).
2. Release `develop` to main by PR with `Closes #N`; delete or merge the seven stale branches, for the Final paper (Sun Dec 20).
3. Replace the §4 Planned activities table and its template sentences with prose and expand §1.2 (task #148), for the Final paper (Sun Dec 20).
4. Move the five task refs out of §3; remove `sp:` from #144, #137, #135, #129, #122, #120, #115, #112, #111, #101, #57; merge #145 and #156, for the Final paper (Sun Dec 20).
5. Re-estimate §6 hours per objective (#150), rewrite §5 with measured results (#149) and add prototype code and test shares to §7, for the Final paper (Sun Dec 20).
6. Merge PR #157, then grow §0-§4 toward the Final bar of more than 45 pages: data-model and rejected-alternative prose in §4 design; keep §5-§8 at 5-6 pages, for the Final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g10" id="g10"></a>

### G10 · Team Jiddak: StableScope, stablecoin wash-trading detection (sponsor SNX-3)

*Graph and anomaly-detection pipeline that flags wash trading in stablecoin transfers, with an investigation dashboard.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/Alexander-Sanchez2/CPSC490-G10-Team_Jiddak)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 59): more than 45 pages in §0–§4 (now 42, about 4 to go) and 5–6 pages for §5–§8 (now 17); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Rewrite §6 as the CPSC 491 plan with hours per task and assumptions; it still plans work the prototype has already done.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 14 of 14 stories have child issues; #28, #29, #30 and #55 have only §4 writing tasks (#103, #104, #114, #108); all 61 issues linked. Stories #28, #29, #30, #55 have only §4 writing tasks; dashboard feature #112 hangs off epic #24, and #116, #100, #83 off epic #23, not under a story; `sp:` sits under pointed parents: #88 under story #33 and #56 under task #13; #112 and #100 carry `sp:` directly under an epic; #116 has none; `[task:#3]` is untyped and `[task:#69]` points to an epic; `[task:#88]`, `[task:#100]`, `[task:#112]` are features; #90 is a bare link; `[epic:#15]`, `[epic:#23]`, `[epic:#24]` and `[story:#25]` are cited in §4; epics and stories belong in §2 only; Four commits went straight to `main` since the release (#115), and PRs #119, #120, #121 merged into `main` with no `Closes`; #118 and #122 have none either; Closed story #38 has no assignee; closed #73 and #74 have no Sprint milestone. |
| 2. Paper §0–§8 (`main`, 42 of 45+ pages in §0–§4, 17 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Planned Activities is five one-line bullets and Tracked Task Issues is a bullet list of issue links with one-line descriptions; §5 Deliverables is a bullet list beside the new prose. |
| 3. Prototype complete | ✅ done | All three goals on main: network model with cycle search, six rules plus anomaly model with explained risk scores and a validation report, and a Streamlit dashboard to search, inspect and trace wallets. Not built or not tested yet: FR-9 public cases not run (`data/cases.csv` empty); precision at 20 waits for reviewers; dashboard not reviewed end to end in a browser; SonarX extraction and Parquet are not in. CI: main 12/16 and develop 12/15 green; the Prototype job ran Install and test (Python) on team code on both. main was red on Run gates before the release (#115). Tests: Goal 1: 33 tests in two files; Goal 2: 147 in seven files; Goal 3: 69 in six files, some driving the real page; 253 pass; course `test_login.py`. |
| 4. Word export (`main`) | ✅ done | 89 issue citation(s) become small in-text tags; 78 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The prototype is on main with green CI and tests for all three goals; the paper still has thin §1, §4 environment and planned activities, §6 and §7. |

**Epic and story links outside §2:** 4 on `main`: `[epic:#15]` in §4, `[epic:#23]` in §4, `[story:#25]` in §4, `[epic:#24]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 4: #6, #67, #77, #116. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** `main` now holds the fuller paper: no 〈…〉 left, §0-§3 rewritten, the §1.1 comparison with research, a risks table, §5 implementation and validation results; `develop` still has the older text; §1 Introduction is three short paragraphs; add the research question, the approach in brief and what each later section covers, with citations; §4 Environment gives a reason per software tool, but Hardware and Required Skills are one line each; say which machines run the pipeline and how large the data is; §4 Planned Activities is five one-line bullets; describe the remaining work in prose: public cases (FR-9), the manual review sheet, the browser check, SonarX extraction; §6 is an eight-sprint, 16-week table with hours but no assumptions or risks, and plans work the prototype already did; rewrite it as the CPSC 491 plan for what remains; §7 has two table rows with one percentage each; give shares per artifact (paper, prototype code, tests, diagrams) and how each was verified; §8: [7], [9], [21] and [24]-[26] are never cited, [23] repeats [2], and numbers do not follow order of first citation; renumber, then cite or drop; §5 Deliverables bullets still list a leaderboard, a Parquet pipeline and SQL scripts the prototype lacks; align them with the prose below. Epic-level acceptance criteria stay in `docs/specs/` only.

**Merge first** (it doesn't count until it's in `develop` or `main`): `main` carries direct commits (proofread paper, screenshots, §1.1 survey) that are not in develop; merge main back into develop; branch feat/69-goal1-network-model-prototype: 2 commits not in develop; merge or delete; no open PRs.

**To do in Sprint 4:**

1. Rewrite §6 as the CPSC 491 plan: the remaining work (SonarX extraction, public cases, review, browser check), hours per task, order of build and assumptions, for the Final paper (Dec 20).
2. Rewrite §7 with shares per artifact (paper, prototype code, tests, diagrams), what each tool did and how you checked it, for the Final paper (Dec 20).
3. Expand §1 Introduction, give reasons for hardware and skills in §4, and write Planned Activities as prose, for the Final paper (Dec 20).
4. Renumber §8 in order of first citation, cite or drop [7], [9], [21], [24]-[26], merge [23] into [2], and align the §5 Deliverables list with what exists.
5. Fix the chain: remove `sp:` from #88, #56, #112, #100; retype refs #3, #69, #88, #100, #112; move epic and story refs out of §4; assign #38.
6. Merge main back into develop and stop pushing to `main` directly; later changes go by PR with `Closes #N`.
7. Keep the prototype working: run the dashboard once in a browser, add one documented public case to `data/cases.csv`, fill the review sheet, keep CI green on main.

[↑ Back to all groups](#groups)

<a name="g11" id="g11"></a>

### G11 · 5 Guys: Marathon Tracker

*Phone app records a marathon runner's GPS to Firebase; spectators follow on a web page; pace and finish-time prediction.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/markachavez2003-lab/CPSC490-G11-5Guys)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 28): more than 45 pages in §0–§4 (now 25, about 21 to go) and 5–6 pages for §5–§8 (now 3); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #111, then build posts (#63, #74) so stories #30 and #31 can close; keep env files out of git.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 6 of 6 stories have child issues (#28-#33); 51 of 59 issues linked from the proposal. Not linked from `proposal/proposal.md`: #89, #94, #95, #96, #97, #100, #105, #109 (all created from Sprint 2 on); Stories #30 and #31 are cited in §4 (Goal 2 spec); epics and stories belong in §2 only. Feature and task refs in §5 belong in §4; `develop` is still the login scaffold; PRs #106, #107, #108, #110 merged straight into `main` while `develop` exists; Stories #28 to #31 and #33 still open; features #63, #71, #74 have no merged PR (#69 merged in PR #110); Every PR closes an issue; one old direct commit (`.github` scaffold) on main and develop. |
| 2. Paper §0–§8 (`main`, 25 of 45+ pages in §0–§4, 3 in §5–§8) | ⚠️ partial | ⚠️ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in the header block, §1 (2). Link tables in place of prose: §4 "Specification and design documents" is still a link table with a 〈…〉 note left under it; only the Goal 2 and Goal 3 specs are written out in prose. |
| 3. Prototype complete | ⚠️ partial | Expo app: runner GPS to Firestore every 5 seconds, a spectator screen (`spectator-view/SpectatorView.js`) showing a run's route and latest position, simulated pace, offline finish-time prediction. Not built or not tested yet: Posts (#63, #74) and spectator web page; route map (#71) only partly; pace in `App.js` is simulated; prediction not wired to GPS; stories #28-#31, #33 open. CI: main green d24736e (12/2 23:54 PST); Prototype job ran Node install and test (jest) and Python install and test on team code. develop green but only the login scaffold. Tests: 5 test files: `__tests__/App.test.js`, `tracking.test.js`, `spectator-view.test.js` (jest), `prediction/test_pace.py`, `test_finish_time.py`; none for posts. |
| 4. Word export (`main`) | ⚠️ partial | 115 issue citation(s) become small in-text tags; 52 issue(s) fill 4 table(s) in Appendix A; 2 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ⚠️ partial | Phone GPS to Firestore to a spectator screen now runs with tests, but posts are unbuilt and §0, §1, §1.1 and §4 design are still thin. |

**Epic and story links outside §2:** 2 on `main`: `[story:#30]` in §4, `[story:#31]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues outside your epics, not linked yet:** 18 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #94, #96, #89, #95, #97, #105, #109. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §0 Abstract still describes an ML performance-analysis app, not Goals 1-3; §1 and §1.1 keep a 〈Your survey〉 placeholder and a template quote block; §4 specs and design: Goals 2 and 3 are in prose (PR #108); write the Goal 1 spec, data model, data flow and decisions with rejected alternatives from `docs/`; §5 and §6 are now on `main` (PRs #106, #108); delete the HTML comments left in §5. §6 states hours and order but no assumptions list (sponsor, data, hardware); §7 contradicts itself (proposal "none written by AI" versus a member using AI for outlines and reference paragraphs); give one fraction per artifact; §8 has four entries, two bare of title; §1.1 needs prose on what this project does differently. About 13,000 words in §0-§8.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #111 (open, main) - historical race validation of finish-time prediction for #33; does not count yet; branch develop - stale login scaffold; bring up to date with main or retire it.

**To do in Sprint 4:**

1. Build posts (#63, #74) and finish the route map (#71) as far as the demo needs, with a test per acceptance criterion and `Closes #N` in each PR, for the Final paper (Dec 20).
2. Merge PR #111, wire `prediction/finish_time.py` to recorded GPS, and update `prototype/README.md` and the empty `spectator-view/README.md` to match.
3. Link #89, #94-#97, #100, #105, #109 as typed refs in §4; move the [story:#30] and [story:#31] refs out of §4 and the feature refs out of §5; settle `develop`.
4. Delete the 〈Your survey〉 and 〈scaffold ships…〉 placeholders, the front-matter quote and the HTML comments in §5; keep env files out of git (`prototype/.env` is tracked).
5. For the Final paper (Dec 20): rewrite §0 to match Goals 1-3, expand §1 and §1.1 with prose on what you do differently, and write the Goal 1 spec and design prose in §4.
6. For the Final paper (Dec 20): make §7 consistent with a fraction per artifact, complete §8 entries, and grow §0-§4 past 45 pages, mostly in §4.

[↑ Back to all groups](#groups)

<a name="g12" id="g12"></a>

### G12 · ACJMM: Explainable 6G Waveform Classification

*Python app that finds signal peaks in 6G captures, classifies waveform and modulation, and explains the decision.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/CharlesSinde/CPSC490-G12-ACJMM)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 51): more than 45 pages in §0–§4 (now 43, about 3 to go) and 5–6 pages for §5–§8 (now 8); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Re-run the family-gate evaluation now that #190 is merged and land the new numbers in §4 through PR #194, then open the develop-to-main PR.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 10 of 16 stories have child issues; #67, #69, #70, #71, #84, #95 have none. Stories #67, #69, #70, #71, #84, #95 have no child feature, task or sub-task; Issues created since Sprint 2 and not in the proposal on develop: #195, #193, #192, #190, #183, #172, #165, #163, #158, #157, #147, #103, #95; Stories #70 and #71 have no assignee or Sprint milestone; #103 and #186 are untyped, and #103 has no assignee, milestone or `sp:`; Tasks #172, #192 (under epic #60) and #163 (under epic #58) hang straight under an epic and carry sp:1; tasks #161 and #190 carry sp: under a story; Wrong-kind refs: `[task:#67]` is a story; `[task:#169]`, `[task:#164]`, `[task:#162]` are sub-tasks; `[task:#88]`, `[task:#97]` are features; `[task:#186]` is untyped; Standalone tasks with no `sp:`: #195 (also no Sprint milestone), #193, #188, #183, #168, #147, #112, #100, #85; tasks #140-#143 are cited in §3, not §4. |
| 2. Paper §0–§8 (`develop`, 43 of 45+ pages in §0–§4, 8 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. |
| 3. Prototype complete | ⚠️ partial | CLI and GUI run peak picking, channelizer, calibration with Unknown abstention, Captum attribution, transformer AMC, and a waveform family gate that now also returns Unknown for tones and chirps (#190). Not built or not tested yet: Re-classifier stories #70, #71; channelizer not called by any entry point; the proposal's family-gate results still report 0% Unknown for tone and chirp (PR #194, open, updates them). CI: develop green 994e717 (12/2): Repository harness green and Prototype job ran Install and test (Python) on team code. main is the 10-16 login scaffold, also green. Tests: `prototype/tests/` covers peak pickers, channelizer, calibration, attribution, pipeline, OFDM, training, transformer, modulation classifier, plus new `test_family_gate.py` and `test_waveform_cli.py`. |
| 4. Word export (`develop`) | ✅ done | 120 issue citation(s) become small in-text tags; 69 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The CLI and GUI pipeline runs from develop with tests and the Unknown gate is fixed; §4 Environment, specs and §6 hours are not paper quality, and main is still the scaffold. |

**Issues under no story, without points:** 11: #193, #195, #85, #100, #103, #112, #147, #168, #176, #183, #188. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 14 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 5 of them aren't linked anywhere yet: #193, #195, #95, #103, #183. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 is a dated CPSC 491 plan with dependencies and assumptions but still no estimated hours per work package; add an hours column; §4 Environment and resources is short and names Python libraries without reasons; add why MATLAB, PyTorch, Captum, h5py and where the data lives; §4 specs: Goal 1 has a spec paragraph; Goals 4 and 5 still get a sentence each. Add scope, requirements, acceptance criteria and open questions; §1.2 P2 and P3 are short; expand them into paragraphs with issue refs; Real writing already in §3.1 and §3.4 approach prose, §4 family-gate and modulation results, a long §1.1 and §7. PR #194 (open) expands §3.2; §4 has no GUI and CLI test cases yet (#195); add them with the criteria each test checks.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #194 (open, develop) - expands §3.2 and updates family-gate results in `proposal/proposal.md` (#193); branch develop - real prototype and §4 work; main is the scaffold, release it now; branch 192-expand-xai-proposal-pages - one commit of Goal 4 XAI proposal text for #192, not in develop; branches Application-Structure, docs/team-documentation - commits not in develop.

**To do in Sprint 4:**

1. Re-run the family-gate evaluation after #190 and land the new numbers and Table 4 in §4 through PR #194, replacing the 0% Unknown result, for the Final paper (Dec 20).
2. Check a fresh clone: one documented CLI command runs peak picking through attribution on a sample capture, and `prototype/README.md` matches it, for the Final paper (Dec 20).
3. Open the develop-to-main release PR so main carries the real prototype; link #195, #193, #192, #190, #183, #172, #165, #163, #158, #157, #147, #103, #95 as typed refs in §4.
4. Add children to stories #67, #69, #70, #71, #84, #95, assign #70 and #71 with a Sprint milestone, type #103 and #186, add `sp:` to #193 and #195, drop `sp:` from #161 and #190, re-parent #172, #192 and #163 to a story.
5. Merge the #192 branch and PR #194 with `Closes` lines once the Goal 4 XAI and §3.2 text read as paper prose, for the Final paper (Dec 20).
6. For the Final paper (Dec 20): add an hours column to §6, a reason per tool in §4 Environment, specs for Goals 4 and 5, GUI and CLI test cases (#195), and expand §1.2.
7. For the Final paper (Dec 20): grow §0-§4 toward the 45-page bar and address the Preview feedback.

[↑ Back to all groups](#groups)

<a name="g13" id="g13"></a>

### G13 · BYKX: A.M.I.Y.A. Assignment Motivation Assistant

*Windows desktop app (Python core, JavaScript UI) for assignments, suggested deadlines, progress and reminders.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/ktnwin/CPSC490-G13-BYKX)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 17): more than 45 pages in §0–§4 (now 15, about 31 to go) and 5–6 pages for §5–§8 (now 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Fix the README run path and run it from a fresh clone, then merge persistence (#57) so a saved assignment survives a restart.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 9 of 9 stories have child features and tasks; 84 of 106 issues linked, 33 closed; stories #19-#26 still open. Tasks #57, #61, #62 are closed but their PRs #145, #147, #148 were closed unmerged; PR #155 is open against `develop`; #93, #94, #124 have no Sprint milestone; #13 has no assignee or milestone; #139, #125 (3 assignees), #130, #129, #127, #126, #123, #122 (2), #111 and #107 (4) break one-assignee-per-issue; Not in proposal since Sprint 2: #159, #158, #157, #131, #124, #113, #107; refs `#139`, `#137`, `#136`, `#130`, `#129`, `#127` are bare, #119 has a wrong URL; Merged PR #150 has no Closes; older PRs #1, #3, #4, #9, #36, #117 lack issues. |
| 2. Paper §0–§8 (`develop`, 15 of 45+ pages in §0–§4, 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4 Planned Activities is a 21-row issue table plus one-line task sentences; §1.1 is a table whose four prose paragraphs are still inside an HTML comment. |
| 3. Prototype complete | ⚠️ partial | Electron, React and Vite UI (`prototype/A.M.I.Y.A.ui/`: dashboard, course and task modals, hourly schedule, progress bar) plus a new IPC bridge to the Python core; sample data resets on restart. Not built or not tested yet: Local storage and persistence (#57), edit/delete and confirmation (#61, #62; branches unmerged), suggested deadline and override, reminders; stories #19-#26 open. CI: develop green 62f8ead (12/2 23:16 PST); Prototype job ran Node install and test and Python install and test; the Python test file name may not be collected. Tests: `A.M.I.Y.A.ui/test/dataPayloads.test.js` (node --test) and `A.M.I.Y.A.core/tests/TestAssignments.py`, whose name does not match pytest discovery. No UI component tests. |
| 4. Word export (`develop`) | ⚠️ partial | 102 issue citation(s) become small in-text tags; 84 issue(s) fill 5 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ❌ not ready | The UI shell runs on sample data and the README is real, but nothing persists, most stories are open, and §6, §7 and §4 implementation are unwritten. |

**Issues under no story, without points:** 35: #122, #123, #125, #126, #127, #129, #130, #137, #142, #157, #158, #159, #8, #10, #11, #12, #13, #15, #31, #32, and more. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 25 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #157, #158, #159, #107, #113, #124, #131. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §1.1: the table now has a "Why ours differs" column, but the four paragraphs comparing Reclaim.ai, Lifestack.ai, MyStudyLife and Muse are still inside an HTML comment; remove the markers and check against §8; §6 Timeline lists this fall's sprints, the wrong content. Write the CPSC 491 plan: objectives as tasks, hours, build order, assumptions; §7 AI Usage is five words. Disclose tools, tasks, fraction per artifact and how the team verified output; §4 Environment gives no reason per tool; specs are short summaries; no Implementation section; §5 omits how to run; §1.2 is 68 words; §8 has four sources; §3 is now one paragraph group per goal but names no rejected alternatives; §4 design is wireframes and class diagrams only: add context, components, ER data model, data flow and decisions in prose.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #155 (open, develop) - frontend class diagram, task #130, `docs/design/diagrams/` and `proposal/proposal.md`; branches Task/57-structured-local-data, Task/62-confirmation-intercept, task/61-edit-delete-buttons: unmerged commits behind closed PRs; branches task/122-high-level-architecture-diagram, task/141-planned-activities, task/126-sequence-diagram, 123-system-context-diagram: unmerged diagram and §4 writing.

**To do in Sprint 4:**

1. Fix the `prototype/README.md` run path (`amiya-ui` should be `A.M.I.Y.A.ui`) and run the steps from a fresh clone, for the Final paper (Dec 20).
2. Build local persistence (#57) and edit/delete with confirmation (#61, #62) from the unmerged branches, merged with `Closes #N`, so a saved assignment survives a restart.
3. Rename `TestAssignments.py` to `test_assignments.py`, add UI tests, one per acceptance criterion in `docs/specs/specs-G1.md` to `specs-G3.md`.
4. Remove the HTML comment around the §1.1 paragraphs, merge #155, link #159, #158, #157, #131, #124, #113, #107 as typed refs, and give #93, #94, #124 a milestone.
5. For the Final paper (Dec 20): rewrite §6 as the CPSC 491 plan, §7 as a real AI disclosure, and add §4 Environment reasons and an Implementation section.
6. For the Final paper (Dec 20): carry specs, the ER design and class diagrams into §4 prose, expand §1.2 and §8, and grow §0-§4 past 45 pages.

[↑ Back to all groups](#groups)

<a name="g14" id="g14"></a>

### G14 · G14: Cyber Sandbox (Cyber Squad)

*Offline PySide6 desktop sandbox where beginners investigate and contain simulated malware, with AI-generated scenarios.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/jvillacorte/CPSC490-G14-Cyber-Squad)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 31): more than 45 pages in §0–§4 (now 27, about 19 to go) and 5–6 pages for §5–§8 (now 4); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Pick the next open story (response controls #32 or the action log #38), build it with its tests in a PR with `Closes #N`, then update §4 Implementation.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 18 of 18 stories have child issues (feature, task, sub-task); epics #22 and #23 sit above them; 116 of 117 issues linked; features #139 and #143 now closed. About 40 Sprint 4 children (#136-#175, minus #140) plus #114, #115 still have no Sprint milestone, including closed features #139 and #143; `sp:` remains on #99, a task under story #25; points belong on the story only; New #184 (Presentation Discussion Meeting) has no assignee and is not in the proposal; #177, #88 and #92 also have no assignee; #184, #177, #91 and #92 are untyped issues; #177, #91 and #92 are cited as `[task:#N]`; Stories #32 to #41 still have no Sprint milestone; PR #50 (closed) has no issue; §1 cites task #113, which belongs in §4. |
| 2. Paper §0–§8 (`develop`, 27 of 45+ pages in §0–§4, 4 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 "Specification and design documents" opens with a link table, but each document then gets a prose summary; planned activities are prose with refs. |
| 3. Prototype complete | ⚠️ partial | PySide6 start menu loads a sample or JSON scenario; file view with create and delete, plus new Processes, Network and System log tabs, terminate/close with confirmation, and one scripted malware event. Not built or not tested yet: Further malware behaviors, remaining response and lifecycle controls (#32 open), NRP.ai integration, action-log story #38, report, hints; stories #24-#41 still open. CI: develop f3a70b2 and main 8650e1e both green (12/3 PST); Prototype build & tests ran Python install and test on team code. Tests: 5 test files plus `conftest.py` in `prototype/tests/`: scenario model, loader, simulation engine, scenario generator, UI (Qt offscreen); none for unbuilt stories. |
| 4. Word export (`develop`) | ✅ done | 182 issue citation(s) become small in-text tags; 121 issue(s) fill 5 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Paper is complete and the prototype runs a tested slice (files, processes, network, log) on both branches; stories are still open and §0-§4 is short of the Final bar. |

**Issues under no story, without points:** 8: #140, #177, #184, #13, #88, #91, #92, #134. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 14 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #184. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Outcomes, §6 CPSC 491 plan (19 tasks, hours, five phases, six assumptions), §7 and §8 (nine sources) are real text on `develop`; unchanged since the last edition; §6 owners are written as account handles; use role names. §7 gives one 75% estimate for all three artifacts; add per-tool detail; §4 Planned activities mixes Sprint 2 history with Sprint 4 work; move finished items to a short record and describe the remaining spring work; §0-§8 is about 7,500 words, far from the Final bar of more than 45 pages in §0-§4; grow §4 design and specs, not §5-§8; `develop` and `main` now carry the same proposal text (PR #187), so the 14 placeholders on `main` are gone.

**Merge first** (it doesn't count until it's in `develop` or `main`): No open PRs; develop and main are level (PR #187).

**To do in Sprint 4:**

1. Build the remaining stories (further malware behaviors, response controls #32, action log #38, report, hints) with a test per acceptance criterion, for the Final paper (Dec 20).
2. Add a Sprint milestone to #136-#175, #114, #115 and the stories #32-#41; give #88, #92, #177 and #184 one owner; remove `sp:` from #99; link #184 in §4.
3. Update §4 Implementation and §5 to describe the process, network and log views now on `main`, and the README run steps as features land.
4. For the Final paper (Dec 20): grow §0-§4 past 45 pages, mostly §4 design and specs, and trim the Sprint 2 history in Planned activities.
5. For the Final paper (Dec 20): replace handles in §6 with roles, add per-tool detail to §7, and address the Preview feedback.

[↑ Back to all groups](#groups)

<a name="g15" id="g15"></a>

### G15 · HIBBI-01: ECS game engine and game demo

*C++ OpenGL 3.3 entity-component-system engine plus a game demo to measure performance on old hardware.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/Isaiah714/CPSC490-G15-HIBBI-01)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 31): more than 45 pages in §0–§4 (now 30, about 16 to go) and 5–6 pages for §5–§8 (now 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Build a first playable slice of the game demo (enemies, #26) in `prototype/game/`, since the demo and four stories have no code yet.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 4 of 8 stories have child issues (#30, #31, #32, #33); #26-#29 have none; 56 of 61 issues linked. Stories #26, #27, #28, #29 (game demo) still have no child feature, task or sub-task; Not linked from `proposal/proposal.md`: #119, #117, #115, #43; the Planned activities table uses plain `#N` links, only 10 typed refs; Tasks #115 (under #33) and #46 (under #32) carry `sp:` under a story; #101 is now closed but still carries `sp:`; Standalone #117, #94, #80, #78, #76, #74 have no `sp:`; #119, #94, #80 and #43 are untyped; #43 has no Sprint milestone; Stories #26-#30, #32, #33 each have 2 assignees; epics #24 and #25 have none. Every recent PR closes an issue. |
| 2. Paper §0–§8 (`develop`, 30 of 45+ pages in §0–§4, 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4 "Planned activities" is a 57-row table with no prose; §1.2 and §2 keep a table and a bullet list beside the new prose. |
| 3. Prototype complete | ⚠️ partial | CMake project (SDL3, Assimp, ImGui, GLM) in `prototype/engine/` and `prototype/game/`: ECS core, transform, mesh and camera components, orbit camera, renderer, model loader, loop cycle. Not built or not tested yet: Game demo stories #26-#29 (headers only in `prototype/game/include/`), multiplatform proof (#31), lighting (#93), texture parser (#97, branch unmerged), editor (#33, branch unmerged). CI: develop green 967147a (12/2); Prototype job detected CMake, installed graphics libraries, configured, built C++ and ran Tests (CMake). main is older. Tests: README names target `test_engine_components` (`tests/test.cpp`, basic ECS checks); no tests for camera, renderer, model loading or game code. |
| 4. Word export (`develop`) | ✅ done | 91 issue citation(s) become small in-text tags; 66 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ❌ not ready | The engine builds and a basic ECS test passes, but no game demo exists; §4 design, planned activities and §5-§8 are not paper quality. |

**Issues under no story, without points:** 6: #117, #74, #76, #78, #80, #94. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 34 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 3 of them aren't linked anywhere yet: #117, #119, #43. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4: `## Implementation` is a level-2 heading, so Diagrams, Specs and Planned activities fall outside §4 in the converted paper; make it `###`; §6 is a 2-row table (two objectives, no assumptions); write the full CPSC 491 plan: every §2 objective, hours, milestones, build order, assumptions; §5 is two paragraphs but does not name the repository, say what the prototype demonstrates today, or how to run it; §7 names ChatGPT and Gemini with tasks and verification but gives no fraction per artifact; §8 still has four bare URLs with no author or title; §4 design: system context and components exist; add data model, data flow, decisions with rejected alternatives and what is not designed. §1.1 is a table plus one paragraph; #119 (open) plans the prose.

**Merge first** (it doesn't count until it's in `develop` or `main`): branch 97/Texture-Parser - 3 commits not in develop (#97); branch 33-objective-24-implement-visual-editor... - 4 commits not in develop (#33); branch develop - holds the fuller paper and prototype; main is older, release it to main.

**To do in Sprint 4:**

1. Build a first playable slice of the game demo (enemies #26, using the new loop cycle) in `prototype/game/` with a test per acceptance criterion, so the prototype is fully functional by the Final paper (Dec 20).
2. Change `## Implementation` to `### Implementation`, fix the 〈…〉 title in `prototype/README.md`, merge the texture parser (#97) and the editor branch (#33), and release develop to main.
3. Create child issues under stories #26-#29, remove `sp:` from #115, #101 and #46, give standalone issues `sp:`, and link #119, #117, #115, #43 with typed refs.
4. For the Final paper (Dec 20): write §6 as the CPSC 491 plan for every §2 objective with hours and assumptions; extend §5 and §7 with fractions per artifact; complete §8; expand §1.1 prose (#119).
5. For the Final paper (Dec 20): replace the Planned activities table with prose, add data model, data flow and decisions to §4 design, and grow §0-§4 past 45 pages.

[↑ Back to all groups](#groups)

<a name="g16" id="g16"></a>

### G16 · G16: BridgeWatch, real-time cross-chain bridge exploit detection (SNX-3)

*Monitors cross-chain bridge vaults, learns normal outflow, and alerts on drains with measured false alarms.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/garybs16/CPSC490-G16-Neuroprosthetic)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 47): more than 45 pages in §0–§4 (now 39, about 7 to go) and 5–6 pages for §5–§8 (now 8); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Link #152 and #155-#157 in §4 of `proposal.md` and place the new figures there, then release develop to `main` so both branches match for the Final paper.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 7 of 9 stories have child issues (#14, #15, #17-#21); closed #5 and #16 have none. Closed stories #5 and #16 have no child issues; Tasks #152, #155, #156 and #157 (dashboard redesign, charts, diagrams D7 and D8, screenshots) are not linked from `proposal/proposal.md`; add them in §4; New tasks #155, #156 and #157 have no Sprint milestone; their PRs #158-#160 merged into develop, and the issues are still open; PRs #75 and #35 have no `Closes #N`, both closed and old; every PR since #129 (through #160) closes an issue. |
| 2. Paper §0–§8 (`develop`, 39 of 45+ pages in §0–§4, 8 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: Table 9 indexes the specs and design doc, Table 11 is the CPSC 491 schedule and Table 12 the objective status; each is backed by prose, so no section depends on a table alone. |
| 3. Prototype complete | ⚠️ partial | Detector, SQLite store, Ethereum poller, SonarX source and cross-check, five-hack replay, false-alarm evaluation, Slack notifier, FastAPI API, redesigned dashboard (#152), demo mode, `scripts/make_figures.py` for the result charts. Not built or not tested yet: No live SonarX stream; SonarX false-alarm count (#123) not run, access ended; both-sides check (#120) and stretch #19 not done; replay met target on 3 of 5. CI: main 61ac672 green 12/8 PST (release 0.6): harness and Prototype job (Install and test, Python) passed. develop ea18450 green 12/14 PST, same jobs. Tests: Six files in `prototype/tests/` (detector, live loop, baseline, data pipeline, SonarX check, SonarX evaluation); none added since the last edition. |
| 4. Word export (`develop`) | ✅ done | 101 issue citation(s) become small in-text tags; 63 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Paper has every section at paper quality on both branches and the prototype runs in four modes on green CI; the SonarX false-alarm count (#123) will not be run. |

**Paper, what to write:** §0-§4 is still short of the Final bar; grow it, mostly §4 and §1, with prose that explains each result and design choice; The new charts, D7 and D8 diagrams and dashboard screenshots exist in `proposal/figures/` and `docs/design/diagrams/` but `proposal.md` does not use them yet; add each with a caption and prose; `main` carries the same `proposal.md` as develop (release 0.6); develop is now ahead again, so keep both branches in step for the Final paper; §5 describes the SonarX load but not the cross-check (#136) or the user-test result (#122); add both, plus the objective status of Table 12; §6 line "3.2 is unchanged" still sits beside the four finished sessions; reword it so the schedule and Table 12 agree; §7 gives a git blame fraction per artifact and the check that caught draft errors; add which parts the team rewrote by hand; §4 says the SonarX false-alarm count (#123) was never run because access ended; make §5 and Table 12 say the same.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop is 6 commits ahead of `main` (PRs #153, #158-#160); release it before the Final paper (Dec 20).

**To do in Sprint 4:**

1. Link #152, #155, #156 and #157 in §4 of `proposal.md` and place the charts, D7 and D8 diagrams and dashboard screenshots there, each with a caption and a paragraph.
2. Set a Sprint milestone on #155-#157 and close them, since PRs #158-#160 merged into develop.
3. Make §5 and Table 12 say, like §4 does, that the SonarX false-alarm count (#123) was not run.
4. Write a test in `prototype/tests/` for each acceptance criterion of Objectives 2.2, 2.3 and 3.1, and fix the Harmony and Ronin replay misses (#97), for the Final paper (Dec 20).
5. For the Final paper (Dec 20) grow §0-§4 (mostly §4), add the #122 and #136 results to §5 and reword the §6 line on 3.2.
6. Add the SonarX data section the README points to (`--sonarx` run step, share window) and release develop to `main` after the last change, leaving the prototype working.

[↑ Back to all groups](#groups)

<a name="g17" id="g17"></a>

### G17 · G17: SonicScape, galaxy-style music discovery map with swipe feedback

*A game-like map of genres, artists and songs where swipes steer personalized music discovery.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/vibhorbh/CPSC490-G17-SonicScape)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 36): more than 45 pages in §0–§4 (now 34, about 12 to go) and 5–6 pages for §5–§8 (now 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §6 of `proposal/proposal.md` (hours per objective for CPSC 491), then §7 and §8, replacing the 〈〉 template blocks.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 4 of 6 stories have child issues (#25, #27, #29, #30); #26 and #28 have none (tasks #46, #47, #53 hang off epic #21). `sp:` on 11 tasks under a story or under pointed tasks (#41-#43, #49, #51, #55, #57-#59, #65, #68); #78, #76 and #51 are not linked from proposal.md; 18 of 27 linked refs are bare `#N` or links, not typed; #49 and #55 have no assignee; #74 has two and #76 three; #64 has no type label; Tasks hang off epics or other tasks: #46, #47, #53, #62, #78 under epics; #51, #58, #59, #74, #76 under tasks; Standalone #63 and #64 carry no `sp:`; 18 merged PRs lack `Closes #N`, including #75 and #67 from Sprint 3; main has 35 direct commits; Stories #29 and #30 are still open although login PRs #69 and #70 merged. |
| 2. Paper §0–§8 (`main`, 34 of 45+ pages in §0–§4, 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ⚠️ §1.1 Related work · ⚠️ §1.2 Problem · ⚠️ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ⚠️ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ❌ §8 References. Template text 〈…〉 still in §6, §7, §8 (14). Link tables in place of prose: §1.1 and §1.2 are tables, §2 is nine bullets, and Planned activities opens with an 18-row issue table followed by one paragraph per finished task. |
| 3. Prototype complete | ⚠️ partial | Arcade login and preferences screens (#62), swipe on the main screen (#72), animated star background (#78), SQLite `db.py` and `schema.sql` (#64), Last.fm client; not shown wired end to end. Not built or not tested yet: Galaxy map, recommendations (#26, #28), persisted swipe history and restore on sign-in (#30); no test for any acceptance criterion. CI: main 2652c24 green 12/9 PST; Prototype job ran Install and test (Python), but no `prototype/tests/` exists, so CI tests no team code. No develop branch. Tests: none; no `prototype/tests/` folder although the README claims four tests. |
| 4. Word export (`main`) | ⚠️ partial | 27 issue citation(s) become small in-text tags; 27 issue(s) fill 3 table(s) in Appendix A; 14 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | §6 to §8 are template text, the paper is far from the Final bar, and the prototype has screens and a database but no end-to-end flow or tests. |

**Issues under no story, without points:** 3: #62, #63, #64. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** §6 Project Timeline, §7 AI Usage and §8 References still hold the template text with 〈〉 placeholders; write all three, with CPSC 491 hours per objective in §6; §1.1 is a five-row table with no prose and no citations, and §8 has only the template examples. Add paragraphs arguing the difference, cited [1] onward; §1.2 is a three-row table and §2 is bullets; write the problem statements and each epic and story as paragraphs ending in typed refs; §4 has no implementation section; Planned activities retells finished tasks (#41-#76). Describe `prototype/src/sonicscape` and write the remaining and CPSC 491 work; §5 tells readers to run `python -m pytest tests -q`, but `prototype/tests/` does not exist; §0-§4 is also well short of the Final bar; PR #80 (`proposal.md` work) is open and unmerged on `feature/76-Proposal-building`, so none of it counts until it merges into `main`.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #80 (feature/76-Proposal-building into main) — changes `proposal/proposal.md`; open, merge it once the content is final.

**To do in Sprint 4:**

1. Connect login, swipe and `db.py` so one run works end to end from a fresh clone, leave it working in the repository, and say plainly which of the map and recommendations (#26, #28) are not built.
2. Write §6 CPSC 491 Timeline with hours per objective, §7 AI Usage with fractions and §8 References for the Final paper (Dec 20); remove every 〈〉 block.
3. Add `prototype/tests/` with a test per acceptance criterion, and rewrite the README run and test sections so the §5 commands work.
4. Rewrite §1.1, §1.2 and §2 as prose ending in typed refs for the Final paper (Dec 20), and cite sources numbered from [1] in §8.
5. Remove `sp:` from child tasks, assign #49 and #55, link #78, #76 and #51 in §4, type every bare `#N` ref, and give #63 and #64 their own `sp:`.
6. Add Implementation details to §4, replace the retold task history in Planned activities with the remaining work, and merge PR #80 into `main` when the text is final.

[↑ Back to all groups](#groups)

<a name="g18" id="g18"></a>

### G18 · G18: Project Rogue, 2D action roguelite with flexible builds (Unity)

*A Unity 2D action roguelite where builds develop through weapons, attributes and branching three-Act runs.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/austin2578/CPSC490-G18-ProStrats)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 20): more than 45 pages in §0–§4 (now 13, about 33 to go) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Rebuild §4 of `proposal/proposal.md` on develop: per-epic specs with acceptance criteria, data model and decisions, since PR #98 cut it to about 1,300 words.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 3 of 10 stories have child issues (#32 via #72, #35 via #64, #41 via #48); #33, #34, #36-#40 have none. #64 (under story #35) carries `sp:`; #65, #56, #53 sit directly under an epic; #20, #18, #15, #5 under tasks; #74 and #58 have no Sprint milestone; #26 and #13 are untyped with no milestone; #79 has no type label; Sixteen issues created since Sprint 2 are not linked from proposal.md, including #87-#91, #93 and #47, #51, #53, #59; PR #98 dropped the old work-item table; Epics #29-#31 are cited in §1 and stories #32-#41 in §4; epics and stories belong in §2 only; #76, #74, #61, #26 and #13 have no `sp:`; PRs #80 and #82 (closed) have no `Closes`. |
| 2. Paper §0–§8 (`develop`, 13 of 45+ pages in §0–§4, 7 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ⚠️ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Planned activities is a 10-row objective status table with two short paragraphs; the specs and design index is links plus one paragraph per spec. |
| 3. Prototype complete | ⚠️ partial | Unity 6 project on develop: title screen, pause, retry and a one-room arena with three temporary enemies and an exit (#79); classes (#81), rooms (#83), run progression (#84). Not built or not tested yet: Enemies and encounters (#38), branching three-Act map (#39), playtests (#41), boons (#64); arena is one room, not a run; no automated tests. CI: develop be500db green 11/30 00:20 PST and main d6e8c9a green 11/4; Prototype job ran only Install and test (Python) on the scaffold, so no Unity code was compiled or tested. Tests: No automated tests; Editor scripts `ClassVerification.cs`, `ProgressionVerification.cs`, `MenuFlowVerification.cs` and the `Test_Combat` scene serve as manual checks. |
| 4. Word export (`develop`) | ⚠️ partial | 47 issue citation(s) become small in-text tags; 30 issue(s) fill 4 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ⚠️ partial | Every section is now written and the arena, classes and progression run from develop, but §4 is thin, the paper is far from 45 pages, and the three-Act run is unbuilt. |

**Epic and story links outside §2:** 15 on `develop`: `[epic:#29]` in §1, `[epic:#30]` in §1, `[epic:#31]` in §1, `[story:#32]` in §4, `[story:#33]` in §4, `[story:#34]` in §4, `[story:#35]` in §4, `[story:#36]` in §4, `[story:#37]` in §4, `[story:#38]` in §4, `[story:#39]` in §4, `[story:#40]` in §4, and more. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 5: #13, #26, #61, #74, #76. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 16 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 10 of them aren't linked anywhere yet: #47, #51, #59, #74, #87, #88, #89, #90, #91, #93. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §0-§4 is only about 3,600 words on develop, far from the 45-page Final bar, and it shrank from about 5,300 when PR #98 compressed §4; §4 Specifications are links plus one line per objective; carry per-epic requirements, non-functional requirements, acceptance criteria and open questions from `docs/specs/` into proposal.md; §4 Design has two figures; add data model, data flow and key decisions with rejected alternatives, and bring `run-room-reward-flowchart` and the UI screens in with captions and prose; §4 Environment lists Unity, URP and Git without the reason for each choice; §1.2 is three one-sentence problems. Grow both, and describe the code structure under Implementation; §6 gives weeks, hours and milestones but no assumptions (Unity licence, assets, test players); §7 needs a fraction per artifact; §8 has four sources, all cited in §1.1.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop to main - all Sprint 3 and 4 text and the prototype; main last changed 11/4 PST; branch feature/40-node-reward-run-progression: 2 commits not in develop; check and delete; branch revert-98-docs/91-word-preview: 1 commit that reverts #98; decide whether the cut in §4 stands; branches docs/91-word-preview, feature/90-proposal-references, task/93-update-proposal-abstract: not in develop; delete or merge.

**To do in Sprint 4:**

1. Build enemies and encounters (#38) and the branching three-Act map (#39), and connect the arena to rooms and progression, so a full run plays before your presentation (Thu Dec 10).
2. Add edit-mode tests for the resolver, classes and progression, a CI step that runs them, and the results in `prototype/README.md`.
3. For the Final paper (Sun Dec 20) restore §4 in proposal.md: per-epic specs with acceptance criteria, data model, data flow, decisions, the flowchart and UI figures, remaining work in prose.
4. Add assumptions to §6, a fraction per artifact to §7, and reasons for each tool choice to §4 Environment.
5. Create sub-issues for #33, #34, #36-#40, remove `sp:` from #64, milestone #74 and #58, and link the sixteen unlinked issues as typed refs in §4.
6. Move epic and story refs out of §1 and §4 into §2, and merge develop into main now: Sprint 4 ended Wed Dec 9.

[↑ Back to all groups](#groups)

<a name="g19" id="g19"></a>

### G19 · G19: Titan Security, Radar over WiFi drone detection (RTX-2)

*Detect small drones and estimate position and movement from Wi-Fi CSI, compared against conventional radar.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/sopper75/CPSC490-G19-TitanSecurity)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 48): more than 45 pages in §0–§4 (now 45, about 1 to go) and 5–6 pages for §5–§8 (now 3); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §5 and §6 in `proposal/proposal.md` on develop, replacing the [BRACKET] blanks, starting with hours per objective for CPSC 491.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 15 of 16 stories have child issues; #99 is labelled a story and has none, and 8 children (#77-#84) have no type, assignee or Sprint milestone. #77-#84 are untyped, have no assignee or Sprint milestone, and none is linked from proposal.md; #99 is labelled user-story and task, carries `sp:` under story #97, and is cited as a task; 25 issues created since Sprint 2 are not linked from §4, including #101, #98, #93, #106-#110, #115, #116, #119; #93 has no Sprint milestone; story #73 has no `sp:`; The §4.6 work-item table cites stories #6, #7, #13-#17; stories belong in §2 only; Sprint 3 (due 11/18) still has open stories #13-#15, #97 and #99 and open tasks #91, #98, #101. |
| 2. Paper §0–§8 (`develop`, 45 of 45+ pages in §0–§4, 3 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ⚠️ §4 Implementation · ✅ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in §4 (6). Link tables in place of prose: §4.5 is a link table with a leftover two-row template block and no per-epic spec summaries; §4.6 is a 22-row table, with the prose in §4.7. |
| 3. Prototype complete | ⚠️ partial | CSI capture and quality-check scripts with a sample recording, preliminary feature extraction and event analysis (`features.py`, `event_analysis.py`, PR #102); scaffold `login.py` remains. Not built or not tested yet: Labeled datasets (#14), drone classifier (#15), distance tests (#16), radar comparison (#17); no detection slice and no tests for them. CI: develop a61c757 green 11/29 23:53 PST; Install and test (Python) ran, but the only test is the course `test_login.py`, so no team code is tested. main 7fca571 (11/5 PST) is older. Tests: Only the course `prototype/tests/test_login.py`; nothing tests capture, quality check, features or event analysis. |
| 4. Word export (`develop`) | ⚠️ partial | 52 issue citation(s) become small in-text tags; 42 issue(s) fill 4 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 6 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | §5 and §6 are template, §7 and §8 are unfinished, and the prototype has capture and offline analysis but no detector and no team tests. |

**Epic and story links outside §2:** 7 on `develop`: `[story:#13]` in §4, `[story:#14]` in §4, `[story:#15]` in §4, `[story:#7]` in §4, `[story:#6]` in §4, `[story:#16]` in §4, `[story:#17]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 6: #91, #37, #38, #51, #73, #93. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 5 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 3 of them aren't linked anywhere yet: #37, #38, #43. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Project Outcomes and §6 Project Timeline hold the template with [BRACKET] blanks; write both, with CPSC 491 hours per objective, milestones and assumptions in §6; §7 has a leftover "Other tools. TODO" line and a sentence about a test "in November"; remove both and give a fraction for each artifact; §8 opens with a "retained from the draft, requires verification" banner and [6] has no URL; verify each source and remove the banner; §4.5: delete the two placeholder rows and summarize `wifi-csi-sensing.md`, `drone-detection.md`, `evaluation.md` per epic (scope, requirements, acceptance criteria). §3 is one short approach; §4 has no Implementation section for `capture.py`, `quality_check.py`, `features.py`, `event_analysis.py`; §0-§4 is about 12,600 words, just under the Final bar of more than 45 pages.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop to main - main last changed 11/5 PST and lacks all Sprint 3 and 4 work; branch feature/97-Documentation_for_project_proposal_enviornment: 1 commit not in develop.

**To do in Sprint 4:**

1. Write §5 Outcomes and §6 CPSC 491 Timeline with hours, milestones and assumptions for the Final paper (Sun Dec 20), replacing the [BRACKET] blanks.
2. Collect labeled datasets (#14) and train the drone classifier (#15), then add pytest tests for capture, quality check, features and detection before your presentation (Thu Dec 10).
3. Replace `login.py` and `test_login.py`, and rewrite `prototype/README.md` run steps and the Sprint 3 row.
4. Type, assign and milestone #77-#84, link every child in §4 as a typed ref, fix #99, and take stories out of the §4.6 table.
5. Delete the §4.5 placeholder rows, summarize each spec per epic, add Implementation to §4, finish §7 (remove TODO) and verify §8 sources.
6. Release develop to main by one PR now (Sprint 4 ended Wed Dec 9) and stop merging features into main.

[↑ Back to all groups](#groups)

<a name="g20" id="g20"></a>

### G20 · G20: Solos, Insomnia, first-person horror maze game in Unreal Engine

*Unreal Engine 5 first-person horror maze game with adaptive monsters, encounter director and responsive atmosphere.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/muntay89/CPSC490-G20-Solos)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 76): more than 45 pages in §0–§4 (now 73) and 5–6 pages for §5–§8 (now 3); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write the real §7 AI disclosure in `proposal/proposal.md` for the Final paper (Dec 20), then delete the template quote block above §0.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 8 stories have child issues (#13, #14, #15, #18, #19, #20, #22, #23). Only 11 refs are typed; 43 of 54 issue refs are bare `#N` or `Task `[#N]` links, mostly in §4; Task #103 (README update, PR #104) is not linked from `proposal.md` and carries no `sp:`; Issues #95-#97 (§1-§8 expansion, `sp: 5` each) are untyped and still open; all three are linked; Sprint 4 holds 26 open issues, including all stories and epics; #49 is still open although PR #110 merged into develop. |
| 2. Paper §0–§8 (`develop`, 73 of 45+ pages in §0–§4, 3 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Link tables in place of prose: The spec and design index, the 25-row implementation table and the 45-row work-item table each follow real prose; no section relies on a link table alone. |
| 3. Prototype complete | ⚠️ partial | Unreal Engine 5 project with sprint and crouch movement (#40), prototype maze (#71) and variation (#72), objective tracker (#42), chasing enemy (#48), hide evasion (#73), director state (#107), monster directives (#108), reactive events (#109) and game over (#49, PR #110). Not built or not tested yet: Flashlight (#39), monster perception (#44, #45, #52), audio (#75); no automated tests. CI: develop 8cdc680 green 12/10 PST and main 8f44220 (11/18 PST) green, but the Prototype job ran only "Nothing to build", so CI did not exercise the Unreal project. Tests: None automated; `prototype/tests/manual-test-results.md` (PR #104) records manual tests and results; CI does not build the Unreal project. |
| 4. Word export (`develop`) | ⚠️ partial | 104 issue citation(s) become small in-text tags; 54 issue(s) fill 3 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo. |
| Ready to present | ⚠️ partial | A maze with movement, objective, chasing enemy and game over can be shown and the paper is nearly whole, but several stories are unbuilt, no automated tests exist, and §7 and the template quote block remain. |

**Issues under no story, without points:** 1: #103. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 17 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #103. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §7 AI Usage is one paragraph naming ChatGPT; add what it drafted, a fraction per artifact (proposal, prototype, diagrams), how each was verified, and any AI use in code; Template text remains: the quote block above §0 ("Delete the quote blocks and every 〈bracket〉 before submitting") must go before the Word conversion; §5 still says "before submitting the proposal, we will need to confirm" the run steps; the README now covers the maze level, so delete that sentence; §4 Project Implementation still holds editing notes (#82 widget line, "we will need to repeat those tests"); replace them with the tested result or the open question; §1 background and §3 cite no sources, and §8 lists only [1]-[3]; cite sources there and add them to §8.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop to main — all Sprint 4 text and the README; main last changed 11/18 PST; branch issue-96-Update-4-6-in-proposal: 3 commits not in develop; merge by PR or delete.

**To do in Sprint 4:**

1. Confirm in a fresh clone, following `prototype/README.md`, that the maze, chase and game over work, and leave the prototype working in the repository.
2. Keep `prototype/tests/manual-test-results.md` current with a test and result for each acceptance criterion, add game over (#49), and link #103 in §4 with an `sp:`.
3. For the Final paper (Dec 20) write §7 with a fraction per artifact and how each was verified, and delete the template quote block and editing notes.
4. Rewrite the §4 work-item table and every `#N` in §4 prose as typed refs such as `feature:#40` and `task:#41`.
5. Say plainly in the paper which features remain unbuilt (#39, #44, #45, #52, #75), close #49 and close #95-#97 when the paper is final.
6. Add citations to §1 and §3 claims, list them in §8, and merge develop into main so `main` holds the paper.

[↑ Back to all groups](#groups)

## About this page

This page checked Sprint 3 readiness (proposal §0–§4 and one working slice) from Nov 8 to Nov 19; those editions, and the Sprint 2 cards before them, are in this file's git history. The harness in your Actions tab still checks the repository rules on every pull request.
