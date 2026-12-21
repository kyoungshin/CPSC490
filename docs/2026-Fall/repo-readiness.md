# Group repository status: Sprint 4 readiness (the whole paper, §0–§8, and a fully functional prototype)

## Word export check (Dec 20): fix these in `proposal.md`

You submitted the Preview (Sun Nov 29) and the Final (Sun Dec 20) as Word files made from `proposal/proposal.md`. I converted every group's `proposal.md` (both `main` and `develop`) with pandoc and the course converter, using the command in [README §3](https://github.com/kyoungshin/CPSC490#3-the-proposal-proposalproposalmd). All 20 convert without errors. The table below lists what still comes out wrong in Word, on the branch with your fuller proposal, as each repository stood on the evening of Dec 20.

**Two groups still have the old converter: G13 and G18. As of Dec 20, seventeen groups have the current one: G02, G03, G04, G05, G06, G07, G08, G09, G10, G11, G12, G14, G15, G16, G17, G19 and G20** (G01 runs its own edited copy). Since Nov 18, [`proposal/to-word.lua`](https://github.com/kyoungshin/CPSC490/blob/main/proposal/to-word.lua) scales every picture to fit the page: at most 6.5 in wide and 8.5 in tall, aspect ratio kept. With an older copy, a tall diagram runs off the bottom of the page. Copy it, and [`proposal/reference.docx`](https://github.com/kyoungshin/CPSC490/blob/main/proposal/reference.docx), into your `proposal/` folder, replacing your old copies. Then run the README command again.

**〈placeholders〉:** the converter warns about any 〈…〉 left outside the guidance quotes, and Word prints it as typed. The whole paper is due, so none may remain. Nineteen groups have none left as of Dec 20; G11 still has some in §4.

**Fix the paper in `proposal.md`, not in Word.** Don't fix the Word file by hand: change `proposal.md` and convert again. Only image adjustment is allowed in Word.

| Group | Branch | Converter in your repo | What comes out wrong in Word |
|---|---|---|---|
| G01 | `main` | Your own edited copy (it adds a text style for table cells) | Clean. If you take a later course update of `to-word.lua`, carry your edit over. |
| G02 | `develop` | Current | Clean. |
| G03 | `develop` | Current, but `reference.docx` is missing: add it | Clean. |
| G04 | `develop` | Current | Clean. |
| G05 | `develop` | Current | Clean. |
| G06 | `develop` | Current | Clean. |
| G07 | `main` | Current | Clean. |
| G08 | `develop` | Current | Clean. |
| G09 | `develop` | Current | Clean. |
| G10 | `main` | Current | The Abstract has no heading in Word: `## 0. Abstract` sits directly under the `Date:` line. Put an empty line above it. |
| G11 | `main` | Current | 〈…〉 in §4. |
| G12 | `develop` | Current | Clean. |
| G13 | `develop` | Old copy: replace it | Clean. |
| G14 | `main` | Current | Clean. |
| G15 | `develop` | Current | Clean. |
| G16 | `main` | Current | Clean. |
| G17 | `main` | Current | Clean. |
| G18 | `develop` | Old copy: replace it | Clean. |
| G19 | `develop` | Current | Clean. |
| G20 | `develop` | Current, but `reference.docx` is missing: add it | Clean. |

> [!IMPORTANT]
> **New (Nov 20): this page now checks Sprint 4 readiness.** Every group has had its Sprint 3 review and is in Sprint 4. Sprint 4 asks for the same three rules of thumb, taken to the finish: **finalize `proposal.md` as the whole paper, §0–§8, more than 50 pages** without the Appendix, and **complete the prototype so it is fully functional**. You run Sprint 4 on the board as usual, and I grade it on the same five rubric lenses; this page is a readiness check, not your sprint grade. Find your group's card below: it says what's missing and what to do, in order.
>
> **The marks now measure against the Sprint 4 bar.** Rule 2 used to ask for §0–§4 and now asks for the whole paper; rule 3 used to ask for one working slice and now asks for the complete prototype. A mark can read lower than in the last edition with nothing in your repository having gone backwards.

**CPSC 490 · Fall 2026 · swept Dec 20, 10:21 PM PST.** Earlier editions are kept in this file's git history.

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
| [G01](#g01) BGAF | Mon Nov 30 | ⚠️ | ✅ | ✅ 49 | 7 | ✅ 56 | ⚠️ | ⚠️ | ⚠️ |
| [G02](#g02) Linux Larpers | Mon Nov 30 | ⚠️ | ⚠️ | 30 | 9 | 39 | ⚠️ | ✅ | ❌ |
| [G03](#g03) California | Mon Nov 30 | ⚠️ | ⚠️ | 39 | 9 | 48 | ⚠️ | ⚠️ | ⚠️ |
| [G04](#g04) Epic Engineers | Mon Nov 30 | ⚠️ | ⚠️ | ✅ 93 | 12 | ✅ 105 | ⚠️ | ✅ | ⚠️ |
| [G05](#g05) Fighting Mongooses | Mon Nov 30 | ⚠️ | ⚠️ | ✅ 47 | 8 | ✅ 55 | ⚠️ | ✅ | ❌ |
| [G06](#g06) GapWise | Mon Dec 7 | ⚠️ | ⚠️ | ✅ 54 | 12 | ✅ 66 | ⚠️ | ✅ | ⚠️ |
| [G07](#g07) Mighty Morphins | Mon Dec 7 | ⚠️ | ⚠️ | ✅ 72 | 7 | ✅ 79 | ⚠️ | ✅ | ⚠️ |
| [G08](#g08) Crime Busters | Mon Dec 7 | ⚠️ | ✅ | ✅ 52 | 7 | ✅ 59 | ⚠️ | ✅ | ⚠️ |
| [G09](#g09) Sigma Squad | Mon Dec 7 | ⚠️ | ⚠️ | 41 | 8 | 49 | ⚠️ | ✅ | ⚠️ |
| [G10](#g10) Team Jiddak | Mon Dec 7 | ⚠️ | ⚠️ | ✅ 50 | 11 | ✅ 61 | ✅ | ✅ | ⚠️ |
| [G11](#g11) 5 Guys | Wed Dec 2 | ⚠️ | ⚠️ | 39 | 4 | 43 | ⚠️ | ⚠️ | ⚠️ |
| [G12](#g12) ACJMM | Wed Dec 2 | ⚠️ | ⚠️ | ✅ 48 | 9 | ✅ 57 | ⚠️ | ✅ | ⚠️ |
| [G13](#g13) BYKX | Wed Dec 2 | ⚠️ | ⚠️ | 15 | 2 | 17 | ⚠️ | ⚠️ | ❌ |
| [G14](#g14) G14 | Wed Dec 2 | ⚠️ | ✅ | ✅ 60 | 4 | ✅ 64 | ⚠️ | ✅ | ⚠️ |
| [G15](#g15) HIBBI-01 | Wed Dec 2 | ⚠️ | ⚠️ | 34 | 1 | 35 | ⚠️ | ✅ | ❌ |
| [G16](#g16) G16 | Wed Dec 9 | ⚠️ | ✅ | ✅ 53 | 10 | ✅ 63 | ⚠️ | ✅ | ⚠️ |
| [G17](#g17) G17 | Wed Dec 9 | ⚠️ | ⚠️ | ✅ 46 | 5 | ✅ 51 | ⚠️ | ✅ | ❌ |
| [G18](#g18) G18 | Wed Dec 9 | ⚠️ | ⚠️ | 40 | 7 | 47 | ⚠️ | ⚠️ | ⚠️ |
| [G19](#g19) G19 | Wed Dec 9 | ⚠️ | ⚠️ | ✅ 66 | 6 | ✅ 72 | ⚠️ | ✅ | ⚠️ |
| [G20](#g20) G20 | Wed Dec 9 | ⚠️ | ⚠️ | ✅ 73 | 3 | ✅ 76 | ⚠️ | ⚠️ | ⚠️ |

- **Rule 1 met:** 0 of 20 (none).
- **Epic or story links outside §2:** 5 of 20 (G03 7, G04 1, G05 11, G11 2, G12 2). Epics and stories are cited in §2 only. Each card lists them.
- **Issues under no story that carry no `sp:`:** 19 of 20 (G02 12, G03 20, G04 1, G05 19, G06 5, G07 11, G08 18, G09 1, G10 7, G11 1, G12 13, G13 35, G14 8, G15 6, G16 1, G17 3, G18 7, G19 7, G20 1). An issue can stand without a story, but then it carries its own points. Each card lists them.
- **Issues under no epic that `proposal.md` doesn't link anywhere:** 14 of 20 (G01 2, G03 23, G04 7, G06 2, G07 1, G08 7, G11 8, G12 6, G13 7, G14 1, G15 3, G16 1, G18 1, G20 1). Each card lists them.
- **Whole paper §0–§8 complete:** 4 of 20 (G01, G08, G14, G16).
- **Past 45 pages in §0–§4:** 13 of 20 (G01, G04, G05, G06, G07, G08, G10, G12, G14, G16, G17, G19, G20).
- **Past 50 pages in §0–§8, without the Appendix:** 13 of 20 (G01, G04, G05, G06, G07, G08, G10, G12, G14, G16, G17, G19, G20).
- **Template text 〈…〉 still in the paper:** 1 of 20 (G11).
- **Prototype complete, working and tested:** 1 of 20 (G10).
- **Ready to present both today:** 0 of 20 (none).

**What changed since the last edition:**

- **This edition is each repository as it stood on the evening of Sun Dec 20, the day the Final paper was due.** All 20 repositories changed since Dec 16. I re-read 19 of them against `main` and `develop`; G07 keeps its earlier card, with new page numbers only.
- **Page counts (real Word pages, cover and Appendix not counted):** thirteen groups are now past both bars, more than 45 pages in §0–§4 and more than 50 in all: G01, G04, G05, G06, G07, G08, G10, G12, G14, G16, G17, G19 and G20. On Dec 16 four groups were past the first bar and six past the second. The count is taken on the branch with the fuller paper, so a paper that is only on `develop` is counted there.
- **Overall marks that moved:** G08's paper (rule 2) is now done: the template block is gone, Goal 3 has its requirements and acceptance criteria, and §6 holds the CPSC 491 plan (PRs #119–#122). G04's chain (rule 1) went from done to gaps: a story link now sits in §4 instead of §2, and seven new issues are not linked. G03 and G19 moved from "no" to "partly" on being ready, because no template prompts are left in G03's paper and G19 wrote §3, the §4 specs and implementation, §5 and §6.
- **Section marks that moved up:** G02 (§4 Implementation), G03 (§4 Implementation, §7, §8), G05 (§4 Diagrams, §6, §8), G06 (§4 Planned activities), G09 (§1.2), G10 (§4 Environment, §4 Planned activities, §6, §7), G11 (§1.1, §4 Specs, §4 Design, §8), G17 (§1.1, §1.2, §2, §4 Implementation, §6, §7, §8), G18 (§4 Design, §4 Diagrams, §4 Implementation) and G19 (§3, §4 Specs, §4 Implementation, §5, §6). No section mark went down.
- **Released to `main`:** G10 (PR #129), G14 (PR #221) and G16 (Release 0.7, PR #181). For G14 and G16 the fuller paper is now on `main`. G14 then merged a feature PR (#222) straight into `main`, and G16's PR #182, which brings `main` back into `develop`, is still open.
- **`develop` not released to `main`:** G02, G03, G04, G05, G06, G08, G09, G12, G13, G15, G18, G19 and G20. For these groups `main`, the default branch, does not hold the finished paper. The Nov 19 rule is a release from `develop` to `main` at the end of the sprint.
- **Open, not merged, so it does not count:** G02 (#160, #161, #162), G03 (#106), G04 (#216), G05 (#72), G06 (#107), G09 (#138, #167, #168), G12 (#203), G13 (#163), G18 (#109), G19 (#130) and G20 (#111).
- **New issues not linked from `proposal.md`:** G01 #456; G03 #121, #123, #125, #127 and #129; G04 #204–#207, #212 and #213; G05 #110; G06 #98, #102, #104 and #106; G08 #116, #117 and #123–#125; G11 #114; G12 #200 and #202; G14 #184, #188–#191 and #199–#202; G16 #161, #163, #170, #173 and #175–#177; G18 #107.
- **CI:** `develop` is green for every group that has one (G12's latest run was still running at the sweep; the run before it was green). `main` is red at the Repository harness job for G02, G05 and G06, the same as on Dec 16.
- **Word export:** G19 now has the current converter, so two groups still have the old one (G13 and G18). G03, G17 and G19 cleared their 〈…〉 text; only G11 still has some, in §4. G10's Abstract lost its heading in Word. The table at the top of this page has the result for every group.

<a name="groups" id="groups"></a>

## Your group

Each card covers the three rules and the Word export, using the best of `main` and `develop` (the branch is named), and ends with a numbered to-do list in the order to do it.

<a name="g01" id="g01"></a>

### G01 · BGAF: Hyperliquid order book reconstruction and backtesting (SNX-4)

*Pipeline that rebuilds Hyperliquid order books from SNX-4 data, validates them, and backtests strategies behind a gate.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/LeDuy23/CPSC490-G01-BGAF)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 56): more than 45 pages in §0–§4 (now 49) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**From my Nov 27 email:** Every section is complete and drafted. Please trim the paper down by many pages, by consolidating and de-duplicating, to something like 50 pages.

**Start here:** Link #456 and #453 from the proposal and remove the double-counted `sp:` on #89 or #118; those are the only chain gaps left.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 14 of 15 stories have child issues (#58 is dropped and has none); 253 of 255 issues linked from the proposal. Task #456 and sub-task #453 (Dec 18 AI-usage revisions, closed by PRs #455 and #454) are not linked from the proposal; Closed Sprint 2 task #89 carries `sp: 1`, so its child #118 (`sp: 1`) is double counted; Merged PR #438 (README name fix) has no `Closes #N`; PRs #455, #458 and #460 do; Closed sub-tasks #112 and #151 (Sprint 2 and 3) have no assignee; Old PRs without `Closes #N` (#126, #57, #38, #37, #29) and three early direct commits on main. |
| 2. Paper §0–§8 (`main`, 49 of 45+ pages in §0–§4, 7 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: The §2 objective status table, the §6 hours table and the §5 deliverables table sit beside real prose; they do not replace it. |
| 3. Prototype complete | ⚠️ partial | DuckDB storage, cleaning, `replay.py` (one market's book from an L4 snapshot), `gate.py`, report metrics, look-ahead refusal, L2 snapshot loader; front end shows L1-L4 views, depth chart, replay and backtest tabs on synthetic data. Not built or not tested yet: Validation match rate (#25), a book rebuilt and run on real data, strategies and results (#28) moved to CPSC 491; front end runs on fixtures only. CI: Latest main run (Dec 18) green: Repository harness and Prototype job (Python install and pytest) passed. The front end has its own `frontend.yml`, not in my data. Tests: 174 Python tests per §5 (storage, cleaning, replay, gate, report, backtest); front-end `*.test.ts(x)` for book, depth, filters, replay, workspace and `dataContract.test.ts`. |
| 4. Word export (`main`) | ⚠️ partial | 383 issue citation(s) become small in-text tags; 253 issue(s) fill 6 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ⚠️ partial | Whole paper §0–§8 is on `main` and main CI is green, but the prototype runs on synthetic data, with no validation match rate and no book rebuilt from real data. |

**Issues outside your epics, not linked yet:** 97 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 2 of them aren't linked anywhere yet: #453, #456. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** PRs #455, #458 and #460 merged on `main`: 21 passages rewritten by the team, eleven corrected, and §7 now credits the team's own writing; §0, §3, §5 and §8 are unchanged; the edits touch §1, §4 design summaries, §6, §7 and the Appendices, all still real prose; Repeated passages between the §4 design summaries and the Appendices can still be consolidated; I am not asking for more text; §5–§8 are at the length I set; do not add more there.

**Merge first** (it doesn't count until it's in `develop` or `main`): Branch 271 and branch 272-readme-demo: one commit each not in main; merge or delete.

**Still open as of the Final (Dec 20):**

1. Link #456 and #453 from `proposal.md` (§7 or an Appendix) so every Sprint 4 issue is linked.
2. Remove `sp:` from #89 or #118 so the points are counted once.
3. Confirm `frontend.yml` is green on `main` and keep `main` green; the prototype must still run from a fresh clone.
4. Merge or delete the two unmerged branches (271 and 272-readme-demo) so `main` is the one version of the repository.
5. Before CPSC 491 starts, list the validation match rate (#25) and the real-data rebuild as the first tasks in §6, and update `prototype/README.md` and §5 with any code you add.
6. Put `Closes #N` in every PR from now on; keep fixing text in `proposal.md`, not in the Word file.

[↑ Back to all groups](#groups)

<a name="g02" id="g02"></a>

### G02 · Linux Larpers: Distributed signal capture for multi-node analysis

*ESP32 nodes capture Wi-Fi and Bluetooth metadata, stored and shown on a dashboard to identify recording devices.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/eliThomass/CPSC490-G02-Linux-Larpers)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 39): more than 45 pages in §0–§4 (now 30, about 16 to go) and 5–6 pages for §5–§8 (now 9); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PRs #160-#162 into `develop`, then merge `develop` into `main` so the paper and a green CI are on `main`.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 6 of 15 stories have child issues (#16, #45, #46, #48, #49, #57); 9 stories (#51-#55, #58-#61) have none. Nine of 15 user stories have no child issues; break each into feature, task, sub-task on the board; Tasks #148-#155 hang straight under epic #20, carry `sp:` and are not linked in the proposal; open #149 and #152 have no assignee; 22 tasks carry `sp:` under a story or pointed task (double counting): #118, #95, #92, #91, #86, #84 ; Child issues #17, #18 and #139 have no assignee; six meeting issues (#101, #80, #79, #72, #70, #6) have no type label; [task:#6], [task:#17] and [task:#18] use the wrong type for the issue; PRs #3, #4, #5, #14 lack `Closes #N`; one early direct commit on `main` and `develop`; every Sprint 4 PR has one. |
| 2. Paper §0–§8 (`develop`, 30 of 45+ pages in §0–§4, 9 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §1.2 is three bullets and a table; §4 'Specification and design documents' is a table beside two summary paragraphs; §2 uses bullets with refs. |
| 3. Prototype complete | ⚠️ partial | FastAPI `/health`, `/observations`, scanners and sessions, `GET /devices` on PostgreSQL via Compose; Angular device list page (#140); ESP32 `main.cpp` is a skeleton with no capture. Not built or not tested yet: Wi-Fi and Bluetooth capture (1.1, 1.2), identification, location, real-time updates (Goal 3); no ESP32 observation reaches the dashboard. CI: Develop run Dec 20 green: Prototype job ran Python install and pytest on the backend. Main run Dec 15 is still red: Prototype job green, Repository harness failed at 'Run gates'. Angular and ESP32 are not built in CI. Tests: Backend `test_main`, `test_observations`, `test_observation_model`, `test_restart`, `test_scanners_sessions`, `test_devices`; Angular `device-list.spec.ts` and `app.spec.ts` are not run in CI. |
| 4. Word export (`develop`) | ✅ done | 57 issue citation(s) become small in-text tags; 42 issue(s) fill 5 table(s) in Appendix A. |
| Ready to present | ❌ not ready | The newest paper is only on `develop` and §1.2 is thin; the prototype shows API storage and a device list, with no capture on hardware, and `main` CI is red. |

**Issues under no story, without points:** 12: #25, #75, #99, #101, #104, #105, #117, #119, #130, #132, #136, #145. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** PR #159 rewrote §4 Planned activities by component (ESP32, backend, database, analysis, dashboard, environment) with the built state of each; implementation is now told there, not under its own heading; PR #158 expanded §1.1 into a table plus prose on existing tools and cites [7]-[20]; §8 lists all twenty; §1.2 is still bullets and a table; write each problem as a full paragraph with the evidence for it; PRs #160 (§7 fractions), #161 (§6 estimates) and #162 (specs and design detail in §4) are open; until they merge, §7 gives no fractions; Grow §0–§4 further: summarize each epic's spec (scope, functional and non-functional requirements, open questions) in prose; `main` still holds the older paper.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #160 (open, develop): §7 AI fractions per artifact (#153); PR #161 (open, develop): §6 estimates and milestones (#154); PR #162 (open, develop): specs and design detail in §4 (#149); Branch develop: PRs #156-#159 and the rewritten §1.1, §3, §4 are not in `main`; `main` CI is red.

**Still open as of the Final (Dec 20):**

1. Merge PRs #160, #161 and #162 into `develop` once CI is green, then merge `develop` into `main` so the finished paper is on `main`.
2. Open the red `main` run (step 'Run gates'), fix it, and keep CI green on both branches.
3. Write §1.2 as one full paragraph per problem with the evidence for it, and grow the spec summaries in §4 (scope, requirements, open questions).
4. Create child issues for stories #51-#55 and #58-#61, remove `sp:` from the 22 tasks, assign #17, #18, #139, #149 and #152, and move #148-#155 under a story.
5. Link #148-#155 and epic #20 from §4, and type the six meeting issues, before CPSC 491 starts.
6. Before CPSC 491 starts, get one ESP32 observation onto the dashboard through the API, with a test per acceptance criterion.
7. Add a CI job that builds `prototype/dashboard` and the firmware so the Angular specs actually run.

[↑ Back to all groups](#groups)

<a name="g03" id="g03"></a>

### G03 · California: Three AIs and Literate Programming

*Transcribe a handwritten equation, generate code and a training dataset, and train a model in a notebook.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/eccortes4/CPSC490-G03-California)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 48): more than 45 pages in §0–§4 (now 39, about 7 to go) and 5–6 pages for §5–§8 (now 9); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Add §7 fractions and rewrite §1.2 and Planned Activities as prose, then merge PR #106 and develop into main.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 5 of 13 stories have child issues; 8 stories (#30, #31, #33, #35, #36, #37, #45, #47) have none. Eight of 13 user stories have no child issues; break each into feature, task, sub-task on the board; 34 issues are not linked from the proposal, including new #121, #123, #125, #127, #129 and Sprint 4 tasks #105-#115; 23 carry no type label; Open #105, #110, #111, #113, #115, #118, #119, #121, #125 have no assignee; #115, #121, #123, #125, #127, #129 have no Sprint milestone; Story refs #32, #34, #35, #36, #48 and #50 are cited in §4; story refs belong in §2 only; 23 standalone issues lack `sp:` or a Sprint milestone, including #123, #127 and #129; PRs #81 and #77 lack `Closes #N`; one direct commit on main and develop; PR #106 is still open on develop. |
| 2. Paper §0–§8 (`develop`, 39 of 45+ pages in §0–§4, 9 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Link tables in place of prose: §2 is a bullet list with refs; §4 'Specification and design documents' (five rows, two summarized) and 'Planned Activities' (ten rows, no prose) are tables; §1.2 is a two-row table. |
| 3. Prototype complete | ⚠️ partial | Transcriber with recognizer and verifier, dataset generation, SQLite storage (#101), dataset viewer notebook (#92), PyTorch training with loss curve, plotting, and a pipeline notebook. Not built or not tested yet: Code generation and round-trip check (Objectives 1.4, 1.5 planned only), raw human text (#86), workbook output (Goal 4); #87 and #84 open (PR #106). CI: Develop run Dec 20 green: harness and Prototype job ran Python install and pytest on team code. Main's last run (Oct 27) is old and holds none of the work. Tests: `tests/` has transcriber, recognize, verifier, pipeline, train, plot_equation and database tests; none for dataset generate or display. |
| 4. Word export (`develop`) | ⚠️ partial | 50 issue citation(s) become small in-text tags; 37 issue(s) fill 3 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo. |
| Ready to present | ⚠️ partial | Whole paper is on `develop` with no template prompts left, but §7 has no fractions and §1.2, Specs and Planned Activities are thin; `main` holds none of it, and Goal 4 is unbuilt. |

**Epic and story links outside §2:** 7 on `develop`: `[story:#50]` in §4, `[story:#36]` in §4, `[story:#35]` in §4, `[story:#34]` in §4, `[story:#48]` in §4, `[story:#32]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 20: #1, #20, #24, #42, #53, #68, #75, #85, #89, #102, #103, #107, #127, #129, #2, #39, #55, #60, #65, #97. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 25 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 23 of them aren't linked anywhere yet: #42, #53, #68, #71, #75, #85, #89, #91, #94, #100, #102, #105, #110, #111, #113, #115, #127, #129, #39, #41, and more. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §7 is now a per-person list of tools, tasks and verification (PR #116); add roughly what fraction of each artifact was AI-assisted and write it as prose; §1.2 is still a two-row table with no paragraph; write each problem with the evidence for it. §1 stays short; §4 now has long prose on the transcriber, verifier, planned code generation, data set, plotting and training (PRs #117-#128); the template prompts are gone; Specs: only two of five documents are summarized; add scope, requirements and criteria for the rest. Planned Activities is a table; write it as prose ending in refs; §6 is the CPSC 491 plan with hours and sprint prose; state its assumptions. §8 is clean, but [19] is cited after [20] and [21].

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #106 (open, develop): database creation, `database_stored.py` and tests, closes #67; Branch develop: transcriber, training, database, notebooks, specs, §4-§7; merge into main, which has none of it; Branches docs/sprint-3-review and feature/34-database-creation: six commits each not in develop.

**Still open as of the Final (Dec 20):**

1. Add to §7 roughly what fraction of each artifact was AI-assisted, and write it as prose beside the per-person list.
2. Write §1.2 as a paragraph per problem and §4 Planned Activities as prose ending in refs; summarize the three specs not yet summarized and add the reason for each tool in Environment.
3. Delete the `login.py` template text at the end of `prototype/README.md` and add tests for dataset generate and display.
4. Merge PR #106, then merge develop into main with CI green so main holds the paper and prototype.
5. Create child issues for the eight stories without breakdown; assign #105, #110, #111, #113, #115, #118, #119, #121, #125; set milestones, type every issue and give standalone issues `sp:`.
6. Link #121, #123, #125, #127, #129 and #105-#115 from §4, and move the story refs cited in §4 (#32, #34, #35, #36, #48, #50) to §2.
7. Before CPSC 491 starts, plan Objectives 1.4 and 1.5 (code generation, round-trip check) and Goal 4 as the first builds in §6.

[↑ Back to all groups](#groups)

<a name="g04" id="g04"></a>

### G04 · Epic Engineers: Polymarket PNL and trader profitability analytics

*Compute profit and loss per Polymarket wallet from SonarX Polygon data, rank traders, and show them on a dashboard.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/Bryancostco/CPSC490-G04-EpicEngineers)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 105): more than 45 pages in §0–§4 (now 93) and 5–6 pages for §5–§8 (now 12); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #216, delete the template quote blocks in §5-§7, then merge develop into main so the finished paper is on main.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 12 of 12 stories have child issues (feature, task, sub-task); 120 issues in total. Story ref #35 is cited in the §4 dashboard text; story refs belong in §2 only; Seven issues are not linked from the proposal: #191 (no `sp:`), and new #204-#207, #212, #213; Branches 55-pnl-calculation-spec, pnl-pipeline-rewrite and trader-ranking-rewrite have 3 commits each not in develop; merge or delete; PR #4 (Sprint 1 team README) has no `Closes #N`; every Sprint 4 PR has one, and there are no direct commits on main or develop. |
| 2. Paper §0–§8 (`develop`, 93 of 45+ pages in §0–§4, 12 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §1.1 and §1.2 each hold a table beside prose paragraphs; the §6 hours table and the §7 fraction table sit beside prose. None stands in for prose. |
| 3. Prototype complete | ⚠️ partial | Pipeline from extract to FIFO PNL, ROI and PNL ranking, win rate and behavior metrics, SQLite results; FastAPI rankings API; leaderboard and wallet pages on a 151-wallet synthetic dataset. Not built or not tested yet: No run on live SonarX rows (credentials pending); validation against 25 wallets (1.4), top-100 comparison (2.3) and the 3-second load check not done. CI: Develop run Dec 20 green: Prototype job ran Python install and pytest on team code (276 passed, 1 skipped per §5.1); main's last run (Nov 9) is older. Live-Snowflake test is skipped without credentials. Tests: Unit test files under `tests/unit/`: positions, PNL, rankings, metrics, extract, API, leaderboard, wallet lookup, pipeline, demo dataset and its pages; integration smoke test skipped. |
| 4. Word export (`develop`) | ✅ done | 145 issue citation(s) become small in-text tags; 115 issue(s) fill 6 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The paper is complete on develop except template quote blocks, and the prototype runs on demo data, not live SonarX data; main still holds the older code and paper. |

**Epic and story links outside §2:** 1 on `develop`: `[story:#35]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 1: #191. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 28 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #191, #204, #205, #206, #207, #212, #213. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5, §6 and §7 still carry the template's quote-block guidance above the real text; delete it before the Word export; §5 names the deliverables and the prototype, and §5.1 is a user manual with install, test and run steps and the expected test result; keep it in step with the code; §7 was re-measured from the repository and records the team's own rewrites of specs and designs (PRs #209, #210, #214, #215); §4 now holds a data source specification (PR #211) beside the rewritten PNL, ranking, data model and sequence sections; PR #216 (final review fixes) is open; The finished paper is on develop only; main still holds the template §5-§7 because develop was not merged. §5–§8 need no more length.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #216 (open, develop): final review fixes in §3, §5.1, §7 and the dashboard questions; Branch develop: all Sprint 4 paper and prototype work; merge into main; Branches 55-pnl-calculation-spec, pnl-pipeline-rewrite, trader-ranking-rewrite: three commits each not in develop; merge or delete.

**Still open as of the Final (Dec 20):**

1. Merge PR #216 and delete the template quote blocks in §5-§7 of `proposal.md`.
2. Merge develop into main so main CI runs the finished code and the finished paper, and leave `prototype/` working in the repository.
3. Move the story ref #35 out of §4, link #191, #204-#207, #212 and #213 in §4, and give #191 `sp:`.
4. Merge or delete the three stale branches (55-pnl-calculation-spec, pnl-pipeline-rewrite, trader-ranking-rewrite).
5. Before CPSC 491 starts, get SonarX credentials, run `python src/app/run_pipeline.py` on real rows and show one wallet's PNL; keep §5 saying the demo uses fixtures until then.
6. Add a test or measurement for the 3-second page load and a test per acceptance criterion of the Goal 3 specification.

[↑ Back to all groups](#groups)

<a name="g05" id="g05"></a>

### G05 · Fighting Mongooses: WILS, whale identification and location system

*Detect whale calls with an AI model and locate them from hydrophone recordings.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 55): more than 45 pages in §0–§4 (now 47) and 5–6 pages for §5–§8 (now 8); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Delete the front-matter template blocks in `proposal.md`, then merge develop into main so main CI runs the finished work.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 3 of 14 stories have child issues; #10-#13, #16, #18 and #96-#100 have none. Eleven of 14 user stories still have no child issues; break each into feature, task, sub-task; Tasks #101, #102, #110 and seven older tasks hang directly under epics, and five tasks sit under other tasks; `sp: 3` on #50 sits under story #15 (double counting); 11 epic and story refs sit in §4; 19 standalone tasks carry no `sp:`; #110 is not linked in the proposal; #67 and #56 have no assignee; PR #72 is still open on develop; every merged PR has `Closes #N`; main holds none of the work. |
| 2. Paper §0–§8 (`develop`, 47 of 45+ pages in §0–§4, 8 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ⚠️ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Planned activities is still a long issue-link table, with a prose paragraph and per-goal CPSC 491 plans beside it; §6 is a table with no assumptions paragraph. |
| 3. Prototype complete | ⚠️ partial | Locator: TDOA direction and distance, 20-scenario and 288-case sweeps, interactive demo, call saving; detector train, detect and evaluate scripts; Postgres schema and seed in `db/init/`. Not built or not tested yet: Detector has no test files in the repo and is not tied to the locator; database holds no data and nothing connects to it; boat-noise story #12 and #11 open. CI: Develop is green: harness and Prototype job ran Python install and pytest on team code. Main is still red at the harness `Run gates` step; its last run is from Nov 8 and it holds none of the new work. Tests: `prototype/tests/` test_tdoa, test_locate, test_save_call, test_speed_of_sound, test_scenarios (locator only, 49 tests per §5); detector and `db/init/` untested. |
| 4. Word export (`develop`) | ✅ done | 90 issue citation(s) become small in-text tags; 63 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ❌ not ready | Develop holds a nearly complete paper and a tested locator, but main still holds the skeleton with red CI, template text remains, and the detector is untested and unconnected. |

**Epic and story links outside §2:** 11 on `develop`: `[epic:#8]` in §4, `[story:#10]` in §4, `[story:#11]` in §4, `[story:#12]` in §4, `[story:#13]` in §4, `[story:#96]` in §4, `[story:#97]` in §4, `[story:#98]` in §4, `[story:#99]` in §4, `[story:#100]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 19: #57, #61, #66, #67, #68, #87, #107, #109, #110, #23, #47, #58, #63, #69, #70, #71, #81, #84, #86. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** The template quote blocks and the 〈bracket〉 instruction in the front matter above §0 remain; delete every one; §5's first paragraph still says the prototype runs the end-to-end workflow; §4 and §5 say the detector, locator and database are not connected. Correct it and add a Goal 1 paragraph; §6 now covers the detector, locator and database with hours, but states no assumptions or build order in prose; add a short paragraph; §8 is complete and numbered [1]-[13], but [13] is cited fourth; renumber in order of first citation; §4 describes three detector test files, but none is under `prototype/tests/`; §6 lists committing them as the first task.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #72 (open, develop): fills proposal §4, branch `fill-section-4-proposal.md`, 4 commits not in develop; Branch develop: full paper, tests, database schema; release it into main, where CI is red; Branch task/81-fill-abstract: 4 commits not in develop; merge or delete.

**Still open as of the Final (Dec 20):**

1. Delete the front-matter template quote blocks and 〈…〉 instruction in `proposal/proposal.md`, then merge develop into main and fix the harness `Run gates` failure on main.
2. Correct §5's first paragraph to match the prototype, add a Goal 1 paragraph, and add a short assumptions paragraph to §6; renumber §8 in order of first citation.
3. Commit the detector tests described in §4 under `prototype/tests/`, add database tests, and connect detector output to the locator and the database before CPSC 491 starts.
4. Create child issues under stories #10-#13, #16, #18, #96-#100; move tasks #101, #102, #110 and the older epic-level tasks under a story; remove `sp:` from #50.
5. Give the 19 standalone tasks an `sp:` value, link #110 in the proposal, and assign #67 and #56.
6. Merge or close PR #72 and the branch `task/81-fill-abstract`; make every paper fix in `proposal.md`, not the Word file.

[↑ Back to all groups](#groups)

<a name="g06" id="g06"></a>

### G06 · GapWise: LLM study assistant with adaptive weak-spot tracking

*Turns a student's notes into practice questions and tracks per-concept mastery and forgetting to target weak spots.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/Joshbolus/CPSC490-G06-GapWise)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 66): more than 45 pages in §0–§4 (now 54) and 5–6 pages for §5–§8 (now 12); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Release develop to main by PR so the fuller paper and the green prototype are on the default branch, then finish the §7 last row.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 9 of 17 stories have child issues; #14, #18, #19, #21, #29, #31 have none (#5, #6 are old closed leftovers). Feature PRs close stories directly (#39 for #21, #53 for #18, #54 for #19, #56 for #29); no feature, task or sub-task between; Eleven issues created since Sprint 2 are not linked in the proposal: #43, #49, #51, #58, #60, #83, #93, #98, #102, #104, #106; Tasks #104, #102, #100 have no Sprint milestone; #93 and #81 have no assignee; standalone #106 and #98 have no `sp:`; Story #48 has no `sp:`; stories #5, #6 have no `sp:`; stories #16, #17, #24, #26, #48 are open under past-due sprints; Epic refs sit in §1.2 on main (six); develop is clean; PR #107 is open and develop is not released to main. |
| 2. Paper §0–§8 (`develop`, 54 of 45+ pages in §0–§4, 12 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: none; §4 Planned activities is now prose on CPSC 491 work; §4 Implementation and Requirements Traceability tables sit beside their prose. |
| 3. Prototype complete | ⚠️ partial | `run_demo.py` takes a notes file through document processing, concept extraction and question generation (template mode, no API key); `app.py` serves a Flask homepage. Not built or not tested yet: Flask pages beyond the homepage, accounts, SQLite storage, mastery, selector and grader in the demo, live LLM mode, reminders UI, #31 user study, response-time check. CI: Develop is green: the Repository harness and the Prototype job (Install and test, Python) both pass on team tests. Main is still red at the harness gates step; its last run is Dec 8. Tests: 13 team pytest files on develop (processor, concepts, questions, selector, mastery, forgetting, grader, override, calendar, timer, app); JS flashcards test not in CI. |
| 4. Word export (`develop`) | ✅ done | 19 issue citation(s) become small in-text tags; 19 issue(s) fill 2 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Develop holds a fully drafted paper and a green-CI command-line demo, but §7 has an unfinished row, main is red and behind, and SQLite and the adaptive loop are not built. |

**Issues under no story, without points:** 5: #48, #106, #5, #6, #98. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 2 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 2 of them aren't linked anywhere yet: #106, #98. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §7: the last table row still says three teammates' own work and Figures 1 and 2 are "being confirmed"; replace it with tool, share and verification; §4 specs: the three milestone specs read as narrative; add per-goal non-functional requirements and open questions beside the Requirements Traceability table; §8 is numbered [1]-[8], but [4] and [7] are cited in §1 before [1]; renumber in order of first citation; §5.7 and the Prototype README say mastery, selector and grader are not connected to the demo; keep §5 and README in step with the code; Most §1, §2 and §4 changes are on develop only; main still holds the earlier paper.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #107 (open, develop): updates §4 specs and planned activities, closes #106; Branch develop: paper and prototype are well ahead of main, where CI is red; release by PR; Branches 100-final-proposal-changes (9 commits), task-specs-and-planned-activities-rewrite, feature/section-specs-expansion, feature/14-document-upload: merge or delete.

**Still open as of the Final (Dec 20):**

1. Finish the last §7 row (the three teammates' own work and Figures 1 and 2) with tool, share and verification; renumber §8 in order of first citation.
2. Add per-goal non-functional requirements and open questions to the §4 specs, next to the Requirements Traceability table, and keep every fix in `proposal.md`.
3. Wire `mastery_tracker.py`, `question_selector.py` and `grader.py` into `run_demo.py` and the Flask app, with a test per acceptance criterion; update `prototype/README.md`.
4. Release develop to main by PR with `Closes #N` so main CI runs the finished work, and fix the harness gates failure on main.
5. Link #43, #49, #51, #58, #60, #83, #93, #98, #102, #104, #106 with typed refs in §4, and add Sprint milestones and assignees to #104, #102, #100, #93, #81.
6. Create child issues under stories #14, #18, #19, #21, #29, #31; add `sp:` to #48 and #106, #98; merge PR #107 and delete the stale branches.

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

**Still open as of the Final (Dec 20):**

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

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 59): more than 45 pages in §0–§4 (now 52) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge the #29 filter branch and build filters #30-#31 and marker selection #27 with tests: they are the open stories that keep the prototype from being fully functional.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 8 stories have child tasks. Seven tasks created since Sprint 2 are not linked in the proposal: #100, #113, #116, #117, #123, #124, #125; Tasks #17 and #20, under stories #15 and #16, are cited only in §6; §4 must link every task; Thirteen standalone tasks carry no `sp:` (#49, #62, #79, #80, #83, #89, #95, #97, #100, #116, #117, #124, #125); #123 has no assignee; Tasks #66, #68-#70 and #95 hang straight under epics; #45 and #46 have no Sprint milestone; Tasks #27, #30, #31 are open under Sprint 3 and Sprint 4; develop is ahead of main and not yet released. |
| 2. Paper §0–§8 (`develop`, 52 of 45+ pages in §0–§4, 7 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: none; §4 is prose with typed refs at the end of each part; §6 uses one hours table per goal, which is fine. |
| 3. Prototype complete | ⚠️ partial | Flask and Leaflet map of 353 mapped records from three cities: city and type filters, grouped markers, popups, radius around a map center, frequency table and category bar chart. Not built or not tested yet: Filters #30-#31 and marker selection #27 still open; #29 is closed but its branch is unmerged; confirm the `chart_browser.js` check runs in CI. CI: Develop is green: harness and Prototype job ran Install and test (Python) on team tests; Node steps skipped. Main last ran Nov 17 and was green, but holds the older code. Tests: Nine team pytest files (normalize, load_db, area_filter, crime_frequency, app routes, multi-city map, geocoding) plus `tests/chart_browser.js`. |
| 4. Word export (`develop`) | ✅ done | 90 issue citation(s) become small in-text tags; 54 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The paper on develop is complete and the map with radius, summaries and chart runs from a fresh clone with tests, but filter and marker stories are open and develop is not released. |

**Issues under no story, without points:** 18: #100, #116, #124, #125, #6, #7, #45, #46, #47, #49, #62, #79, #80, #83, #89, #95, #97, #117. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 24 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #100, #113, #116, #123, #124, #125, #117. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4 now carries full requirements, non-functional requirements, acceptance and open questions for Goals 1 to 3; the earlier Goal 3 gap and the front-matter template block are gone; §6 Goal 1 and Goal 3 hours still read "provisional until confirmed by their owners", and Goal 2 covers one contributor; state final owners and hours; §7 reports about 100% ChatGPT-drafted proposal prose and ends with "will review before merge"; state the real shares and the review that was done; A stray "go" sits before the title line at the top of `proposal.md`; delete it. §8 sources are listed but [5] is cited before [3]; Most of these sections exist on develop only; main still holds the earlier paper.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop is ahead of main (#94-#122); release to main by PR is still pending; Branches for the Goal 3 expansion (2 commits) and docs/expand-final-proposal (1 commit) are not in develop; merge or delete; Branch feature/29-search-filter-controls (1 commit): search and filter controls, not in develop although #29 is closed; Branches 83-update-prototype-readme, feature/word-to-lua (4 commits each) are not in develop; merge or delete.

**Still open as of the Final (Dec 20):**

1. Merge `feature/29-search-filter-controls`, then build filters #30-#31 and marker selection #27 with a test per acceptance criterion, and confirm `tests/chart_browser.js` runs in CI.
2. Release develop to main by PR with `Closes #N` so the finished paper and prototype are on the default branch before CPSC 491 starts; delete the four stale branches.
3. Link #100, #113, #116, #117, #123, #124, #125 in §4, cite #17 and #20 in §4, and add `sp:` to the thirteen standalone tasks; assign #123.
4. Confirm the §6 hours and owners for Goals 1 and 3 with their owners and drop the "provisional" wording; widen Goal 2 beyond one contributor.
5. Rewrite §7 with the real AI share per artifact and the review that was done, replacing "will review before merge"; delete the stray "go" before the title.
6. Re-parent #66, #68-#70, #95 under stories, add Sprint milestones to #45 and #46, and move #27 to a current sprint.

[↑ Back to all groups](#groups)

<a name="g09" id="g09"></a>

### G09 · Sigma Squad: Vehicle Maintenance Logger

*A web app that records vehicle service history and recommends next service by mileage rules.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 49): more than 45 pages in §0–§4 (now 41, about 5 to go) and 5–6 pages for §5–§8 (now 8); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Rewrite §4.8 in the team's own words with the remaining-work prose, then merge PRs #167 and #168 and release develop to main.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 10 of 11 stories have child issues; new story #158 (accounts and sign-in) has none and no Sprint milestone. Five task refs (`[task:#59]`, `[task:#49]` four times) remain in §3 on develop; work items belong in §4; `sp:` sits under pointed parents on #144, #137, #135, #129, #122, #120, #115, #112, #111, #101 and #57 (double counting); #91, reopened under story #33, is not linked in the proposal; standalone #162 has no `sp:`; #59 hangs off epic #28, and #101, #112, #122 hang off task #49; nine more tasks sit under other tasks; Main still carries 80 misplaced epic and story refs and is behind develop; develop is not released. |
| 2. Paper §0–§8 (`develop`, 41 of 45+ pages in §0–§4, 8 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: none; the planned-activities table is gone. §6 is one hours table with Dependencies, Risks and Stretch features as short lists. |
| 3. Prototype complete | ⚠️ partial | Vehicle selection, service-record API and CRUD, manual entry and CSV import, dashboard with edit, delete and nickname, mileage window, four status labels, Due Soon, Due Now and Overdue alerts, five-scenario validation. Not built or not tested yet: Stories #36 and #38 still open; #158 accounts and sign-in not built, so vehicles are not scoped to a user; #91 TypeScript tests open. CI: Develop is green: the harness and the Prototype job ran Install and test for both Node and Python. Main is green but its last run is Dec 2 and it is behind develop. Tests: Eight pytest files (APIs, label rule and recalculation, engine, intervals, alerts, five scenarios), `smoke_test.py` and six `tests/ui/*.test.js` page tests. |
| 4. Word export (`develop`) | ✅ done | 175 issue citation(s) become small in-text tags; 85 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Develop has a near-complete paper and a green-CI prototype with alerts and end-to-end tests, but §4 planned activities is unfinished, accounts are unbuilt and main is behind. |

**Issues under no story, without points:** 1: #162. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** §4.8 replaced the table with prose, but opens with a quote block that asks for a rewrite in the team's own words; rewrite it and delete the block; §4.8 describes finished proposal and board work; the remaining CPSC 491 work is only in §5 and §6, so add the remaining-work paragraphs to §4; PRs #167 (rewritten introduction) and #168 (related-work authorship) are open on develop; merge them or the text does not count; §7 gives a 10% figure for the original draft but names no share for the prototype code or tests; add shares and verification; §5 first paragraphs predate the measured results and user manual added below them; make them consistent. Main still holds the older paper.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #167 (open, develop): rewrites §1 Introduction's case study; PR #168 (open, develop): related-work authorship, task #153; PR #138 (open, develop): Sprint 4 review skeleton `docs/sprint-reviews/sprint-4.md`; Branch develop is ahead of main; release by PR with `Closes #N`; Seven feature branches (59, 98, 106, 125, 126, 137, 146-154) are not in develop; merge or delete.

**Still open as of the Final (Dec 20):**

1. Rewrite §4.8 in the team's own words, delete its quote block, and add paragraphs on the remaining CPSC 491 work, each ending in typed refs.
2. Merge PRs #167 and #168 so the rewritten introduction and related work are in develop, then release develop to main by PR with `Closes #N`.
3. Close stories #36 and #38 once each acceptance criterion has a passing test; build #158 accounts and sign-in, or state in §5 that it waits for CPSC 491.
4. Add prototype code and test shares and the verification used to §7, and make §5's opening paragraphs agree with the measured results beneath them.
5. Move the five task refs out of §3, remove `sp:` from the eleven tasks listed under pointed parents, link #91, and add `sp:` to #162.
6. Give #158 child issues and a Sprint milestone; delete or merge the seven stale branches and PR #138.

[↑ Back to all groups](#groups)

<a name="g10" id="g10"></a>

### G10 · Team Jiddak: StableScope, stablecoin wash-trading detection (sponsor SNX-3)

*Graph and anomaly-detection pipeline that flags wash trading in stablecoin transfers, with an investigation dashboard.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/Alexander-Sanchez2/CPSC490-G10-Team_Jiddak)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 61): more than 45 pages in §0–§4 (now 50) and 5–6 pages for §5–§8 (now 11); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Expand §1 Introduction; it is the one section still three short paragraphs while every other section is written.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 14 of 14 stories have child issues; #28, #29, #30 and #55 have only §4 writing tasks; all 63 issues linked from the proposal. Stories #28, #29, #30, #55 have only §4 writing tasks (#103, #104, #114, #108), no feature or task that builds the dashboard; Features #100, #112 and tasks #123, #126 hang straight under an epic, and none carries `sp:`; story #33 hangs under task #46; Task #83 carries `sp:1` under story #27 (double counting); #126 also has no Sprint milestone; #73, #74 have none; Wrong-kind refs: `[task:#3]` is untyped, `[task:#69]` is an epic, `[task:#88]`, `[task:#100]`, `[task:#112]` are features; #90 is bare; PRs #118 to #122 merged with no `Closes`, four of them straight into `main`; #125, a paper PR, also went into `main` while `develop` exists; Standalone tasks #77, #67 and #6 have no `sp:`. |
| 2. Paper §0–§8 (`main`, 50 of 45+ pages in §0–§4, 11 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Tracked Task Issues is still a list of issue links with one-line descriptions, and a second, empty `Planned Activities` heading sits above it; the §5 Deliverables bullets sit beside the prose. |
| 3. Prototype complete | ✅ done | All three goals on main: network model with cycle search, six rules plus anomaly model with explained risk scores and a validation report, and a Streamlit dashboard to search, inspect and trace wallets. Not built or not tested yet: FR-9 public cases not run (`data/cases.csv` empty); precision at 20 waits for reviewers; dashboard not reviewed in a browser end to end; SonarX extraction and Parquet are not in. CI: main and develop green on the latest runs; the Prototype job ran Install and test (Python) on team code on both, and Repository harness passes. Tests: Goal 1: two test files; Goal 2: seven; Goal 3: six, some driving the real page; 253 pass; plus the course `test_login.py`. |
| 4. Word export (`main`) | ✅ done | 91 issue citation(s) become small in-text tags; 79 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The prototype is on main with green CI and tests for all three goals, and §6 and §7 are now written; §1 Introduction is still thin. |

**Issues under no story, without points:** 7: #6, #67, #77, #100, #112, #123, #126. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** `main` and `develop` now carry the same paper (PRs #124, #125, #127, #129); no 〈…〉 left anywhere in §0-§8; §1 Introduction is still three short paragraphs; add the research question, the approach in brief, what each later section covers, and citations; §4 Planned Activities is now prose (SonarX extraction, public cases, review sheet, browser check) and Hardware and Skills are paragraphs; delete the empty second `Planned Activities` heading; §6 is now the CPSC 491 plan with hours, assumptions and risks; §7 gives a share and a check per artifact; §8 is numbered in order and every source is cited; §5 Deliverables bullets still list a leaderboard, SQL scripts and Parquet files the prototype lacks; align them with the prose below. Epic acceptance criteria stay in `docs/specs/` only.

**Merge first** (it doesn't count until it's in `develop` or `main`): branch feat/69-goal1-network-model-prototype: 2 commits not in develop; merge or delete; no open PRs; develop is not ahead of main.

**Still open as of the Final (Dec 20):**

1. Expand §1 Introduction with the research question, the approach in brief, a map of the later sections and citations, so it matches the depth of §1.1 and §1.2.
2. Align the §5 Deliverables bullets with what exists (no leaderboard, SQL scripts or Parquet files yet) and remove the empty second `Planned Activities` heading in §4.
3. Fix the chain before CPSC 491 starts: move #100, #112, #123, #126 under a story, drop `sp:` from #83, retype the refs for #3, #69, #88, #100, #112.
4. Keep the prototype working: run the dashboard once in a browser, add one documented public case to `data/cases.csv`, fill the review sheet, delete `docs/specs/example-spec.md`.
5. Merge or delete `feat/69-goal1-network-model-prototype`, and send later changes to `main` through `develop` by PR with `Closes #N`.

[↑ Back to all groups](#groups)

<a name="g11" id="g11"></a>

### G11 · 5 Guys: Marathon Tracker

*Phone app records a marathon runner's GPS to Firebase; spectators follow on a web page; pace and finish-time prediction.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/markachavez2003-lab/CPSC490-G11-5Guys)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 43): more than 45 pages in §0–§4 (now 39, about 7 to go) and 5–6 pages for §5–§8 (now 4); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Build posts (#63, #74) with tests so stories #30 and #31 can close; the Goal 2 spec and every acceptance criterion are already written.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 6 of 6 stories have child issues (#28-#33); 52 of 61 issues linked from the proposal; stories #32 and #33 closed, #28-#31 still open. Not linked from `proposal/proposal.md`: #89, #94, #95, #96, #97, #100, #105, #109, #114 (all created from Sprint 2 on); Stories #30 and #31 are cited in §4 (Goal 2 spec); epics and stories belong in §2 only. About 45 feature and task refs sit in §1, §3, §5 and §6; `develop` is still the login scaffold; PRs #111, #113, #115 merged straight into `main` while `develop` exists; Features #63, #71, #74 are open with no merged PR; #63 and story #30 have no Sprint milestone; #112 has no milestone and carries `sp:2` under task #9; Standalone task #114 has no `sp:`; one old direct commit (`.github` scaffold) on main and develop. |
| 2. Paper §0–§8 (`main`, 39 of 45+ pages in §0–§4, 4 in §5–§8) | ⚠️ partial | ⚠️ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Template text 〈…〉 still in the header block (4). Link tables in place of prose: §4 Planned activities is a retrospective list of sprint paragraphs ending in issue refs, with the template's note about CI gates still above it; the §4 documents index still has two 〈…〉 rows. |
| 3. Prototype complete | ⚠️ partial | Expo app: runner GPS to Firestore every 5 seconds, a spectator screen showing a run's route and latest position, simulated pace, and an offline finish-time prediction checked against historical races (PR #111). Not built or not tested yet: Posts (#63, #74) and the spectator web page; route map (#71) only partly; pace in `App.js` is simulated; prediction not wired to GPS; stories #28-#31 open. CI: main green on the latest run; the Prototype job ran Node install and test (jest) and Python install and test on team code. develop is green but holds only the login scaffold. Tests: Jest: `__tests__/App.test.js`, `tracking.test.js`, `spectator-view.test.js`; pytest: `prediction/test_pace.py`, `test_finish_time.py`; none for posts. |
| 4. Word export (`main`) | ⚠️ partial | 160 issue citation(s) become small in-text tags; 54 issue(s) fill 4 table(s) in Appendix A; 4 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ⚠️ partial | Phone GPS to Firestore to a spectator screen runs with tests, but posts are unbuilt and template text, a thin §0, §1 and §7 remain. |

**Epic and story links outside §2:** 2 on `main`: `[story:#30]` in §4, `[story:#31]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 1: #114. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 20 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 8 of them aren't linked anywhere yet: #94, #96, #114, #89, #95, #97, #105, #109. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §0 now covers Goals 1-3 and §1.1 is prose plus a pros-and-cons table, but the template quote blocks under the title, §0 and §1 are still in `proposal.md`; delete them; §4 still holds template text: the "Diagrams belong in this section" prompt, two 〈…〉 rows in the documents table and a note about `example-spec.md`; Goals 1-3 specs and the design prose are written; §4 Planned activities mostly describes finished sprints; add a paragraph on the work left for CPSC 491: posts, route map, wiring `finish_time.py` to recorded GPS; §7 contradicts itself: the opening says none of the proposal was written by AI, while members disclose AI use; give one share per artifact and how each was checked; §8 has nine entries that match §1.1, but [5] is cited before [2]-[4]; renumber in order of first citation.

**Merge first** (it doesn't count until it's in `develop` or `main`): no open PRs; PRs #111, #113 and #115 are merged into `main`; branch develop - stale login scaffold, behind main; bring it up to date or retire it.

**Still open as of the Final (Dec 20):**

1. Build posts (#63, #74) and finish the route map (#71) with a test per acceptance criterion and `Closes #N` in each PR, so stories #30 and #31 can close in the repository CPSC 491 inherits.
2. Delete every template quote block, the "Diagrams belong in this section" prompt, the two 〈…〉 rows and the CI-gate notes from `proposal/proposal.md`, then add the remaining work to §4 Planned activities.
3. Make §7 consistent: one share per artifact (paper, prototype code, tests) and how each was verified; renumber §8 in order of first citation.
4. Link #89, #94-#97, #100, #105, #109, #114 as typed refs in §4; move the [story:#30] and [story:#31] refs to §2 and the work-item refs out of §1, §3, §5, §6.
5. Wire `prediction/finish_time.py` to recorded GPS, fill the placeholder READMEs, keep env files out of git, and settle `develop`.

[↑ Back to all groups](#groups)

<a name="g12" id="g12"></a>

### G12 · ACJMM: Explainable 6G Waveform Classification

*Python app that finds signal peaks in 6G captures, classifies waveform and modulation, and explains the decision.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/CharlesSinde/CPSC490-G12-ACJMM)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 57): more than 45 pages in §0–§4 (now 48) and 5–6 pages for §5–§8 (now 9); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Open the develop-to-main release PR; main is still the login scaffold while develop holds the prototype and the paper.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 10 of 16 stories have child issues; #67, #69, #70, #71, #84, #95 have none; 71 of 91 issues linked. Stories #67, #69, #70, #71, #84, #95 have no child feature, task or sub-task; Not linked from the proposal on develop, created since Sprint 2: #202, #200, #195, #192, #183, #172, #165, #163, #158, #157, #147, #103, #95; `[story:#66]` and `[story:#67]` are cited in §3; stories belong in §2 only. `[task:#67]` is a story; #169, #164, #162 are sub-tasks; #88, #97 features; Tasks #172, #192 (under epic #60) and #163 (under epic #58) hang under an epic; #192 carries `sp:3`; #190 and #161 carry `sp:` under a story; Stories #70 and #71 have no assignee or Sprint milestone; #103 and #186 are untyped, and #103 has no assignee or milestone; Standalone tasks with no `sp:`: #202, #200, #195, #193, #188, #183, #168, #147; #200 and #195 also have no Sprint milestone. |
| 2. Paper §0–§8 (`develop`, 48 of 45+ pages in §0–§4, 9 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. |
| 3. Prototype complete | ⚠️ partial | CLI and GUI run peak picking, channelizer, calibration with Unknown abstention, Captum attribution, transformer AMC, and a waveform family gate that returns Unknown for tones and chirps. Not built or not tested yet: Re-classifier stories #70, #71; channelizer not called by any entry point; OTFS/AFDM family score fixed at 0; GUI and CLI parity not tested; low-SNR tones and chirps misrouted. CI: develop: latest run still in progress at the sweep, the earlier completed run green; Prototype job ran Install and test (Python) on team code. main is the 10-16 login scaffold, green. Tests: 16 files in `prototype/tests/`: peak pickers, channelizer, calibration, attribution, CLI, OFDM, training, transformer, modulation, family gate; 149 tests pass per §5. |
| 4. Word export (`develop`) | ✅ done | 131 issue citation(s) become small in-text tags; 73 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The CLI and GUI pipeline runs from develop with tests; §4 Environment, specs, §1.2 and §6 hours are thin, and main is still the scaffold. |

**Epic and story links outside §2:** 2 on `develop`: `[story:#66]` in §3, `[story:#67]` in §3. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 13: #202, #85, #100, #103, #112, #147, #168, #176, #183, #188, #193, #195, #200. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 16 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 6 of them aren't linked anywhere yet: #202, #95, #103, #183, #195, #200. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 is a dated CPSC 491 plan with dependencies, assumptions and the five remaining family-gate items, but still no estimated hours per work package; add an hours column; §4 Environment and resources names Python libraries without reasons; add why MATLAB, PyTorch, Captum and h5py, how large the data is, and who provides it; §4 specs: Goals 1 to 3 now have requirement and open-question paragraphs; Goal 4 handoffs lack acceptance criteria and Goal 5 has no spec paragraph; §1.2 P2 is still one sentence; expand it into a paragraph with issue refs, as P3 now is; New since the last edition: family-gate results and tests, GUI and CLI test cases (#195), the Goal 4 XAI text, the §4 application flow and a Conclusion under §6; PR #203 (open) is for #202.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #203 (open, develop) - adds the Conclusion to `proposal/proposal.md` (#202); branch develop - real prototype and paper; main is the 10-16 scaffold, release it; branches Application-Structure (5 commits), docs/team-documentation, docs/200-Rewrite-Section-4-AppFlow, docs/202-conclusion: not in develop; merge or delete.

**Still open as of the Final (Dec 20):**

1. Open the develop-to-main release PR so main carries the prototype and the paper; main is still the login scaffold from Oct 16.
2. Add an hours column to the §6 work packages, a reason per tool in §4 Environment, and a spec paragraph with acceptance criteria for Goals 4 and 5.
3. Link #202, #200, #195, #192, #183, #172, #165, #163, #158, #157, #147, #103, #95 as typed refs in §4 and move the `[story:#66]` and `[story:#67]` refs out of §3.
4. Add children to stories #67, #69, #70, #71, #84, #95, assign #70 and #71 with a Sprint milestone, type #103 and #186, drop `sp:` from #161 and #190, re-parent #172, #192, #163 under a story.
5. Call the channelizer and family gate from one CLI path, check it on a fresh clone, and make `prototype/README.md` match; merge or delete the four stale branches.
6. Expand §1.2 P2 into a paragraph and merge PR #203 with its `Closes` line.

[↑ Back to all groups](#groups)

<a name="g13" id="g13"></a>

### G13 · BYKX: A.M.I.Y.A. Assignment Motivation Assistant

*Windows desktop app (Python core, JavaScript UI) for assignments, suggested deadlines, progress and reminders.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/ktnwin/CPSC490-G13-BYKX)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 17): more than 45 pages in §0–§4 (now 15, about 31 to go) and 5–6 pages for §5–§8 (now 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Fix the README run path and run it from a fresh clone, then merge persistence (#57) so a saved assignment survives a restart.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 9 of 11 stories have child issues (#19-#27); #32 and #33 have none; 84 of 106 issues linked, 34 closed; stories #19-#26 still open. Tasks #57, #61, #62 are closed but their PRs #145, #147, #148 were closed unmerged; PR #163 (open, develop) is the only change waiting; #93, #94, #124 have no Sprint milestone; #13 has no assignee or milestone; stories #32 and #33 have no assignee; #139, #125 (3 assignees), #130, #129, #127, #126, #123, #122 (2), #111 and #107 (4) break one-assignee-per-issue; Not in proposal since Sprint 2: #159, #158, #157, #131, #124, #113, #107; refs #139, #137, #136, #130, #129, #127 are bare, #119 has a wrong URL; 35 standalone tasks carry no `sp:`, for example #159, #158, #157, #131, #130; merged PR #150 has no Closes. |
| 2. Paper §0–§8 (`develop`, 15 of 45+ pages in §0–§4, 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4 Planned Activities is a 21-row issue table plus one-line task sentences; §1.1 is a table whose four prose paragraphs are still inside an HTML comment. |
| 3. Prototype complete | ⚠️ partial | Electron, React and Vite UI (`prototype/A.M.I.Y.A.ui/`: dashboard, course and task modals, hourly schedule, progress bar) plus an IPC bridge to the Python core; sample data resets on restart. Not built or not tested yet: Local storage and persistence (#57), edit/delete and confirmation (#61, #62; branches unmerged), suggested deadline and override, reminders; stories #19-#26 open. CI: develop green on the latest run; the Prototype job ran Node install and test and Python install and test. main is unchanged since Nov 14 and green. Tests: `A.M.I.Y.A.ui/test/dataPayloads.test.js` (node --test) and `A.M.I.Y.A.core/tests/TestAssignments.py`, whose name does not match pytest discovery. No UI component tests. |
| 4. Word export (`develop`) | ⚠️ partial | 102 issue citation(s) become small in-text tags; 84 issue(s) fill 5 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ❌ not ready | The UI shell runs on sample data, but nothing persists, most stories are open, and §6, §7 and §4 implementation are unwritten. |

**Issues under no story, without points:** 35: #122, #123, #125, #126, #127, #129, #130, #137, #142, #157, #158, #159, #8, #10, #11, #12, #13, #15, #31, #32, and more. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 25 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #157, #158, #159, #107, #113, #124, #131. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §1.1: the four paragraphs comparing Reclaim.ai, Lifestack.ai, MyStudyLife and Muse are still inside an HTML comment; remove the markers and check them against §8; §6 Timeline lists this fall's sprints, the wrong content. Write the CPSC 491 plan: objectives as tasks, hours, build order, assumptions; §7 AI Usage reads "None as of this moment." Disclose tools, tasks, share per artifact and how the team verified output; §4 Environment gives no reason per tool; specs are short summaries; no Implementation section; §5 omits how to run; §1.2 is very short; §8 has four sources; §4 Diagrams: wireframes are now PNG images with captions for two figures (PR #155 merged); add context, architecture, ER, data flow and class diagrams with prose on decisions.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #163 (open, develop) - final adjustments: generated architecture, context, class and deployment diagrams; branches Task/57-structured-local-data, Task/62-confirmation-intercept, task/61-edit-delete-buttons: unmerged commits behind closed PRs; branches task/122, task/126, 123, task/141, final-adjustments: unmerged diagram and §4 writing; develop is ahead of main (not released).

**Still open as of the Final (Dec 20):**

1. Fix the `prototype/README.md` run path (`amiya-ui` should be `A.M.I.Y.A.ui`) and run the steps from a fresh clone.
2. Build local persistence (#57) and edit/delete with confirmation (#61, #62) from the unmerged branches, merged with `Closes #N`, so a saved assignment survives a restart.
3. Rename `TestAssignments.py` to `test_assignments.py` and add UI tests, one per acceptance criterion in `docs/specs/specs-G1.md` to `specs-G3.md`.
4. Remove the HTML comment around the §1.1 paragraphs, merge PR #163, link #159, #158, #157, #131, #124, #113, #107 as typed refs, and give #93, #94, #124 a milestone.
5. Rewrite §6 as the CPSC 491 plan and §7 as a real AI disclosure; add §4 Environment reasons and an Implementation section before CPSC 491 starts.
6. Release develop to main, and carry specs, the ER design and class diagrams into §4 prose.

[↑ Back to all groups](#groups)

<a name="g14" id="g14"></a>

### G14 · G14: Cyber Sandbox (Cyber Squad)

*Offline PySide6 desktop sandbox where beginners investigate and contain simulated malware, with AI-generated scenarios.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/jvillacorte/CPSC490-G14-Cyber-Squad)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 64): more than 45 pages in §0–§4 (now 60) and 5–6 pages for §5–§8 (now 4); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Pick the first CPSC 491 story (response controls #32 or the action log #38), build it from its design with tests in a PR with `Closes #N`.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 18 of 18 stories have child issues (feature, task, sub-task); epics #22 and #23 sit above them; 138 of 147 issues linked. No Sprint milestone on stories #24, #26-#28, #30-#41, on about 40 Sprint 4 children (#136-#175, minus #140) and on #114, #115; `sp:` remains on #99, a task under story #25; points belong on the story only; Nine issues are not linked from the proposal: #184 and the eight created Dec 20 (#188-#191, #199-#202); #88, #92, #177 and #184 have no assignee; #184, #177, #91 and #92 are untyped, and #177, #91, #92 are cited as tasks; Feature PR #222 merged straight into `main` and `main` has direct commits while `develop` exists; §1 cites task #113. |
| 2. Paper §0–§8 (`main`, 60 of 45+ pages in §0–§4, 4 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 "Specification and design documents" opens with a link table, but each document then gets a prose summary; planned activities are prose with refs. |
| 3. Prototype complete | ⚠️ partial | PySide6 start menu loads a sample or JSON scenario; Files, Processes, Network and System log tabs, terminate/close with confirmation, one scripted malware event. Not built or not tested yet: Malware behaviors, response and lifecycle controls (#32), NRP.ai generation, loader beyond JSON, action log #38, report, hints: specs and designs only (PRs #198, #209, #220). CI: main 3a24543 and develop 2856f59 both green; Prototype build & tests ran the Python install and tests on team code. Tests: 5 test files plus `conftest.py` in `prototype/tests/`: scenario model, loader, simulation engine, scenario generator, UI (Qt offscreen); none for unbuilt stories. |
| 4. Word export (`main`) | ✅ done | 222 issue citation(s) become small in-text tags; 143 issue(s) fill 5 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The paper is complete on `main` and the prototype runs a tested slice on green CI, but most stories are specified and designed, not built. |

**Issues under no story, without points:** 8: #140, #177, #184, #13, #88, #91, #92, #134. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 14 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #184. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** `main` now holds the fuller paper: §4 gained a worked example, a requirements and design narrative, figure explanations and summaries of the new loader, NRP.ai and malware specs; §5 now states plainly what the four views do and what is still planned, and agrees with the prototype; §3 and §2 were extended too; §6 (19 tasks, hours, five phases) is unchanged and still names owners by account handle; use role names; §7 now gives a 20-25% overall estimate and separates Mermaid from AI tools; add a fraction and a check per artifact; §4 Planned activities still mixes Sprint 2 history with Sprint 4 work; keep a short record and describe the remaining spring work.

**Merge first** (it doesn't count until it's in `develop` or `main`): No open PRs. `main` holds the fuller `proposal.md` and three later commits; merge `main` into `develop`.

**Still open as of the Final (Dec 20):**

1. Build the first story from the new designs (malware behaviors #146, response controls #32 or the action log #38) in `prototype/` with a test per acceptance criterion, before CPSC 491 starts if possible.
2. Add Sprint milestones to the stories and Sprint 4 children, give #88, #92, #177 and #184 one owner, remove `sp:` from #99, and link #184 and #188-#202 in §4.
3. Merge `main` into `develop`, then keep continuous work on `develop` and release to `main` at sprint end, with no direct commits.
4. Replace account handles in §6 with roles, add per-artifact fractions and checks to §7, and shorten the Sprint 2 history in §4 Planned activities.
5. Keep §4 Implementation and the `prototype/README.md` run steps in step with the code as each view or behavior lands.

[↑ Back to all groups](#groups)

<a name="g15" id="g15"></a>

### G15 · HIBBI-01: ECS game engine and game demo

*C++ OpenGL 3.3 entity-component-system engine plus a game demo to measure performance on old hardware.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/Isaiah714/CPSC490-G15-HIBBI-01)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 35): more than 45 pages in §0–§4 (now 34, about 12 to go) and 5–6 pages for §5–§8 (now 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Build a first playable slice of the game demo (enemies, #26) in `prototype/game/`, since the demo and four stories have no code yet.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 4 of 8 stories have child issues (#30, #31, #32, #33); #26-#29 have none; 56 of 61 issues linked. Stories #26, #27, #28, #29 (game demo) still have no child feature, task or sub-task; Not linked from `proposal/proposal.md`: #119 (now closed), #117, #115, #43; the Planned activities table uses plain `#N` links, only 10 typed refs; Tasks #115 (under #33), #46 and #101 (under #32) carry `sp:` under a story; Standalone #117, #94, #80, #78, #76, #74 have no `sp:`; #94, #80 and #43 are untyped; #43 has no Sprint milestone; Epics #24 and #25 and #44 have no assignee; stories #26-#30, #32, #33 each have 2 assignees. Every recent PR closes an issue. |
| 2. Paper §0–§8 (`develop`, 34 of 45+ pages in §0–§4, 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4 "Planned activities" is a 57-row table with no prose; §1.2 and §2 keep a table and a bullet list beside the prose. |
| 3. Prototype complete | ⚠️ partial | CMake project (SDL3, Assimp, ImGui, GLM) in `prototype/engine/` and `prototype/game/`: ECS core, transform, mesh and camera components, orbit camera, renderer, model loader, loop cycle. Not built or not tested yet: Game demo stories #26-#29 (headers only in `prototype/game/include/`), multiplatform proof (#31), lighting (#93), texture parser (#97, branch unmerged), editor (#33, branch unmerged). CI: develop 5a51027 green; Prototype job detected CMake, installed graphics libraries, configured, built C++ and ran Tests (CMake). `main` is older (Nov 12). Tests: README names target `test_engine_components` (`tests/test.cpp`, basic ECS checks); no tests for camera, renderer, model loading or game code. |
| 4. Word export (`develop`) | ✅ done | 91 issue citation(s) become small in-text tags; 66 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ❌ not ready | The engine builds and a basic ECS test passes, but no game demo exists; §4 design, planned activities and §5-§8 are not paper quality. |

**Issues under no story, without points:** 6: #117, #74, #76, #78, #80, #94. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 34 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 3 of them aren't linked anywhere yet: #117, #43, #119. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4: `## Implementation` is a level-2 heading, so Diagrams, Specs and Planned activities fall outside §4 in the converted paper; make it `###`; §6 is a 2-row table (two objectives, no assumptions); write the full CPSC 491 plan: every §2 objective, hours, milestones, build order, assumptions; §5 is two paragraphs but does not name the repository, say what the prototype demonstrates today, or how to run it; §7 names ChatGPT and Gemini with tasks and verification but gives no fraction per artifact; §8 now lists 11 sources and §1.1 cites them, but ten are bare URLs with access dates; add author, title and publisher to each; §4 design: system context and components exist; add data model, data flow, decisions with rejected alternatives and what is not designed.

**Merge first** (it doesn't count until it's in `develop` or `main`): branch 97/Texture-Parser - 3 commits not in develop (#97); branch 33-objective-24-implement-visual-editor... - 4 commits not in develop (#33); `develop` holds the fuller paper and prototype; `main` is a month older, so release `develop` to `main`.

**Still open as of the Final (Dec 20):**

1. Build a first playable slice of the game demo (enemies #26, on the new loop cycle) in `prototype/game/` with a test per acceptance criterion, as the first CPSC 491 step.
2. Change `## Implementation` to `### Implementation`, fix the 〈…〉 title in `prototype/README.md`, merge the texture parser (#97) and the editor branch (#33), and release `develop` to `main`.
3. Create child issues under stories #26-#29, remove `sp:` from #115, #101 and #46, give standalone issues `sp:`, and link #117, #115, #43 and #119 with typed refs.
4. Write §6 as the CPSC 491 plan for every §2 objective with hours and assumptions; extend §5 and §7 with a fraction per artifact; add author and title to the §8 URLs.
5. Replace the Planned activities table with prose and add data model, data flow and decisions with rejected alternatives to the §4 design.

[↑ Back to all groups](#groups)

<a name="g16" id="g16"></a>

### G16 · G16: BridgeWatch, real-time cross-chain bridge exploit detection (SNX-3)

*Monitors cross-chain bridge vaults, learns normal outflow, and alerts on drains with measured false alarms.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/garybs16/CPSC490-G16-Neuroprosthetic)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 63): more than 45 pages in §0–§4 (now 53) and 5–6 pages for §5–§8 (now 10); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #182, then link the seven December issues (#161-#177) in §4 so the chain is complete on both branches.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 9 stories have child issues; closed story #5 has none; 72 of 79 issues linked. Seven issues created Dec 16-18 are not linked from `proposal/proposal.md`: #161, #163, #170, #173, #175, #176, #177; Standalone #176 (diagram of how a change reaches main) has no `sp:`; Closed story #5 still has no child issues; Open PR #182 (merge `main` back into `develop` after Release 0.7) is not merged; branch `173-orbit-caption` has a commit not in `develop`. |
| 2. Paper §0–§8 (`main`, 53 of 45+ pages in §0–§4, 10 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: Table 9 indexes the specs and design doc, Table 11 is the CPSC 491 schedule and Table 12 the objective status; each is backed by prose, so no section depends on a table alone. |
| 3. Prototype complete | ⚠️ partial | Detector, SQLite store, Ethereum poller, SonarX source and cross-check, five-hack replay, false-alarm evaluation, Slack notifier, FastAPI API, dashboard, demo mode, figure script. Not built or not tested yet: No live SonarX stream; SonarX false-alarm count (#123) not run, access ended; both-sides check (#120) and stretch #19 not done; replay met target on 3 of 5. CI: main 0af3192 (Release 0.7) and develop 1ba439e both green; Prototype job ran Install and test (Python) on team code. Tests: Seven files in `prototype/tests/`; new `test_acceptance_criteria.py` (PR #162) maps tests to Objectives 2.2, 2.3, 3.1; others cover detector, live loop, baseline, pipeline, SonarX. |
| 4. Word export (`main`) | ✅ done | 125 issue citation(s) become small in-text tags; 72 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Paper is complete on `main` and the prototype runs in four modes on green CI with criterion tests; the SonarX false-alarm count and two replay misses remain. |

**Issues under no story, without points:** 1: #176. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 27 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #176. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** Release 0.7 put the Final paper on `main`: the result charts, D7 and D8 diagrams and dashboard screenshots now sit in §4 with captions and prose; §5 now reports the user test (#122), the SonarX cross-check (#136) and states that the SonarX false-alarm count (#123) was not run; §4 and Table 12 agree; §7 now says which parts Claude Code drafted, the one pull request done in another tool, and that a teammate reviewed each against commits and code; Table 12 is dated Nov 30; refresh it for the December tests (#162) and the dashboard poll fix (#164) so it matches `main`; Seven December issues (#161-#177) are not linked yet; cite each beside the figure or test it produced.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #182 — merge `main` back into `develop` after Release 0.7; changes `proposal.md`, `story-points.json`; branch 173-orbit-caption - 1 commit not in develop (#173 is closed).

**Still open as of the Final (Dec 20):**

1. Link #161, #163, #170, #173, #175, #176 and #177 in §4 of `proposal.md`, each beside the test or figure it produced, and give #176 an `sp:`.
2. Merge PR #182 so `develop` and `main` carry the same paper, and delete the stale `173-orbit-caption` branch or merge its commit.
3. Refresh Table 12 in §6 so the objective status includes the December tests and the dashboard poll fix, and agrees with §5.
4. Fix the Harmony and Ronin replay misses (#97) and add a test for the dashboard changes in `prototype/tests/`, before CPSC 491 starts.
5. Plan the live SonarX stream and the both-sides check (#120) as the first CPSC 491 tasks, and add the SonarX data run step to the README.

[↑ Back to all groups](#groups)

<a name="g17" id="g17"></a>

### G17 · G17: SonicScape, galaxy-style music discovery map with swipe feedback

*A game-like map of genres, artists and songs where swipes steer personalized music discovery.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/vibhorbh/CPSC490-G17-SonicScape)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 51): more than 45 pages in §0–§4 (now 46) and 5–6 pages for §5–§8 (now 5); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Add `prototype/tests/` with a first test for account creation and sign-in in `db.py`, so CI exercises team code before the next feature.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 4 of 6 stories have child issues (#25, #27, #29, #30); #26 and #28 have none (tasks #46, #47, #53 hang off epic #21); 29 of 30 issues linked. `sp:` on 11 tasks under a story or under pointed tasks (#41-#43, #49, #51, #55, #57-#59, #65, #68); #51 is not linked from `proposal.md`; 20 of 29 linked refs are bare `#N` or links, not typed; #49 and #55 have no assignee; #64 has no type label; standalone #63 and #64 carry no `sp:`; Tasks hang off epics or other tasks: #46, #47, #53, #62, #78 under epics; #51, #58, #59 under tasks; 19 merged PRs lack `Closes #N`, including #81 merged since Dec 16; `main` has 35 direct commits. |
| 2. Paper §0–§8 (`main`, 46 of 45+ pages in §0–§4, 5 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §1.1 and §1.2 keep their tables but now add prose; Planned activities opens with an issue table, then one paragraph per finished task. |
| 3. Prototype complete | ⚠️ partial | Arcade sign-in, account and preferences screens, swipe on the main screen with a placeholder item, animated star background, SQLite `db.py` and `schema.sql`; Last.fm client is a placeholder. Not built or not tested yet: Galaxy map (#25), recommendations (#26, #28), saved swipe history and restore on sign-in (#30), Last.fm client, password hashing; no test for any acceptance criterion. CI: main 1980d31 green; Prototype job ran Install and test (Python), but no `prototype/tests/` exists, so CI tests no team code. No develop branch. Tests: none; no `prototype/tests/` folder although the README and §5 name tests. |
| 4. Word export (`main`) | ✅ done | 29 issue citation(s) become small in-text tags; 29 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ❌ not ready | The paper is now nearly complete, but the prototype is sign-in screens and a placeholder swipe with no map, recommendations or tests. |

**Issues under no story, without points:** 3: #62, #63, #64. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** PRs #80-#83 merged: §1.1 and §1.2 are prose with the comparison, §2 has paragraphs per goal, §4 has Implementation of Prototype v0 with a built / not built table; §8 does not match the text: §1.1 cites [1]-[5] as Spotify, Music Galaxy, YouTube Music, Every Noise, Apple, but §8 [1]-[4] are NASA and Last.fm; §4 cites [13], [14] beyond the ten; §6 now has nine tasks with hours and four phases; add the assumptions it rests on and the order dependencies between phases; §4 Planned activities retells finished tasks (#41-#78); describe the remaining CPSC 491 work there instead of in §5 and §6 only; §5 tells readers to run `python -m pytest tests -q`, but `prototype/tests/` does not exist; §7 is a real disclosure with fractions.

**Merge first** (it doesn't count until it's in `develop` or `main`): No open PRs; PRs #80-#83 are merged and the old proposal branch is gone.

**Still open as of the Final (Dec 20):**

1. Wire sign-in, preferences, swipe and `db.py` so the saved swipe history is restored at sign-in from a fresh clone, as the first CPSC 491 step, and say which of #25, #26, #28 are not built.
2. Add `prototype/tests/` with a test per acceptance criterion and fix the README run and test sections so the §5 command works.
3. Renumber §8 in order first cited so §1.1 [1]-[5] point to the right sources, and add the two sources behind [13] and [14].
4. Add assumptions and build order to §6, and replace the retold task history in §4 Planned activities with the remaining work.
5. Remove `sp:` from child tasks, assign #49 and #55, link #51, type every bare `#N` ref, and give #63 and #64 their own `sp:`.

[↑ Back to all groups](#groups)

<a name="g18" id="g18"></a>

### G18 · G18: Project Rogue, 2D action roguelite with flexible builds (Unity)

*A Unity 2D action roguelite where builds develop through weapons, attributes and branching three-Act runs.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/austin2578/CPSC490-G18-ProStrats)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 47): more than 45 pages in §0–§4 (now 40, about 6 to go) and 5–6 pages for §5–§8 (now 7); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Fill the Observed results in §4 Objective 1.3 Verification of `proposal/proposal.md` on develop and delete the bracketed instruction, then merge PR #109.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 3 of 10 stories have child issues (#32 via #72, #35 via #64, #41 via #48); #33, #34, #36-#40 have none. #64 (under story #35) carries `sp:`; #65, #56, #53 sit directly under an epic; #20, #18, #15, #5 under tasks; #74, #58, #99, #101, #102, #103 and #107 have no Sprint milestone; #99, #107, #76, #61, #74 have no `sp:`; #79, #26, #13 are untyped; #107 is new and not linked from proposal.md; its PR #108 was closed unmerged and the work moved to open PR #109; PRs #80 and #82 (closed) have no `Closes`; #28 and #6 are cited bare in §4; Sprint 4 closed Dec 9 but #64 is still open in it; #38 and #39 sit in the past-due Sprint 3. |
| 2. Paper §0–§8 (`develop`, 40 of 45+ pages in §0–§4, 7 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Planned activities is a 10-row objective table dated to the Preview with two short paragraphs; the rest of §4 is prose with captioned figures. |
| 3. Prototype complete | ⚠️ partial | Unity 6 project on develop: title screen, pause, retry and a one-room arena with three temporary enemies and an exit (#79); classes (#81), rooms (#83), run progression (#84). Not built or not tested yet: Enemies and encounters (#38), branching three-Act map (#39), boons scene (#64 open); playtest study (#41 closed, no evidence in the prototype); no automated tests. CI: develop 389b148 green on Dec 20 PST and main d6e8c9a green since Nov 4; the Prototype job ran only Install and test (Python) on the scaffold, so no Unity code was compiled or tested. Tests: No automated tests; Editor scripts `ClassVerification.cs`, `ProgressionVerification.cs`, `MenuFlowVerification.cs` and the `Test_Combat` scene serve as manual checks. |
| 4. Word export (`develop`) | ⚠️ partial | 42 issue citation(s) become small in-text tags; 40 issue(s) fill 3 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ⚠️ partial | The paper is now largely written, but template text and a stale activities table remain; the arena, classes and progression run, while the three-Act run and tests are unbuilt. |

**Issues under no story, without points:** 7: #107, #13, #26, #61, #74, #76, #99. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 21 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #107. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4 now carries per-objective write-ups for 1.3, 1.4, 2.1/2.2, 3.2 and 3.3 with data models, decisions tables and 13 captioned figures, merged through PRs #100, #104-#106; Template text remains: Objective 1.3 Verification ends with "[Replace the Observed column with your recorded results.]"; record the results there; Objectives 1.1, 1.2, 2.3 and 3.1 have only a short summary or no write-up; PR #109 (open) adds 2.3 and 3.1. Add scope, requirements and acceptance criteria per epic; §4 Planned activities still reports Preview status (Nov 29) and lists 3.3 as open although #41 is closed; rewrite it as the current state and what goes to CPSC 491; §4 Environment lists Unity and URP without the reason for each choice, and §1.2 is three one-sentence problems; figures are numbered out of order (6-8, then 4-5).

**Merge first** (it doesn't count until it's in `develop` or `main`): develop to main - all Sprint 3 and 4 text and the prototype; main last changed Nov 4 PST; PR #109 (open, develop) - §4 text for objectives 2.3 and 3.1; branch 30-goal-2-action-gameplay; branch feature/40-node-reward-run-progression: 2 commits not in develop; check and delete; branch revert-98-docs/91-word-preview: reverts #98, now moot after the §4 expansion; delete; branches docs/91-word-preview, feature/90-proposal-references, task/93-update-proposal-abstract: not in develop; delete or merge.

**Still open as of the Final (Dec 20):**

1. Replace the leftover "[Replace the Observed column with your recorded results.]" line under Objective 1.3 Verification in §4 with the recorded results.
2. Rewrite §4 Planned activities as the current state, not the Preview table: #41 closed, 2.3 and 3.1 open, and the remaining work as CPSC 491 scope.
3. Review and merge PR #109, and add short specs for Objectives 1.1 and 1.2 with scope, requirements and acceptance criteria; renumber the figures in order.
4. Build enemies and encounters (#38) and the branching three-Act map (#39) before CPSC 491 starts, with edit-mode tests and a CI step that runs them.
5. Create sub-issues for #33, #34, #36-#40, remove `sp:` from #64, milestone #74, #58, #99, #101-#103, #107, link #107 and type #79.
6. Add the reason for each tool choice to §4 Environment and assumptions to §6, then merge develop into main and delete the stale branches.

[↑ Back to all groups](#groups)

<a name="g19" id="g19"></a>

### G19 · G19: Titan Security, Radar over WiFi drone detection (RTX-2)

*Detect small drones and estimate position and movement from Wi-Fi CSI, compared against conventional radar.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/sopper75/CPSC490-G19-TitanSecurity)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 72): more than 45 pages in §0–§4 (now 66) and 5–6 pages for §5–§8 (now 6); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Delete the "Other tools. TODO" line in §7 and the unverified-references banner in §8 of `proposal/proposal.md` on develop.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 15 of 16 stories have child issues; new story #123 has none. #77-#84 now sit under stories and are linked from §4, but have no assignee, no Sprint milestone and no type label; #93 has no milestone; Story #123 has no child issues; #123 and #73 carry no `sp:`; Eight issues (#13-#15, #91, #97-#99, #101) are still open in Sprint 3, due Nov 18; Standalone #37, #38, #51, #91, #93 have no `sp:`; #38 and #43 are untyped but cited as tasks. |
| 2. Paper §0–§8 (`develop`, 66 of 45+ pages in §0–§4, 6 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4.6 is still a work-item table, but each group in it is followed by prose and §4.7 describes the remaining work; no section rests on a link table. |
| 3. Prototype complete | ⚠️ partial | CSI capture and quality-check scripts with a sample recording, preliminary feature extraction and event analysis (`features.py`, `event_analysis.py`); scaffold `login.py` remains. Not built or not tested yet: Labeled datasets (#14), drone classifier (#15), distance tests (#16), radar comparison (#17); no detection slice and no tests for them. CI: develop 964acd8 green on Dec 20 PST; Install and test (Python) ran, but the only test is the course `test_login.py`, so no team code is tested. main 7fca571 (Nov 5 PST) is older. Tests: Only the course `prototype/tests/test_login.py`; nothing tests capture, quality check, features or event analysis. |
| 4. Word export (`develop`) | ✅ done | 146 issue citation(s) become small in-text tags; 65 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | The paper is now complete in every section except leftover TODO and banner text, but the prototype has capture and offline analysis, no detector and no team tests. |

**Issues under no story, without points:** 7: #91, #123, #37, #38, #51, #73, #93. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** §7 still holds a leftover "Other tools. TODO" line and a sentence about a test "in November"; remove both and give the AI fraction for each artifact; §8 still opens with a banner that the references are "retained from our supplied draft" and need verification; verify each source and delete the banner; §5 appears under two identical headings and §6 repeats the Assumptions block with different text; keep one of each and make the assumptions consistent; §3 now compares three hardware, three architecture and three detection approaches with a selected approach, and §4.5 summarizes each spec; PRs #128, #129 and #126 carry this; §4.8 documents the prototype scripts; open PR #130 expands §6, so merge it after removing the duplicate Assumptions block.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop to main - main last changed Nov 5 PST and lacks all Sprint 3 and 4 work; PR #130 (open, develop) - §6 phase narrative and dependencies; branch feature/section6-timeline; branch section-5-formatting-fix: 1 commit not in develop; merge or delete.

**Still open as of the Final (Dec 20):**

1. Remove the "Other tools. TODO" line from §7 and state the AI fraction for each artifact; delete the "retained from our supplied draft" banner in §8 after checking each source.
2. Delete the duplicate §5 heading and the second Assumptions block in §6, then merge PR #130.
3. Collect labeled datasets (#14) and train the drone classifier (#15), with pytest tests for capture, quality check, features and detection, as the prototype work for CPSC 491.
4. Replace `login.py` and `test_login.py`, and rewrite `prototype/README.md` run steps and the Sprint 3 row.
5. Assign and milestone #77-#84 and #93, type #38 and #43, add `sp:` to #123, #73 and the standalone issues, and close or move the open Sprint 3 issues.
6. Release develop to main by one PR before CPSC 491 starts, and stop merging features into main.

[↑ Back to all groups](#groups)

<a name="g20" id="g20"></a>

### G20 · G20: Solos, Insomnia, first-person horror maze game in Unreal Engine

*Unreal Engine 5 first-person horror maze game with adaptive monsters, encounter director and responsive atmosphere.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/muntay89/CPSC490-G20-Solos)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20; now 76): more than 45 pages in §0–§4 (now 73) and 5–6 pages for §5–§8 (now 3); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Finish open PR #111: write the real §7 AI disclosure and delete the template quote block above §0 in `proposal/proposal.md`, then merge it.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 8 stories have child issues (#13, #14, #15, #18, #19, #20, #22, #23). Only 11 refs are typed; 43 of 54 issue refs are bare `#N` or `Task `[#N]` links, mostly in §4; Task #103 (README update, PR #104) is not linked from `proposal.md` and carries no `sp:`; Issues #95-#97 (§1-§8 expansion, `sp: 5` each) are untyped and still open; all three are linked; Open PR #111 (proposal corrections, into develop) has no `Closes`; Sprint 4 closed Dec 9 but holds 26 open issues, including all stories and epics; #49 is still open although PR #110 merged. |
| 2. Paper §0–§8 (`develop`, 73 of 45+ pages in §0–§4, 3 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Link tables in place of prose: The spec and design index, the 25-row implementation table and the 45-row work-item table each follow real prose; no section relies on a link table alone. |
| 3. Prototype complete | ⚠️ partial | Unreal Engine 5 project with sprint and crouch movement (#40), prototype maze (#71) and variation (#72), objective tracker (#42), chasing enemy (#48), hide evasion (#73), director state (#107), monster directives (#108), reactive events (#109) and game over (#49, PR #110). Not built or not tested yet: Flashlight (#39), monster perception (#44, #45, #52), audio (#75); no automated tests. CI: develop 8cdc680 green on Dec 10 PST and main 8f44220 (Nov 18 PST) green, but the Prototype job ran only "Nothing to build", so CI did not exercise the Unreal project. Tests: None automated; `prototype/tests/manual-test-results.md` (PR #104) records manual tests and results; CI does not build the Unreal project. |
| 4. Word export (`develop`) | ⚠️ partial | 104 issue citation(s) become small in-text tags; 54 issue(s) fill 3 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo. |
| Ready to present | ⚠️ partial | A maze with movement, objective, chasing enemy and game over can be shown and the paper is nearly whole, but several stories are unbuilt, no automated tests exist, and §7 and the template quote block remain. |

**Issues under no story, without points:** 1: #103. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 17 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #103. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §7 AI Usage is one paragraph naming ChatGPT; add what it drafted, a fraction per artifact (proposal, prototype, diagrams), how each was verified, and any AI use in code; Template text remains: the quote block above §0 ("Delete the quote blocks and every 〈bracket〉 before submitting") must go before the Word conversion; §5 still says "before submitting the proposal, we will need to confirm" the run steps; the README covers the maze level, so delete that sentence; §4 Project Implementation still holds editing notes (#82 widget line, "we will need to repeat those tests"); replace them with the tested result or the open question; §1 background and §3 cite no sources, and §8 lists only [1]-[3]; cite sources there and add them to §8. Open PR #111 rewrites §4-§7 but is not merged.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop to main - all Sprint 4 text and the README; main last changed Nov 18 PST; PR #111 (open, develop) - corrects the proposal implementation, outcomes, timeline and AI disclosure; no `Closes`; branch issue-96-Update-4-6-in-proposal: 3 commits not in develop; merge by PR or delete.

**Still open as of the Final (Dec 20):**

1. Confirm in a fresh clone, following `prototype/README.md`, that the maze, chase and game over work, and leave the prototype working in the repository.
2. Keep `prototype/tests/manual-test-results.md` current with a test and result for each acceptance criterion, add game over (#49), and link #103 in §4 with an `sp:`.
3. Finish PR #111 with a `Closes` line and a real §7 with a fraction per artifact and how each was verified; delete the template quote block and editing notes.
4. Rewrite the §4 work-item table and every `#N` in §4 prose as typed refs such as `feature:#40` and `task:#41`.
5. Say plainly in the paper which features remain unbuilt (#39, #44, #45, #52, #75); close #49 and #95-#97 once the paper is final.
6. Add citations to §1 and §3 claims, list them in §8, and merge develop into main so `main` holds the paper.

[↑ Back to all groups](#groups)

## About this page

This page checked Sprint 3 readiness (proposal §0–§4 and one working slice) from Nov 8 to Nov 19; those editions, and the Sprint 2 cards before them, are in this file's git history. The harness in your Actions tab still checks the repository rules on every pull request.
