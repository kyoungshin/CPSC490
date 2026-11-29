# Group repository status: Sprint 4 readiness (the whole paper, §0–§8, and a fully functional prototype)

## Word export check (Nov 29): fix these in `proposal.md`

You submit the Preview (Sun Nov 29) and the Final (Sun Dec 20) as Word files made from `proposal/proposal.md`. I converted every group's `proposal.md` (both `main` and `develop`) with pandoc and the course converter, using the command in [README §3](https://github.com/kyoungshin/CPSC490#3-the-proposal-proposalproposalmd). All 20 convert without errors. The table below lists what still comes out wrong in Word, on the branch with your fuller proposal.

**Everyone: copy the updated converter first. As of Nov 29, eight groups have it: G01, G03, G04, G05, G06, G09, G12 and G16.** Since Nov 18, [`proposal/to-word.lua`](https://github.com/kyoungshin/CPSC490/blob/main/proposal/to-word.lua) scales every picture to fit the page: at most 6.5 in wide and 8.5 in tall, aspect ratio kept. With an older copy, a tall diagram runs off the bottom of the page. Copy it, and [`proposal/reference.docx`](https://github.com/kyoungshin/CPSC490/blob/main/proposal/reference.docx), into your `proposal/` folder, replacing your old copies. Then run the README command again.

**〈placeholders〉:** the converter warns about any 〈…〉 left outside the guidance quotes, and Word prints it as typed. Sprint 4 finishes the whole paper, so none may remain: draft §5–§8 for the Preview and clear every one before the Final.

**Fix the paper in `proposal.md`, not in Word.** Don't fix the Word file by hand: change `proposal.md` and convert again. Only image adjustment is allowed in Word.

| Group | Branch | Converter in your repo | What comes out wrong in Word |
|---|---|---|---|
| G01 | `main` | Current | Clean. |
| G02 | `develop` | Old copy: replace it | 〈…〉 in §5 and §7. |
| G03 | `develop` | Current, but `reference.docx` is missing: add it | 〈…〉 in §1, §4 and §5–§8. |
| G04 | `develop` | Current | Clean. |
| G05 | `develop` | Current | The header block still has 〈…〉 in the sponsor and the date, so the cover page leaves them blank. 〈…〉 in §3, §4 and §5–§7. |
| G06 | `develop` | Current | Clean. |
| G07 | `main` | Old copy: replace it | 〈…〉 in §5 and §6. |
| G08 | `develop` | Old copy: replace it | Clean. |
| G09 | `develop` | Current | 〈…〉 in §5 and §6. |
| G10 | `develop` | Old copy: replace it | The header block wraps your real values in 〈…〉 (title, group, team, sponsor, authors, date). The converter treats them as unfilled, so **the cover page comes out blank**: remove the brackets and keep the values. |
| G11 | `main` | Missing: add `to-word.lua` and `reference.docx` | 〈…〉 in §1 and §4–§8. |
| G12 | `develop` | Current | Clean. |
| G13 | `main` (same as `develop`) | Old copy: replace it | Clean. |
| G14 | `develop` | Old copy: replace it | 〈…〉 in §5–§7. |
| G15 | `main` (same as `develop`) | Old copy: replace it | **25 references are plain text, `[story:https://…/issues/26]`, not links,** so the full URLs stay in your paragraphs and Appendix A is nearly empty. Write each one as a typed link: `[[story:#26]](https://github.com/…/issues/26)`. Two links are untyped, `[#25](https://…/issues/25)`; type them too (`[[feature:#25]](https://…/issues/25)`). 〈…〉 in §5–§7. |
| G16 | `develop` | Current | Clean. |
| G17 | `main` | Old copy: replace it | 〈…〉 in §5–§8. |
| G18 | `develop` | Old copy: replace it | Two diagrams are `.svg`. pandoc needs `rsvg-convert` to embed them for older Word versions and warns without it; export them as `.png` instead. 〈…〉 in §6 and §8. |
| G19 | `develop` | Old copy: replace it | 〈…〉 in §4–§7. |
| G20 | `main` (same as `develop`) | Missing: add `to-word.lua` and `reference.docx` | 〈…〉 in §3, §5–§8 and in the References block above §8. |

> [!IMPORTANT]
> **New (Nov 20): this page now checks Sprint 4 readiness.** Every group has had its Sprint 3 review and is in Sprint 4. Sprint 4 asks for the same three rules of thumb, taken to the finish: **finalize `proposal.md` as the whole paper, §0–§8, more than 50 pages** without the Appendix, and **complete the prototype so it is fully functional**. You run Sprint 4 on the board as usual, and I grade it on the same five rubric lenses; this page is a readiness check, not your sprint grade. Find your group's card below: it says what's missing and what to do, in order.
>
> **The marks now measure against the Sprint 4 bar.** Rule 2 used to ask for §0–§4 and now asks for the whole paper; rule 3 used to ask for one working slice and now asks for the complete prototype. A mark can read lower than in the last edition with nothing in your repository having gone backwards.

**CPSC 490 · Fall 2026 · swept Nov 29, 12:03 PM PST.** Earlier editions are kept in this file's git history.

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

- **Sun Nov 29: Preview Project Proposal Paper.** Every section drafted, §0–§4 complete. The page counts below are the bar for the Final (Dec 20), not for the Preview.
- **The day before your presentation: Sprint 4 ends.** Sprint 4 is one week longer for every group because of Thanksgiving week (updated Nov 19).
- **Your presentation: the prototype demo.** You demo the finished prototype there, and every member speaks.
- **Sun Dec 20: Final Project Proposal Paper.** §5–§8 complete, more than 50 pages without the Appendix (more than 45 of them in §0–§4; §5–§8 can be written in 5–6 pages), Preview feedback addressed. No late submissions.

The full calendar is on the [sprint schedule](https://github.com/kyoungshin/CPSC490/blob/main/docs/sprint-schedule.md).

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

✅ done · ⚠️ partial · ❌ not there yet. **Pages so far** is a rough estimate (words ÷ 500, the Appendix left out); tables and figures add a little more. At the Final (Dec 20), every group needs more than 45 pages in §0–§4, and §5–§8 can be written in 5–6 pages. The §0–§4 column carries a ✅ once it passes 45.

| Group | Sprint 4 ends | 1. PRs ↔ issues ↔ proposal | 2. Paper §0–§8 | §0–§4 pages so far (target 45+) | §5–§8 pages so far (5–6) | 3. Prototype complete | 4. Word export | Ready to present |
|---|---|---|---|---|---|---|---|---|
| [G01](#g01) BGAF | Mon Nov 30 | ✅ | ✅ | ≈ 32 | ≈ 12 | ⚠️ | ✅ | ⚠️ |
| [G02](#g02) Linux Larpers | Mon Nov 30 | ⚠️ | ⚠️ | ≈ 14 | ≈ 2 | ⚠️ | ⚠️ | ❌ |
| [G03](#g03) California | Mon Nov 30 | ⚠️ | ⚠️ | ≈ 10 | ≈ 1 | ⚠️ | ⚠️ | ❌ |
| [G04](#g04) Epic Engineers | Mon Nov 30 | ✅ | ⚠️ | ≈ 41 | ≈ 3 | ⚠️ | ✅ | ⚠️ |
| [G05](#g05) Fighting Mongooses | Mon Nov 30 | ⚠️ | ⚠️ | ≈ 15 | ≈ 2 | ⚠️ | ⚠️ | ❌ |
| [G06](#g06) GapWise | Mon Dec 7 | ⚠️ | ⚠️ | ≈ 7 | ≈ 2 | ⚠️ | ✅ | ⚠️ |
| [G07](#g07) Mighty Morphins | Mon Dec 7 | ⚠️ | ⚠️ | ≈ 21 | ≈ 2 | ⚠️ | ⚠️ | ❌ |
| [G08](#g08) Crime Busters | Mon Dec 7 | ⚠️ | ⚠️ | ≈ 14 | ≈ 1 | ⚠️ | ⚠️ | ⚠️ |
| [G09](#g09) Sigma Squad | Mon Dec 7 | ⚠️ | ⚠️ | ≈ 10 | ≈ 1 | ⚠️ | ⚠️ | ⚠️ |
| [G10](#g10) Team Jiddak | Mon Dec 7 | ⚠️ | ⚠️ | ≈ 22 | ≈ 2 | ⚠️ | ⚠️ | ⚠️ |
| [G11](#g11) 5 Guys | Wed Dec 2 | ⚠️ | ⚠️ | ≈ 20 | ≈ 1 | ⚠️ | ⚠️ | ❌ |
| [G12](#g12) ACJMM | Wed Dec 2 | ⚠️ | ⚠️ | ≈ 18 | ≈ 4 | ⚠️ | ✅ | ❌ |
| [G13](#g13) BYKX | Wed Dec 2 | ⚠️ | ⚠️ | ≈ 7 | ≈ 1 | ⚠️ | ⚠️ | ❌ |
| [G14](#g14) G14 | Wed Dec 2 | ⚠️ | ⚠️ | ≈ 10 | ≈ 0 | ⚠️ | ⚠️ | ❌ |
| [G15](#g15) HIBBI-01 | Wed Dec 2 | ⚠️ | ⚠️ | ≈ 5 | ≈ 0 | ⚠️ | ⚠️ | ❌ |
| [G16](#g16) G16 | Wed Dec 9 | ⚠️ | ✅ | ≈ 28 | ≈ 4 | ⚠️ | ✅ | ⚠️ |
| [G17](#g17) G17 | Wed Dec 9 | ⚠️ | ⚠️ | ≈ 15 | ≈ 0 | ⚠️ | ⚠️ | ❌ |
| [G18](#g18) G18 | Wed Dec 9 | ⚠️ | ⚠️ | ≈ 11 | ≈ 2 | ⚠️ | ⚠️ | ⚠️ |
| [G19](#g19) G19 | Wed Dec 9 | ⚠️ | ⚠️ | ≈ 8 | ≈ 1 | ⚠️ | ⚠️ | ❌ |
| [G20](#g20) G20 | Wed Dec 9 | ⚠️ | ⚠️ | ≈ 12 | ≈ 0 | ⚠️ | ⚠️ | ⚠️ |

- **Rule 1 met:** 2 of 20 (G01, G04).
- **Epic or story links outside §2:** 8 of 20 (G02 33, G06 47, G07 41, G08 4, G10 4, G14 2, G18 16, G19 7). Epics and stories are cited in §2 only. Each card lists them.
- **Issues under no story that carry no `sp:`:** 15 of 20 (G02 12, G03 15, G04 1, G05 16, G06 3, G07 11, G08 14, G10 3, G12 7, G13 32, G14 7, G15 25, G17 3, G18 5, G19 6). An issue can stand without a story, but then it carries its own points. Each card lists them.
- **Issues under no epic that `proposal.md` doesn't link anywhere:** 17 of 20 (G01 1, G02 2, G03 14, G04 1, G05 16, G07 1, G08 1, G09 3, G11 7, G12 2, G13 4, G14 1, G15 12, G17 2, G18 6, G19 3, G20 3). Each card lists them.
- **Whole paper §0–§8 complete:** 2 of 20 (G01, G16).
- **Past 45 pages in §0–§4:** 0 of 20 (none).
- **Template text 〈…〉 still in the paper:** 13 of 20 (G02, G03, G05, G07, G09, G10, G11, G14, G15, G17, G18, G19, G20).
- **Prototype complete, working and tested:** 0 of 20 (none).
- **Ready to present both today:** 0 of 20 (none).

**What changed since the last edition:**

- **Today, Sun Nov 29, the Preview paper is due.** Every section drafted, §0–§4 complete, one Word file per group. Each card's to-do list says what to finish first.
- **18 of 20 repositories changed since Nov 27.** Two did not (G14, G19): no commit on `main` or `develop`, no issue or PR activity. Their cards are the Nov 27 cards.
- **Overall marks that moved: G01, rule 1 and rule 2, both from ⚠️ to ✅.** Rule 1: the open child issues now carry a milestone, the `[task:#255]` reference is fixed, and #414 is linked (PRs #415 and #416). Rule 2: §6 is now a CPSC 491 plan with hours per objective and its assumptions (PR #419). G01 also cut the paper from about 380,000 to about 197,000 characters (PRs #421 and #425), as asked. G04's demo moved from ❌ to ⚠️: 25 PRs merged into `develop` (ranking, metrics, the SQLite store, the leaderboard and wallet pages, 18 unit test files).
- **Paper sections that moved up:** G04 (Abstract, §1.1, §1.2 and §4 environment ✅, PRs #170 and #171; §5, §6 and §7 written, PR #150), G05 (Abstract ✅, PR #85; §4 diagrams and implementation, §5, §6 and §7 started, PR #90), G06 (§1.2 ✅, PR #85), G07 (§1 ✅, PR #189; §7 ✅, PR #190; §4 implementation started, PRs #183 and #184), G08 (§1 and §1.2 ✅, PR #106), G11 (§2, §3, §4 implementation and §7 ✅, PRs #98, #99, #101, #102 and #104), G12 (§5 ✅, PR #177), G16 (§3 grew from about 800 to about 2,850 words, PR #141), G18 (§7 ✅, PR #94).
- **Open, not merged yet, so it does not count yet:** G01 (#427), G02 (#143), G03 (#95 and #96), G07 (#194), G09 (#131 and #132), G11 (#106: §5 and §6), G12 (#180 and #181), G13 (#155), G14 (#178–#181), G15 (#102), G18 (#97), G20 (#100). Get these reviewed and merged before you convert the paper for the Preview.
- **CI:** G01 `main`: the latest run (11/29 00:53 PST) failed both jobs before any step ran; re-run it. G07 `main` and G16 `main` are red at the `Repository harness` job (`Run gates`).
- **Word export:** G01, G04, G05 and G12 now have the Nov 18 converter, joining G03, G06, G09 and G16. G04 now converts clean. The other 12 groups still need the current converter before they make the Preview file (see the top of this page).

<a name="groups" id="groups"></a>

## Your group

Each card covers the three rules and the Word export, using the best of `main` and `develop` (the branch is named), and ends with a numbered to-do list in the order to do it.

<a name="g01" id="g01"></a>

### G01 · BGAF: Hyperliquid order book reconstruction and backtesting (SNX-4)

*Pipeline that rebuilds Hyperliquid order books from SNX-4 data, validates them, and backtests strategies behind a gate.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/LeDuy23/CPSC490-G01-BGAF)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 32, about 14 to go) and 5–6 pages for §5–§8 (now ≈ 12); and a fully functional prototype with a test per acceptance criterion.

**From my Nov 27 email:** Every section is complete and drafted. Please trim the paper down by many pages, by consolidating and de-duplicating, to something like 50 pages.

**Start here:** Re-run the failed 11/29 main CI run and fix whatever is red; a red prototype job is the one thing that can stop your demo.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ✅ done | 14 of 15 stories have child issues (#58 is dropped and has none). New sub-task #426 (rewrites of AI-flagged passages) is not linked from the proposal yet; PR #427 is open; Closed Sprint 2 task #89 now carries `sp: 1`, so its child #118 (`sp: 1`) is double counted; Old PRs without `Closes #N` (#126, #57, #38, #37, #29) and three early direct commits on main; every recent PR has one. |
| 2. Paper §0–§8 (`main`, ≈ 32 of 45+ pages in §0–§4, ≈ 12 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: The §2 objective status table, the §6 hours table and the §5 deliverables table sit beside real prose; they do not replace it. |
| 3. Prototype complete | ⚠️ partial | DuckDB storage, cleaning, `gate.py`, report metrics, look-ahead refusal, SonarX L2 snapshot loader (#422); front end shows L1-L4 views, depth chart, replay, backtest and API tabs on synthetic data. Not built or not tested yet: In-memory book and replay (#24), validation (#25), a book rebuilt from real data, strategies and results (#28) moved to CPSC 491; front end runs on fixtures only. CI: Latest main run 11/29 00:53 PST: Repository harness and Prototype job both failed with no steps recorded, so CI did not exercise the code. The front end has its own `frontend.yml`, not in my data. Tests: `tests/test_*.py` for storage, cleaning, gate, report, backtest, package; front-end `*.test.ts(x)` for book, depth, cost of size, filters, replay, workspace. |
| 4. Word export (`main`) | ✅ done | 390 issue citation(s) become small in-text tags; 238 issue(s) fill 6 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Paper is whole (§6 and §7 now complete); main CI red on 11/29 with no steps run, and the front end demos on synthetic data only, no book rebuilt from real data. |

**Issues outside your epics, not linked yet:** 81 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #426. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 now has hours per objective (Appendix VIII per task), order of build, milestones and an assumptions list; §7 gives AI fractions per artifact; §0–§4 is about 16,000 words after the trim to the course example size; check the Word export stays above 45 pages without §5–§8; PR #427 (42 team rewrites of AI-flagged passages) is open; check each against the specifications before merging; §5–§8 fit the 5–6 pages Kyoung set (#424); do not add more there.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #427 (open, main): the team's rewrites of 42 AI-flagged passages in `proposal/proposal.md`, closes #426; Branch 272-readme-demo: 1 commit not in main; merge or delete.

**To do in Sprint 4:**

1. Open the failed main run of 11/29 00:53 PST, re-run it and fix any red job; confirm `frontend.yml` is green before your presentation (Tue Dec 1).
2. Check the rewrites in #427 against the specs and stories, merge it, and link #426 in §4.
3. Remove `sp:` from #89 or #118 so the points are counted once.
4. Run clean then gate on the sample with the command in `prototype/README.md` (#416) in your demo; say plainly that replay and validation (#24, #25) come in CPSC 491.
5. Add a test that the front-end fixtures match the documented data model before your presentation.
6. After the trim, recheck the Word export: §0–§4 must stay above 45 pages; remove repeats, not content, for the final paper (Sun Dec 20).

[↑ Back to all groups](#groups)

<a name="g02" id="g02"></a>

### G02 · Linux Larpers: Distributed signal capture for multi-node analysis

*ESP32 nodes capture Wi-Fi and Bluetooth metadata, stored and shown on a dashboard to identify recording devices.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/eliThomass/CPSC490-G02-Linux-Larpers)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 14, about 32 to go) and 5–6 pages for §5–§8 (now ≈ 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §4 Implementation details; it is the one §4 subsection still absent, and §5 depends on it.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 6 of 15 stories have child issues (#16, #45, #46, #48, #49, #57); 9 stories (#51-#55, #58-#61) have none. Nine of 15 user stories have no child issues; break each into feature, task, sub-task on the board; 21 tasks carry `sp:` under a story (double counting): #95, #92, #91, #86, #84, #81, #77, #69, #68, #41 ; Child issues #18, #17 and #136 have no assignee; six meeting issues (#101, #80, #79, #72, #70, #6) have no type label; #130, #99 and tasks #136, #138-#140 are not linked from the proposal; epic and story refs sit in §3; Eight direct commits on develop and one on main; PRs #3, #4, #5, #14 lack `Closes #N`; PRs #137, #133, #141, #142, #143 open. |
| 2. Paper §0–§8 (`develop`, ≈ 14 of 45+ pages in §0–§4, ≈ 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ❌ §4 Implementation · ✅ §4 Planned activities · ⚠️ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ✅ §8 References. Template text 〈…〉 still in §5, §7 (2). Link tables in place of prose: §4 'Specification and design documents' is now a 4-row document table, but two prose paragraphs summarize the specs and the design; §2 uses bullets with refs. |
| 3. Prototype complete | ⚠️ partial | FastAPI `/health`, `/health/db`, POST/GET `/observations` on PostgreSQL via Compose; Angular starter page; ESP32 `main.cpp` is a skeleton with no capture. Not built or not tested yet: Wi-Fi and Bluetooth capture (1.1, 1.2), identification, location, dashboard display and real-time updates (Goal 3); no ESP32 observation reaches the dashboard. PRs #142 and #143 (scanner models, device list) are open. CI: Develop run 11/28 13:05 PST green; Prototype job ran Python install and pytest on the backend. Angular and ESP32 projects are not built in CI; main run (11/5) is older. Tests: `test_main.py`, `test_observations.py`, `test_observation_model.py`, `test_restart.py` (restart persistence), all on SQLite or the API; Angular `app.spec.ts` is not run in CI. |
| 4. Word export (`develop`) | ⚠️ partial | 141 issue citation(s) become small in-text tags; 75 issue(s) fill 5 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 2 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | Implementation, AI usage and §5 are unwritten, and the demo would show only API storage; no capture or dashboard data yet. |

**Epic and story links outside §2:** 33 on `develop`: `[epic:#47]` in §3, `[story:#16]` in §3, `[story:#45]` in §3, `[story:#49]` in §3, `[story:#46]` in §3, `[story:#48]` in §3, `[epic:#50]` in §3, `[story:#51]` in §3, `[story:#52]` in §3, `[story:#53]` in §3, `[story:#54]` in §3, `[story:#55]` in §3, and more. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 12: #25, #117, #132, #136, #75, #99, #101, #102, #104, #105, #119, #130. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 19 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 2 of them aren't linked anywhere yet: #99, #130. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4 Implementation details is absent; describe the backend API, PostgreSQL tables, ESP32 firmware and dashboard as built, ending in task refs; §5 still holds a 〈Update this sentence…〉 placeholder; say what Prototype v0 does and how to run it; §7 AI Usage is the unfilled template; PR #137 and `feature/25-finalize-proposal` are open: name tools, tasks, fractions and verification, then merge; §4 summaries of the three specs and `docs/design/system-design.md` are one paragraph each; add each epic's scope, key FRs and NFRs in prose; §1.2 Problem Statements is about 215 words with bullets, and main still holds the unfilled §3 and §4 template: merge develop (#133).

**Merge first** (it doesn't count until it's in `develop` or `main`): Branch develop: §3, §4 environment, specs, design and planned activities, observation API; merge into main; PR #133 (open, main): develop-to-main merge; get it reviewed and merged; PR #137 (open, develop): adds §7 to the proposal and cleans stale parts; PR #141 (open, develop): adds the development OS to §4 environment; PR #142 (open, develop): scanner and session models and endpoints (#138); PR #143 (open, develop): dashboard shows detected devices (#140); Branches feature/25-finalize-proposal, feature/117-dev-os, feature/138-scanners-sessions, feature/140-dashboard-devices: commits not in develop.

**To do in Sprint 4:**

1. Write §4 Implementation details from `prototype/backend`, the PostgreSQL tables and the firmware skeleton, ending each paragraph with task refs, for the Preview (Sun Nov 29).
2. Fill the §5 placeholder and the §7 AI disclosure (tools, tasks, fractions, verification), then merge #137, for the Preview (Sun Nov 29).
3. Expand the §4 spec summaries with each epic's scope, functional and non-functional requirements and open questions in prose.
4. Get one ESP32 observation onto the dashboard through the API, with a test per acceptance criterion, before your presentation.
5. Create child issues for stories #51-#55 and #58-#61, remove `sp:` from the 21 tasks, and assign #18, #17 and #136.
6. Link #130, #99 and #136-#140 from the proposal, merge #141, #142 and #143, and merge develop into main (#133) so paper and code are on main.

[↑ Back to all groups](#groups)

<a name="g03" id="g03"></a>

### G03 · California: Three AIs and Literate Programming

*Transcribe a handwritten equation, generate code and a training dataset, and train a model in a notebook.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/eccortes4/CPSC490-G03-California)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 10, about 36 to go) and 5–6 pages for §5–§8 (now ≈ 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Replace the template text in §5, §6 and §7 for the Preview (Sun Nov 29); merge #95 once the §5 draft has no 〈…〉 text.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 5 of 13 stories have child issues; 8 stories (#30, #31, #33, #35, #36, #37, #45, #47) have none. Eight of 13 user stories have no child issues; break each into feature, task, sub-task on the board; 16 issues created since Sprint 2 are not in the proposal (#91, #89, #85 ...); 21 issues carry no type label; 17 issues lack `sp:` or a Sprint milestone (new #97 has no `sp:`); Open #89, #85, #75, #71, #68, #53 have no assignee; #89, #85, #75, #68, #53 and story #45 have no Sprint milestone; #65 sits under epic #28; PRs #81 and #77 lack `Closes #N`; PRs #92, #95 and #96 are open on develop; one direct commit on main and develop; Six epic and story refs in §2 are bare, and `[story:#31]` points at issue #30. |
| 2. Paper §0–§8 (`develop`, ≈ 10 of 45+ pages in §0–§4, ≈ 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in §1, §4, §5, §6, §7, §8 (17). Link tables in place of prose: §2 is a bullet list with refs; §4 'Specification and design documents' and 'Planned activities' (6 task rows, no prose) are tables, not prose. |
| 3. Prototype complete | ⚠️ partial | Transcriber with recognizer and verifier, dataset generation, storage and display, PyTorch training (two-variable equations merged), plotting and plot test data, and a pipeline notebook. Not built or not tested yet: Code generation and round-trip check (no objective yet), relational database (#84), raw human text input (#86), workbook output (Goal 4); #87 open; notebook viewer #92 is an open PR. CI: Develop run 11/29 08:47 PST green: harness and Prototype job ran Python install and pytest on team code. Main run 10/27 is older and green. Tests: `tests/` has transcriber, recognize, verifier, pipeline, train and plot_equation tests; none for dataset generate, store or display. |
| 4. Word export (`develop`) | ⚠️ partial | 29 issue citation(s) become small in-text tags; 28 issue(s) fill 3 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo; 17 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | §4 is partly written and §5 to §7 are template; the README now runs the transcriber pipeline, but Goals 2 to 4 are incomplete and tests skip dataset code. |

**Issues under no story, without points:** 15: #1, #20, #24, #42, #53, #68, #75, #85, #89, #97, #2, #39, #55, #60, #65. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 16 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 14 of them aren't linked anywhere yet: #42, #53, #68, #71, #75, #85, #89, #94, #39, #41, #55, #60, #72, #91. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §4 Required Environment (develop, #93) lists install steps only; add why Jupyter, Python, SQLite and Mathpix were chosen, hosting and the sponsor's requirement. The §4 lead still has its template prompt; §4 Planned activities is a 6-row table; write the remaining work items as prose ending in refs. Specs `docs/specs/*.md` and `docs/design/architecture.md` get one paragraph each; summarize with FRs, NFRs, criteria; §4 has no Implementation section and no data model or decisions with rejected alternatives; describe the built transcriber, trainer and notebook; §5, §6 and §7 are the unfilled template (PR #95 drafts §5, unmerged); §6 needs CPSC 491 tasks with hours and assumptions, §7 tools, tasks, fractions and verification; §1.2 is a two-row table with a 〈…〉 placeholder; §1 is about 300 words; §8 lists 21 sources but ends with the template note and has no in-text [n] cites.

**Merge first** (it doesn't count until it's in `develop` or `main`): Branch develop: transcriber, recognizer, training, plotting, notebook, specs, README steps, §4 Required Environment and diagrams; merge into main; PR #95 (open, develop): draft of §5 Project Outcomes (#94); remove template text, then merge; PR #96 (open, develop): Goal 3 specification `docs/specs/model-training.md` and its §4 summary; PR #92 (open, develop): Jupyter notebook to view a part of the dataset (Objective 2.5).

**To do in Sprint 4:**

1. Write §6 (CPSC 491 tasks, hours, assumptions) and §7 (tools, tasks, fractions, verification), and merge #95 once §5 has no 〈…〉 text, for the Preview (Sun Nov 29).
2. Extend §4 Required Environment with the reason for each tool, and write Implementation and Planned activities in prose with typed refs; link #94, #91, #84, #86, #87.
3. Summarize the three specs and `docs/design/architecture.md` in §4 with scope, FRs, NFRs and criteria, and fill §1.2; remove all 〈…〉 text.
4. Delete the `login.py` template text at the end of `prototype/README.md` and merge #92, before your presentation (Tue Dec 1).
5. Create child issues for the eight stories without breakdown with one assignee and a Sprint 4 milestone; type every issue.
6. Add tests for dataset generate, store and display and `plot_data.py`, and merge develop into main so the paper and code are on main.

[↑ Back to all groups](#groups)

<a name="g04" id="g04"></a>

### G04 · Epic Engineers: Polymarket PNL and trader profitability analytics

*Compute profit and loss per Polymarket wallet from SonarX Polygon data, rank traders, and show them on a dashboard.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/Bryancostco/CPSC490-G04-EpicEngineers)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 41, about 5 to go) and 5–6 pages for §5–§8 (now ≈ 3); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Delete the template quote blocks in §5-§7 and refresh §5 and §7, then merge develop into main on Mon Nov 30.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ✅ done | 12 of 12 stories have child issues (feature, task, sub-task); 66 of 111 issues closed. New task #191 (leaderboard criteria) is not linked from the proposal and has no `sp:`; PR #195 links #99 only; PRs #195 and #173 are open on develop; branches `55-pnl-calculation-spec`, `99-wallet-lookup-proposal` and `160-placeholder-fix` have commits not in develop; PR #4 (Sprint 1 team README) has no `Closes #N`; every Sprint 4 PR has one, and no direct commits on main or develop. |
| 2. Paper §0–§8 (`develop`, ≈ 41 of 45+ pages in §0–§4, ≈ 3 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §1.1 and §1.2 each hold a table beside prose paragraphs; the §6 table carries hours with assumptions in prose around it. None stands in for prose. |
| 3. Prototype complete | ⚠️ partial | Pipeline from extract to FIFO PNL, ROI and PNL ranking, win rate and behavior metrics, SQLite results; FastAPI rankings API; leaderboard and wallet lookup pages on demo wallets. Not built or not tested yet: No run on live SonarX rows (credentials pending); validation against 25 wallets (1.4), top-100 comparison (2.3) and the 3-second load check not done. CI: Develop run 11/29 11:10 PST green: Prototype job ran Python install and pytest on team code; main run 11/9 is older. Live-Snowflake integration test is skipped without credentials. Tests: 18 `tests/unit/` files: positions, realized and unrealized PNL, rankings, metrics, extract, API, leaderboard, wallet lookup, pipeline; integration smoke test skipped. |
| 4. Word export (`develop`) | ✅ done | 137 issue citation(s) become small in-text tags; 111 issue(s) fill 6 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Paper is complete on develop bar template quote blocks and a stale §5; prototype demos leaderboard and wallet pages on demo data, not live SonarX data. |

**Issues under no story, without points:** 1: #191. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 21 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #191. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5, §6 and §7 still carry the template's quote-block guidance; delete it before the Word export; §5 describes prototype v0 only; add the built leaderboard and wallet lookup pages and how to run them (`python src/app/leaderboard.py`); §7 fractions were measured on Nov 7; re-measure after the Sprint 4 code and fix the misaligned `architecture.md` row; The finished paper is on develop only; main still holds the template §5-§7 until the Sprint 4 merge; §0–§4 is about 20,000 words, enough for the 45-page bar; §5–§8 need no more length.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #195 (open, develop): describe the built wallet lookup page in §4 (#99); PR #173 (open, develop): placeholder fix in `docs/design/data-model.md` and the proposal (#160); Branch develop: all Sprint 4 paper and prototype work; merge into main at the end of Sprint 4.

**To do in Sprint 4:**

1. Delete the template quote blocks in §5-§7, and refresh §5 and §7 for the leaderboard and wallet pages, for the Preview (Sun Nov 29).
2. Merge #195 and #173, link #191 in §4 and give it `sp:`.
3. Get SonarX credentials, run `python src/app/run_pipeline.py` on real rows and show one wallet's PNL at the presentation (Tue Dec 1); otherwise say the demo uses fixtures.
4. Merge develop into main at the end of Sprint 4 (Mon Nov 30) so main CI runs the code and paper; delete the stale feature branches.
5. Add a test or measurement for the 3-second page load and a test per acceptance criterion of the Goal 3 specification.
6. Fix the `prototype/README.md` layout tree and re-measure the §7 AI fractions after the Sprint 4 code.

[↑ Back to all groups](#groups)

<a name="g05" id="g05"></a>

### G05 · Fighting Mongooses: WILS, whale identification and location system

*Detect whale calls with an AI model and locate them from hydrophone recordings.* · **Sprint 4: Nov 10 – 30** · presentation Tue Dec 1 · [repository](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 15, about 31 to go) and 5–6 pages for §5–§8 (now ≈ 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §3 and §4 Environment in prose and strip every 〈…〉 and template block from the proposal for the Preview (Sun Nov 29).

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 3 of 9 stories have child issues; #10-#13, #16, #18 have none (tasks #50, #65 moved under story #15, #89 under #17). Six of nine user stories have no child issues; seven tasks (#63, #51, #49, #42, #41, #25, #24) still hang off epics #8 and #14; `sp: 3` on #50 sits under story #15 (double counting); 19 tasks are not linked from the proposal (#91, #87, #86, #84, #81 ...); 16 standalone tasks carry no `sp:`; open #84, #68, #67, #61, #57, #56 have no assignee; #84, #71, #68, #61, #57 have no Sprint milestone; PRs #72 and #62 are open against develop; PR #83 was closed and replaced by merged #85; every merged PR has `Closes #N`. |
| 2. Paper §0–§8 (`develop`, ≈ 15 of 45+ pages in §0–§4, ≈ 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ❌ §3 Approaches · ❌ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ⚠️ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in the header block, §3, §4, §5, §6 (14). Link tables in place of prose: §4 Planned activities is an 18-row link table with about 240 words around it and no prose; the §4 document index still has a 〈template〉 row. |
| 3. Prototype complete | ⚠️ partial | Locator: TDOA direction and distance from simulated hydrophones, 20-scenario direction check, interactive demo, call saving; detector train and detect scripts. Not built or not tested yet: Detector is not tested or tied to the locator; no database link or end-to-end run from recording to detected call to location; boat-noise story #12 and #11 open. CI: Develop run 11/29 12:02 PST: harness green, prototype job still running (earlier develop run green). Main run 11/8 16:01 PST red on the harness `Run gates` step. Tests: `tests/` test_tdoa, test_locate, test_save_call, test_speed_of_sound, test_scenarios (20 scenarios, 80% pass); `ai-detector/` scripts untested. |
| 4. Word export (`develop`) | ⚠️ partial | 39 issue citation(s) become small in-text tags; 32 issue(s) fill 4 table(s) in Appendix A; 14 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | The proposal still has a placeholder abstract and template §3, §4 and §5 to §7; the locator demo runs, the detector is untested and unconnected. |

**Issues under no story, without points:** 16: #57, #58, #61, #63, #66, #67, #68, #71, #84, #86, #87, #23, #47, #69, #70, #81. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 24 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 16 of them aren't linked anywhere yet: #57, #58, #61, #66, #67, #68, #71, #84, #86, #87, #91, #23, #47, #69, #70, #81. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §0 Abstract is now a real 413-word abstract (PR #85); the front matter still has the sponsor and date 〈…〉 and the template guidance block; §3 Proposed Approaches and §4 Environment (task #84) are still template prompts; state strategy, alternatives, and each tool, dataset and hosting choice with its reason; §4 now holds a full Goal 2 locator section (PR #90: requirements, design, alternatives, tests); add the same for the Goal 1 detector, plus a system diagram; §5 and §6 cover only the locator and still carry 〈…〉 text; add the detector, assumptions and tasks for CPSC 491. §7 is one member only; add the rest; §8 lists 10 sources but §1.1 cites [3] and [4], which are missing; list every source, numbered in order cited.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #72 (open, develop): fills proposal §4, branch `fill-section-4-proposal.md`, 3 commits; PR #62 (open, develop): remerge main into develop (schema and ER diagram); Branch develop: abstract, locator section, scenario tests, design docs; merge into main, where CI is red; Branches fill-section-3-of-proposal (6 commits), task/81-fill-abstract (4): not in develop.

**To do in Sprint 4:**

1. Write §3 Proposed Approaches and §4 Environment (#84) in prose, remove the front-matter 〈…〉 and the template guidance blocks, for the Preview (Sun Nov 29).
2. Add the Goal 1 detector spec and design summary (`goal-1-detector.md`, `ai-detector-design.md`) and a captioned system diagram to §4; delete the 〈template〉 row.
3. Finish §5, §6 (detector tasks, assumptions) and §7 (every member, fractions, verification); add [3] and [4] to §8.
4. Merge PR #72 and #62, then develop into main, and fix the harness `Run gates` failure so main CI is green.
5. Create child issues under stories #10-#13, #16, #18; remove `sp:` from #50; link the 19 unlinked tasks; give #84, #68, #61, #57 an assignee and Sprint 4 milestone.
6. Remove the `python login.py` line from `prototype/README.md`, add detector tests, and connect detector output to the locator before your presentation (Tue Dec 1).

[↑ Back to all groups](#groups)

<a name="g06" id="g06"></a>

### G06 · GapWise: LLM study assistant with adaptive weak-spot tracking

*Turns a student's notes into practice questions and tracks per-concept mastery and forgetting to target weak spots.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/Joshbolus/CPSC490-G06-GapWise)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 7, about 39 to go) and 5–6 pages for §5–§8 (now ≈ 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write the §4 specs summary (#87) and implementation section on develop today: the Preview (Sun Nov 29) needs §0-§4 complete.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 9 of 17 stories have child issues; #14, #18, #19, #21, #29, #31 have none (#5, #6 are old closed leftovers). Feature PRs close stories directly (#39 for #21, #53 for #18, #54 for #19, #56 for #29); no feature, task or sub-task between; Thirteen issues created since Oct 20 are not linked in the proposal: #43, #49, #51, #58, #60, #74-#77, #81, #83, #86, #87; 47 epic and story refs sit outside §2 (6 in §1.2, 30 in §4, 11 in the §6 table); epics and stories belong in §2 only; §4 Planned activities uses bare `#10`, `#36`, `#41` instead of typed refs; task #81 (under #28) has no assignee; Stories #5 and #6 have no assignee; Sprint 3 still has open issues past due (#24, #26, #48); six stories have no child issue. |
| 2. Paper §0–§8 (`develop`, ≈ 7 of 45+ pages in §0–§4, ≈ 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: §4 Environment is an 8-row table with reasons of a few words; Planned activities is a 10-row table of mostly finished items; specs are a list of links. |
| 3. Prototype complete | ⚠️ partial | `run_demo.py` takes a notes file through document processing, concept extraction and question generation (template mode, no API key); other modules are not wired in. Not built or not tested yet: Flask web app, accounts, SQLite storage, mastery/selector/grader in the demo, live LLM mode, reminders UI, #31 user study, response-time check in practice. CI: develop run 11/27 16:03 PST green; Prototype job ran Install and test (Python) on team tests. main run 11/15 15:15 PST green but holds fewer modules. Tests: 11 team pytest files on develop (processor, concepts, questions, selector, mastery, forgetting, grader, override, summary, timer, exam calendar, demo); JS flashcards test not in CI. |
| 4. Word export (`develop`) | ✅ done | 74 issue citation(s) become small in-text tags; 27 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | A command-line demo runs from a fresh clone on develop and §5-§7 are drafted, but specs and implementation are missing from §4 and the web app in the stories does not exist. |

**Epic and story links outside §2:** 47 on `develop`: `[epic:#13]` in §1, `[epic:#20]` in §1, `[epic:#27]` in §1, `[story:#28]` in §4, `[story:#14]` in §4, `[story:#16]` in §4, `[story:#21]` in §4, `[story:#22]` in §4, `[story:#26]` in §4, `[story:#17]` in §4, `[story:#18]` in §4, `[story:#19]` in §4, and more. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 3: #48, #5, #6. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** §4 design: Components, Data Model, Data Flow and Key Decisions are now paragraphs with rejected alternatives; still missing a system-context paragraph and what is not designed yet; §4 specs: `docs/specs/specs-epic-1.md` to `-3.md` are only linked (#87 open); summarize scope, requirements and acceptance criteria per epic in §4; No §4 implementation section: describe each prototype module, how it was tested, and what is not built (Flask app, SQLite, accounts, reminders); §7 table still ends with a row saying three teammates' own work and Figures 1 and 2 are "being confirmed"; finish it. §5 should name the repository; §4 diagrams (103 words) and Environment (reasons of a few words) need explaining prose; the two figures are hotlinked images; §1 (375 words), §3 (165 words) and §8 (3 sources) are short for a 50-page paper; #82 and #86 are open for this.

**Merge first** (it doesn't count until it's in `develop` or `main`): branch develop: holds §5-§7, specs, design doc and newest features; main stopped at merge #63 on 11/15; branches 86-proposal-expansion, 82-proposal-section-1-and-3 (2 commits each), 73-fill-proposal-5-6-7, 71-link-specs: not in develop; merge or delete; branch feature/21-mastery-tracking: commit not in develop; merge or delete; 17 unmerged branches in all (flashcards, question-selector, assignment tracker): merge into develop or delete.

**To do in Sprint 4:**

1. Finish §4 in proposal.md for the Preview (Sun Nov 29): summarize `docs/specs/specs-epic-1.md` to `-3.md` (#87) and add a system-context paragraph and a not-yet-designed paragraph to the design.
2. Add a §4 implementation section for the Preview (Sun Nov 29): each prototype module, its tests, and what is not built; name the repository in §5.
3. Finish the §7 table for the Preview (Sun Nov 29): replace the "being confirmed" row with tool, share and verification; then expand §1, §3 and add sources to §8.
4. Move epic and story refs out of §1.2, §4 and the §6 table into §2; link #43, #49, #51, #58, #60, #74-#77, #81, #83, #86, #87 in §4; assign #81.
5. Create child issues under stories #14, #18, #19, #21, #29, #31, each with one assignee and a Sprint 4 milestone.
6. Build the Flask and SQLite parts and wire `mastery_tracker`, `question_selector` and `grader` into the demo, with a test per acceptance criterion, before your presentation (Tue Dec 8).
7. Merge develop into main by PR with `Closes #N` and update `prototype/README.md`, which still says the modules are not connected.

[↑ Back to all groups](#groups)

<a name="g07" id="g07"></a>

### G07 · Mighty Morphins: Online Material Database (EL-1)

*Extracts material data from vendor certificates and test reports, stores it after human review, and supports analysis.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/CPSC490-Team-Proj/CPSC490-G07-MightyMorphin)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 21, about 25 to go) and 5–6 pages for §5–§8 (now ≈ 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §6 as a CPSC 491 plan with hours per objective and merge PR #194 for §5: both are still template text and the Preview is today.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 16 of 16 stories have child issues; all stories have an assignee and a Sprint milestone. Features #151-#167 (17 open issues) have no assignee; §4 cites 49 epic and story refs outside §2 and seven wrong kinds (`[task:#63]`, `[task:#43]`, `[task:#44]`, `[task:#103]`, `[task:#134]`-`[task:#136]`); Task #38 carries `sp: 3` under story #48; eleven standalone issues have no `sp:` (#28, #63, #67, #137-#139, #147-#149, #177, #178); PR #174 (closed) has no `Closes #N`; four direct commits on main (latest `Add analysis prototype`) are on record, none new since Nov 27; Tasks #178 and #195 are not linked in the proposal; four Sprint 3 issues (#43, #94, #95, #114) are still open past due. |
| 2. Paper §0–§8 (`main`, ≈ 21 of 45+ pages in §0–§4, ≈ 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ⚠️ §4 Diagrams · ⚠️ §4 Implementation · ⚠️ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Template text 〈…〉 still in §5, §6 (13). Link tables in place of prose: §4 Planned activities is a 100-row link table with one paragraph; the 15-row document table stands in for specification writing. |
| 3. Prototype complete | ⚠️ partial | Page 3 validation with a FastAPI backend, SQLite and PDF stand-ins, automatic checks, approval and audit; page 2 queue and page 5 analysis screens on synthetic data; search mock-up. Not built or not tested yet: Upload, OCR/extraction, Snowflake and S3 storage, sign-in; search and analysis are not connected to the approved-records endpoint; page 2 queue is simulated. CI: Main run 11/28 22:53 PST: Prototype job green, ran Python install and pytest including `tests/test_validation.py`; Repository harness failed at Run gates. Node tests are skipped. Tests: `prototype/tests/test_validation.py` (test_acN_ per criterion), `review-queue.test.js` and `analysis.test.js` (node, not in CI); course `test_login.py`. |
| 4. Word export (`main`) | ⚠️ partial | 277 issue citation(s) become small in-text tags; 126 issue(s) fill 5 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 13 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | Pages 2, 3 and 5 can be shown and page 3 has real tests, but §5 and §6 are template text, §4 specs are links, and the harness is red on main. |

**Epic and story links outside §2:** 41 on `main`: `[epic:#4]` in §4, `[epic:#45]` in §4, `[story:#48]` in §4, `[epic:#1]` in §4, `[story:#12]` in §4, `[story:#16]` in §4, `[story:#24]` in §4, `[story:#27]` in §4, `[story:#49]` in §4, `[story:#13]` in §4, `[story:#14]` in §4, `[story:#15]` in §4, and more. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 11: #147, #149, #28, #63, #67, #137, #138, #139, #148, #177, #178. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 33 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #178. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 and §6 are still the template prompts with 〈…〉 placeholders (#146, #147 open; PR #194 drafts §5); §6 must be the CPSC 491 plan with hours per objective; §4 specs: the three goal specs in `docs/specs/` are only linked; summarize each in §4 as prose (PR #145 is open); §4 implementation: page 3 (validation) is now written in about 1,650 words and page 2 in about 200; add page 1 search, page 5 analysis and the data each uses; §4 diagrams: Figures 1 (use case) and 4 (data flow) have no explaining prose and Figure 2 has a one-line caption; add a paragraph and caption each; Replace the 98-row planned-activities table with paragraphs of remaining work ending in typed refs; §8 has 4 sources and §1.2 is a table plus one paragraph.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #194 (open, main): project outcomes and all five prototype pages, closes #146; PR #145 (open, main): goal specification summaries added to the proposal; PR #193 and #186 (open, main): material detail view; record linked to its source PDF; PR #196, #192, #188, #180 (open, main): burgundy theme and navigation; references; use case; wireframe fix; PR #102 (open, main): page-5 analysis sequence diagram; 12 branches unmerged.

**To do in Sprint 4:**

1. Write §6 as the CPSC 491 plan for the Preview (Sun Nov 29): a task per §2 objective, milestones, hours, build order, assumptions (#147); merge PR #194 for §5.
2. Merge PR #145 and summarize each goal specification in §4 as prose; add a paragraph for Figures 1 and 4 for the Preview (Sun Nov 29).
3. Finish the §4 implementation section for search and analysis, and replace the 100-row planned-activities table with paragraphs ending in typed refs.
4. Replace `login.py`, `test_login.py` and the template text in `prototype/README.md`; run the Node tests in CI and fix the Run gates failure on main before your presentation (Tue Dec 8).
5. Assign #151-#167; move epic and story refs out of §4; fix wrong ref kinds; remove `sp:` from #38; add `sp:` to #28, #63, #67, #137-#139, #177, #178; link #178 and #195.
6. Stop committing straight to main; every change goes through a PR with a `Closes #N` line.

[↑ Back to all groups](#groups)

<a name="g08" id="g08"></a>

### G08 · Crime Busters: interactive crime map and database

*Normalizes public Orange County crime-call data into SQLite and shows it on a filterable Leaflet map with area summaries.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/miketruong91/CPSC490-G08-Crime-Busters)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 14, about 32 to go) and 5–6 pages for §5–§8 (now ≈ 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §6 as a CPSC 491 plan with hours per objective and rewrite §7 as a verified disclosure: the Preview is today.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 8 stories have child tasks. Closed legacy issues #45-#47 (labelled duplicate), #6 and #7 have no Sprint milestone; Task #100 (Word conversion files) is not linked in the proposal; Standalone tasks #49, #62, #79, #80, #83, #89, #95, #97, #100 carry no `sp:`; Goal 1 text in §4 on develop cites `[epic:#3]`, `[story:#4]`, `[story:#5]` and `[story:#28]`; epics and stories belong in §2 only; Sprint 1 PRs #37, #39, #40 lack `Closes #N`; every later PR has one. #27 is still open under past-due Sprint 3. |
| 2. Paper §0–§8 (`develop`, ≈ 14 of 45+ pages in §0–§4, ≈ 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ⚠️ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Link tables in place of prose: none; §4 is prose with typed refs at the end of each part. |
| 3. Prototype complete | ⚠️ partial | Flask map of 353 mapped records from three cities: city and crime-type filters, grouped markers, popups, and (per §4) a map-center radius with a frequency table. Not built or not tested yet: Charts (#20), date/time controls, marker selection #27 and combined-filter issues #29-#31 are open; #18, #19, #33, #34 still open though PRs #103, #104 merged. CI: develop run 11/28 21:22 PST green; Prototype job ran Install and test (Python) on team tests. main run 11/17 19:49 PST green. Tests: Nine team test files: normalize, load_db, area_filter, crime_frequency, app routes, normalize_city, multi_city_map, geocoding. |
| 4. Word export (`develop`) | ⚠️ partial | 60 issue citation(s) become small in-text tags; 51 issue(s) fill 3 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ⚠️ partial | The Flask and Leaflet map with radius summaries runs from a fresh clone with tests, but charts, §6-§7 are unfinished and the paper is far short of 45 pages for §0-§4. |

**Epic and story links outside §2:** 4 on `develop`: `[epic:#3]` in §4, `[story:#4]` in §4, `[story:#5]` in §4, `[story:#28]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 14: #100, #6, #7, #45, #46, #47, #49, #62, #79, #80, #83, #89, #95, #97. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 15 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #100. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 is one paragraph with no tasks per objective, no hours and no dates ("pending team planning"); write the CPSC 491 plan: tasks #13-#22, milestones, hours, assumptions; §7 is still a per-change log of ChatGPT drafting at about 100% with the template blockquote left in; state tools, fractions per artifact, and how you verified; §1.1 is now four prose paragraphs but the pros-and-cons table is gone; restore a comparison table across the cited tools and add sources to §8 (5 now); Goal 2 §4 grew to about 800 words; Goal 3 is still about 230 words and Goal 1 about 2,000; bring Goal 3 to the same depth; §4 Implemented modules and §5 (98 words, no run commands) lag the radius summary now on develop; update both, and delete the template line at the top; The paper is still far short of 45 pages for §0-§4, so §1, §3 and §4 Goal 3 must grow.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop is ahead of main by #94, #96, #98, #102, #103, #104, #106; release to main is still pending; branch 83-update-prototype-readme: 4 commits not in develop; merge or delete.

**To do in Sprint 4:**

1. Write §6 as the CPSC 491 plan with tasks, milestones, hours and assumptions, and rewrite §7 as a verified disclosure, for the Preview (Sun Nov 29).
2. Restore a pros-and-cons table in §1.1, add sources to §8, and give Goal 3 in §4 the depth of Goal 1, for the Preview (Sun Nov 29).
3. Update §4 Implemented modules and §5 for the radius summary and add run commands to §5.
4. Add date/time controls and the frequency chart (#20) to the page, plus marker selection #27 and combined filters #29-#31, each with a test per acceptance criterion, before your presentation (Tue Dec 8).
5. Move `[epic:#3]`, `[story:#4]`, `[story:#5]`, `[story:#28]` out of §4, link #100, and add `sp:` to the standalone tasks.
6. Release `develop` to main by PR with `Closes #N`; close #18, #19, #33, #34 and legacy #45-#47, #6, #7; delete branch 83-update-prototype-readme.

[↑ Back to all groups](#groups)

<a name="g09" id="g09"></a>

### G09 · Sigma Squad: Vehicle Maintenance Logger

*A web app that records vehicle service history and recommends next service by mileage rules.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 10, about 36 to go) and 5–6 pages for §5–§8 (now ≈ 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #132 so §5 and §6 land on develop for the Preview today, then merge release PR #110 so main shows the prototype.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 10 of 10 stories have child issues (#37 has #117, #118; #38 has #119). `sp:` sits under pointed parents on #129, #122, #120, #115, #112, #111, #101 and #57 (double counting); Six issues are not linked in proposal §4: #106, #115, #122, #125, #126, #129; PRs #116, #123, #127, #130 are open; #106 is closed with no Sprint milestone; #59 hangs off epic #28, not a story; Release PR #110 is still open, so main is scaffold; PR #20 (old draft) has no Closes line; every Sprint 3-4 PR has one. |
| 2. Paper §0–§8 (`develop`, ≈ 10 of 45+ pages in §0–§4, ≈ 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Template text 〈…〉 still in §5, §6 (13). Link tables in place of prose: §4 Specification and design documents is a table that indexes eight docs without summarizing them; Planned activities is a 53-row issue-link table with one intro paragraph. |
| 3. Prototype complete | ⚠️ partial | Vehicle selection, service-record API and CRUD, manual entry and CSV import forms, dashboard with edit/delete, mileage entry, status-label recommendations for three service types. Not built or not tested yet: Dashboard alerts Due Soon/Due Now (#117, #37), mileage window (#118), five-scenario end-to-end tests (#119, #38), nickname editing (#125, criterion 7 of #32), typed UI tests (#91). CI: develop 11/25 17:12 PST green: the Prototype job ran Install and test for Node and Python, so API and UI tests executed. main 10/22 green but scaffold only. Tests: Seven pytest files (vehicle and service-record APIs, label, engine, interval) and seven `tests/ui/*.test.js` page tests; `smoke_test.py`. |
| 4. Word export (`develop`) | ⚠️ partial | 63 issue citation(s) become small in-text tags; 63 issue(s) fill 3 table(s) in Appendix A; 13 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ⚠️ partial | The develop prototype runs with green CI and real tests, but alerts for #37 and the end-to-end suite for #38 are unbuilt, §5-§6 are template, and §4 is index-only. |

**Issues outside your epics, not linked yet:** 19 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 3 of them aren't linked anywhere yet: #122, #126, #106. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 and §6 are still template prompts with 〈…〉 placeholders on develop (PR #132 drafts them, open); §6 must be the CPSC 491 plan with hours per objective; Eight specs and design docs in `docs/specs/` and `docs/design/` are only indexed; summarize scope, requirements, acceptance criteria, open questions in §4 (PR #130 open); §3 is about 190 words: add alternatives beyond rules versus AI (Flask versus other stacks, SQLite versus hosted, React) with reasons; §1.2 is 103 words; No §4 implementation prose: describe the service-record API, entry and import forms, dashboard, label rule and tests, ending in task refs; §7 is a real disclosure but gives one overall figure (10%); add fractions for the prototype code. The paper is about 7,000 words, far from 45 pages.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #110 (open, develop to main): release of Sprint 2 and 3 work; main is still scaffold; PR #132 (open, develop): proposal §5 Project Outcomes and §6 Project Timeline; PR #130 (open, develop): §3 and §4 prose from the specs and design docs, closes #122; PR #128 (open, develop): five-scenario end-to-end validation for the engine (#119); PR #131, #127, #124, #123, #116 (open): check_repo_clean wrapper, double-bracket refs, Sprint 3 facts, files #122, four-label sync; branches feature/98-sprint-3-review (8 commits), feature/59-four-labels and eight more: not in develop.

**To do in Sprint 4:**

1. Merge PR #132 on develop for the Preview (Sun Nov 29), checking §6 is the CPSC 491 plan with hours per objective and §5 names repository, prototype and paper.
2. Merge PR #130, then check §4 carries the five specs and `docs/design/architecture.md` as prose, with an implementation subsection and rejected alternatives.
3. Merge release PR #110 with CI green on main so the default branch shows the prototype and proposal.
4. Merge PR #128 and build the dashboard alerts (#117), the mileage window (#118) and nickname editing (#125), then finish #91, before your presentation (Tue Dec 8).
5. Remove sp: from #129, #122, #120, #115, #112, #111, #101, #57; link #106, #115, #122, #125, #126, #129 in §4; give #106 a Sprint milestone.
6. Expand §3 alternatives and §1.2 as paragraphs, replace the work-item table with prose, and add code fractions to §7.

[↑ Back to all groups](#groups)

<a name="g10" id="g10"></a>

### G10 · Team Jiddak: StableScope, stablecoin wash-trading detection (sponsor SNX-3)

*Graph and anomaly-detection pipeline that flags wash trading in stablecoin transfers, with an investigation dashboard.* · **Sprint 4: Nov 17 – Dec 7** · presentation Tue Dec 8 · [repository](https://github.com/Alexander-Sanchez2/CPSC490-G10-Team_Jiddak)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 22, about 24 to go) and 5–6 pages for §5–§8 (now ≈ 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Replace the 〈…〉 front matter and write §5-§7 in proposal.md, then build the first dashboard story (#28) so Goal 3 exists for the demo.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 13 of 14 stories have child issues; #55 (Epic #24) has none; #28, #29 and #30 have only §4 writing tasks (#103, #104, #108). Story #55 has no child issue; #28, #29 and #30 have only §4 writing tasks; #88 (feature) carries sp: 4 under story #33, and #33 itself hangs off task #46; #56 carries sp: under pointed task #13; Seven issues are not linked in the proposal: #83, #88, #91, #92, #100, #104, #108; #90 and #94 are bare links, not typed refs; `[task:#3]` is untyped and `[task:#69]` points to an epic; #69 is linked outside §2; `[epic:#15]`, `[epic:#23]`, `[epic:#24]` and `[story:#25]` are cited in §4 (epics and stories belong in §2 only); Story #30 lost its assignee and closed story #38 has none; #73 and #74 (closed) have no Sprint milestone; 14 direct commits on main from before the last review; none since; all 44 PRs close an issue. |
| 2. Paper §0–§8 (`develop`, ≈ 22 of 45+ pages in §0–§4, ≈ 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ⚠️ §7 AI usage · ✅ §8 References. Template text 〈…〉 still in the header block (6). Link tables in place of prose: §4 Planned Activities (5 bullets) and Tracked Task Issues (about 30 bullets with one-line descriptions) are lists; Environment is bullets plus one paragraph; §5 is a bullet list. |
| 3. Prototype complete | ⚠️ partial | Goal 1 network model plus Goal 2 detection: six rules, features, anomaly model, risk score with evidence, injected-ring validation and reports via `demo.py` and `validate.py` on synthetic data. Not built or not tested yet: Goal 3 dashboard (#28-#30, #55), search and tracing; no UI. CI: develop 11/28 17:54 PST green (362426c); Prototype job ran Install and test (Python) on team code. main 11/17 14:24 PST still red on Repository harness (Run gates). Tests: Goal 1: 33 tests in two files; Goal 2: seven `test_goal2_*.py` files (features, heuristics, scoring, models, ground truth, review, integration); plus course `test_login.py`. |
| 4. Word export (`develop`) | ⚠️ partial | 63 issue citation(s) become small in-text tags; 55 issue(s) fill 4 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 6 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ⚠️ partial | Goals 1 and 2 run from the command line with tests, but Goal 3 and any UI are unbuilt, and front matter, §5-§7 still carry template or thin text. |

**Epic and story links outside §2:** 4 on `develop`: `[epic:#15]` in §4, `[epic:#23]` in §4, `[story:#25]` in §4, `[epic:#24]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 3: #6, #67, #77. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Paper, what to write:** Front matter still holds 〈StableScope〉, 〈10〉, 〈Jiddak〉, 〈SNX-3〉 and a 〈2026-05-17〉 date; replace them before the Preview; §6 is this fall's sprints 1-6 (weeks 5-16): thin. Replace with the CPSC 491 plan: tasks = §2 objectives, milestones, hours, assumptions, in build order; §5 is a deliverables bullet list plus a stale "Prototype (starting Sprint 2)" section; write prose on what Goals 1 and 2 demonstrate and how to run them; §4: Objectives 2.1, 2.4 and 3.1 now have prose, but Epic #23 and #24 specs still lack requirements and acceptance criteria; no implementation section; Objectives 3.2-3.4 are open (#104, #108); §7 is two table rows plus one verification sentence; §1 (155 words) and §1.1 (a table, few citations) are short. About 11,000 words, far from 45 pages.

**Merge first** (it doesn't count until it's in `develop` or `main`): develop is ahead of main: Goal 2 prototype and §4 prose are not on main; main CI is red; branch feat/69-goal1-network-model-prototype: 2 unmerged commits not in develop.

**To do in Sprint 4:**

1. Replace every 〈…〉 in the front matter, then rewrite §5, §6 and §7 as prose for the Preview (Sun Nov 29); §6 is the CPSC 491 plan with hours.
2. Build a minimal dashboard (#28, then #29 and #30) with a test per acceptance criterion before your presentation (Tue Dec 8).
3. Fix the Run gates failure on main and release develop to main by PR at sprint end (Dec 7); keep direct commits off main.
4. Write a §4 Implementation section for `stablescope/`, `stablescope_detection/` and their tests; add requirements and acceptance criteria to the Epic #23 and #24 specs.
5. Create a child issue under #55; assign #30; drop sp: from #88 and #56; link #83, #88, #91, #92, #100, #104, #108 as typed refs in §4; keep epic and story refs in §2.
6. Expand §1, §1.1 and §7 (verification method, AI fractions for the prototype code) for the Preview (Sun Nov 29).

[↑ Back to all groups](#groups)

<a name="g11" id="g11"></a>

### G11 · 5 Guys: Marathon Tracker

*Phone app records a marathon runner's GPS to Firebase; spectators follow on a web page; pace and finish-time prediction.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/markachavez2003-lab/CPSC490-G11-5Guys)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 20, about 26 to go) and 5–6 pages for §5–§8 (now ≈ 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #106 so §5 and §6 stop being template text on `main`, then build the spectator view (#69); the demo and three stories wait on it.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 6 of 6 stories have child issues (#28-#33); 50 of 58 issues linked from the proposal. Not linked from `proposal/proposal.md`: #89, #90, #94, #95, #96, #97 (11/26) and new #100, #105 (11/29); `develop` is still the login scaffold; PRs #99, #101-#104 merged straight into `main` while `develop` exists; Stories #28, #29, #30, #31, #33 still open; features #63, #69, #71, #74 have no merged PR; Open task #105 carries its own `sp:`; PRs #106 and #107 (closes #105, #23) are open against `main`; One old direct commit (`.github` scaffold) on main and develop; every PR closes an issue. |
| 2. Paper §0–§8 (`main`, ≈ 20 of 45+ pages in §0–§4, ≈ 1 in §5–§8) | ⚠️ partial | ⚠️ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in the header block, §1, §5, §6 (15). Link tables in place of prose: §4 "Specification and design documents" is a 4-row link table with a 〈…〉 note left under it; only the Goal 3 spec is summarized in prose. |
| 3. Prototype complete | ⚠️ partial | Expo app with Firebase client, runner GPS tracking (`runner-app/tracking.js`), Firestore smoke test, pace calculation and baseline finish-time prediction (`prediction/finish_time.py`, evaluation on three simulated races). Not built or not tested yet: Spectator view (#69), posts (#63, #74), route map (#71); pace display in `App.js` is simulated; prediction not wired to GPS; stories #28-#31, #33 open. CI: main green 798a390 (11/28 PST); Prototype job ran Node install and test (jest) and Python install and test on team code. develop green but only the login scaffold. Tests: 4 test files: `__tests__/App.test.js`, `__tests__/tracking.test.js` (jest), `prediction/test_pace.py`, `prediction/test_finish_time.py`; none for posts or spectator. |
| 4. Word export (`main`) | ⚠️ partial | 84 issue citation(s) become small in-text tags; 51 issue(s) fill 4 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo; 15 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | Only phone-GPS-to-Firestore and offline pace/finish-time run; the spectator view and posts are unbuilt, and §5 and §6 are still template text on main. |

**Issues outside your epics, not linked yet:** 17 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 7 of them aren't linked anywhere yet: #94, #96, #105, #89, #90, #95, #97. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Outcomes and §6 Timeline are still template quote blocks and 〈…〉 placeholders on `main`; PR #106 (open) holds the draft. Merge it with hours per objective; §0 Abstract still describes an ML performance-analysis app, not Goals 1-3; §1 and §1.1 keep template quote blocks and a 〈Your survey〉 placeholder; §4 specs and design: only Goal 3 is in prose; carry the Goal 1 and Goal 2 specs, data model and decisions with rejected alternatives from `docs/`; §4 has no titled Environment section (tech stack is one line in Planned activities); the Firebase setup text is a first-person how-to with typos; §7 contradicts itself (proposal "none written by AI" vs a member using AI for outlines and reference paragraphs); §8 has four entries, two bare. About 10,500 words.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #106 (open, base main) - §5 Outcomes and §6 Timeline draft, closes #105; PR #107 (open, base main) - reference doc and Markdown-to-Word conversion script, closes #23; branch develop - stale login scaffold; bring up to date with main or retire; branch add-folders-conversion has 117 commits not in develop.

**To do in Sprint 4:**

1. Build the spectator view (#69) in `prototype/spectator-view/` so a runner position reaches a web page through Firestore, with a test per acceptance criterion, before your presentation (Thu Dec 3).
2. Build posts (#63, #74) and the route map (#71); wire `prediction/finish_time.py` to recorded GPS; close each story with a merged PR that says `Closes #N`.
3. For the Preview (Sun Nov 29) merge #106 so §5 Outcomes and §6 Timeline are on `main`; give §6 hours per objective, order of build and assumptions for CPSC 491.
4. Rewrite §0 to match Goals 1-3; remove every quote block and 〈…〉 placeholder in §0-§4; fix the §1.1 table cell and typos; make §7 consistent.
5. Carry the Goal 1 and Goal 2 specs, data model and architecture decisions with rejected alternatives from `docs/` into §4 prose; add a titled Environment section with a reason per tool.
6. Link #89, #90, #94-#97, #100, #105 as typed refs in §4, merge #106 and #107, and settle the `develop`/`main` stream.

[↑ Back to all groups](#groups)

<a name="g12" id="g12"></a>

### G12 · ACJMM: Explainable 6G Waveform Classification

*Python app that finds signal peaks in 6G captures, classifies waveform and modulation, and explains the decision.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/CharlesSinde/CPSC490-G12-ACJMM)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 18, about 28 to go) and 5–6 pages for §5–§8 (now ≈ 4); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge the waveform family gate (#181) and CLI integration (#180), because the demo needs one working end-to-end path; then add hours to §6.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 10 of 16 stories have child issues; #67, #69, #70, #71, #84, #95 have none. Stories #67, #69, #70, #71, #84, #95 have no child feature, task or sub-task; Issues created since Sprint 2 and not in the proposal on develop: #176, #172, #165, #163, #158, #157, #147, #103, #95; Stories #70 and #71 have no assignee or Sprint milestone; #103 is untyped with no assignee, milestone or `sp:`; Tasks #172 (under epic #60) and #163 (under epic #58) hang straight under an epic and carry sp:1; task #161 carries sp:3 under story #126; Wrong-kind refs: `[task:#67]` (twice) is a story, `[task:#169]`, `[task:#164]`, `[task:#162]` are sub-tasks, `[task:#88]`, `[task:#97]` are features; Standalone tasks with no `sp:`: #176, #168, #147, #112, #100, #85. |
| 2. Paper §0–§8 (`develop`, ≈ 18 of 45+ pages in §0–§4, ≈ 4 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. |
| 3. Prototype complete | ⚠️ partial | CLI and GUI run peak picking (baseline v1.4, CV model), channelizer, calibration with Unknown abstention, Captum attribution, transformer AMC module; 149 tests pass per §5. Not built or not tested yet: Waveform family gate (#142, #143, PR #181 open), CLI wired to the full pipeline (#161, PR #180 open), re-classifier stories #70, #71; channelizer not called by any entry point. CI: develop green ee77714 (11/29 11:44 PST); Repository harness green and Prototype job ran Install and test (Python) on team code. main is the 10-16 login scaffold, also green. Tests: Test files in `prototype/tests/`: peak pickers, channelizer, calibration, attribution, CLI, pipeline gate, OFDM, training, transformer, modulation classifier. |
| 4. Word export (`develop`) | ✅ done | 117 issue citation(s) become small in-text tags; 66 issue(s) fill 3 table(s) in Appendix A. |
| Ready to present | ❌ not ready | Peak-picker and XAI demo runs from develop, but family gate and pipeline integration are unmerged, and §6 hours and the specs are not paper quality. |

**Issues under no story, without points:** 7: #176, #85, #100, #103, #112, #147, #168. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 10 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 2 of them aren't linked anywhere yet: #95, #103. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 is now a dated CPSC 491 plan with dependencies and assumptions (PR #177), but no estimated hours per work package; add an hours column: still thin; §4 Environment and resources names Python libraries without reasons; add why MATLAB, PyTorch, Captum, h5py and where the data lives; §4 specs: Goal 1 now has a spec paragraph for `docs/specs/signal-detection-preprocessing.md` (#175); Goals 4 and 5 still get a sentence each. Add requirements and acceptance criteria; §1.2 P2 and P3 are one sentence each; expand them into paragraphs with issue refs; §4 implementation lacks the waveform-family gate and `modulation_classification/`; add them once PR #181 merges. About 11,000 words.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #181 (open, develop) - waveform family gate that can return Unknown, #142; PR #180 (open, develop) - reconcile and integrate the CLI with the analysis pipeline, #161; branch develop - real prototype and §4 work; main is the scaffold, release it at sprint end; branches Application-Structure, docs/team-documentation - commits not in develop.

**To do in Sprint 4:**

1. Merge PRs #181 (#142) and #180 (#161), then build #143 and one end-to-end entry point; add a test per acceptance criterion before your presentation (Thu Dec 3).
2. For the Preview (Sun Nov 29) add an estimated-hours column to the §6 tables, one number per work package.
3. Add a reason per tool to §4 Environment and describe the waveform-family gate and `modulation_classification/` in Implementation.
4. Add per-epic specs for Goals 4 and 5 (requirements, acceptance criteria, open questions); expand §1.2 so P2 and P3 are paragraphs.
5. Link #176, #172, #165, #163, #158, #157, #147, #103, #95 in §4 as typed refs, add children for stories #67, #69, #70, #71, #84, #95, and give #70, #71 a milestone and assignee.
6. Open the sprint-end develop-to-main PR so main carries the real prototype.

[↑ Back to all groups](#groups)

<a name="g13" id="g13"></a>

### G13 · BYKX: A.M.I.Y.A. Assignment Motivation Assistant

*Windows desktop app (Python core, JavaScript UI) for assignments, suggested deadlines, progress and reminders.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/ktnwin/CPSC490-G13-BYKX)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 7, about 39 to go) and 5–6 pages for §5–§8 (now ≈ 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge the five open feature PRs, then rewrite `prototype/README.md` and rename the test file so CI exercises the app.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 9 of 9 stories have child features and tasks (#19-#27 via features #53-#102 and tasks #55-#106). Only 8 of 84 linked issues are closed; tasks #56, #57, #61, #62, #130 and feature #53 have open PRs #144, #145, #147, #148, #153, #155; #93, #94, #124 and #47 have no Sprint milestone; #13 has no assignee or milestone; #139, #125 (3 assignees), #126, #124, #123, #122 (2), #111 and #107 (4) break one-assignee-per-issue; 4 issues are not in proposal.md (#131, #124, #113, #107); refs like `taskL#127`, `[task:#139]` and #119's wrong URL are malformed; Merged PR #150 has no Closes; older PRs #1, #3, #4, #9, #36, #117 lack issues. |
| 2. Paper §0–§8 (`develop`, ≈ 7 of 45+ pages in §0–§4, ≈ 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ⚠️ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Link tables in place of prose: §4 Planned Activities is a 17-row issue table (16 link rows) with no prose; below it are 40 one-line task sentences, each just a ref. §1.1 is a table only. |
| 3. Prototype complete | ⚠️ partial | `A.M.I.Y.A.core/` has app, database, models, assignment and deadline services; the Electron/Vite UI has a task modal. Form, storage and edit PRs are unmerged. Not built or not tested yet: Nearly all of Goals 1-3: form validation, storage, edit/delete, suggested deadline UI, override, extension, progress slider, reminders (#53-#106 open). CI: develop green 11/16 (8be40c7), main green 11/14 (3c0d601); Prototype job ran only the Python step; the UI `package.json` is in a subfolder, so Node was skipped. Tests: One file, `A.M.I.Y.A.core/tests/TestAssignments.py`; its name does not match pytest discovery, so CI likely does not run it. |
| 4. Word export (`develop`) | ⚠️ partial | 102 issue citation(s) become small in-text tags; 84 issue(s) fill 5 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it. |
| Ready to present | ❌ not ready | Prototype runs a thin core and UI shell; most stories are open, no run steps exist, and §6, §7 and §4 implementation are not written. |

**Issues under no story, without points:** 32: #122, #123, #125, #126, #127, #129, #130, #136, #137, #142, #8, #10, #11, #12, #13, #15, #31, #32, #33, #34, and more. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 22 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 4 of them aren't linked anywhere yet: #107, #113, #124, #131. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 Timeline lists this fall's four sprints, which is the wrong content. Write the CPSC 491 plan: objectives as tasks, hours, build order, assumptions; §7 AI Usage says "None as of this moment." Disclose tools, tasks, fraction per artifact and how the team verified output; §1.1 has a pros-and-cons table but no prose on what A.M.I.Y.A. does differently; §1.2 is 68 words; only four references; §4 Environment gives no reason per tool and no data store; specs are three one-paragraph summaries linking `docs/specs/specs-G1.md` to `specs-G3.md`; §4 design is wireframes only: add system context, components, data model (`docs/design/ER_DIAGRAMS.md`), data flow, decisions; no Implementation section; §5 omits how to run.

**Merge first** (it doesn't count until it's in `develop` or `main`): PRs #144, #145, #147, #148 (open): form validation, local data, edit/delete, confirmation; PR #153 (open): assignment UI feature #53; PR #155 (open): frontend class diagram, task #130, `docs/design/diagrams/classdiagram-frontend.md`; branches task/111-specification-details, task/122-high-level-architecture-diagram: unmerged commits; PRs #134, #135 closed; branches task/136-related-work-format, task/141-planned-activities: unmerged §1.1 and §4 writing; open PRs.

**To do in Sprint 4:**

1. Merge PRs #144, #145, #147, #148, #153 with `Closes #N`, then build storage, suggested deadline, progress slider and reminders, one story at a time.
2. Rewrite `prototype/README.md` with install, run and test commands for the core and the UI before your presentation (Thu Dec 3).
3. Rename `TestAssignments.py` to `test_assignments.py` and add one test per acceptance criterion in `docs/specs/specs-G1.md` through `specs-G3.md`.
4. For the Preview (today, Sun Nov 29) rewrite §6 as the CPSC 491 plan and §7 as a real AI disclosure; merge the §1.1 and Planned Activities branches and expand §1.2 into prose.
5. Write §4 Environment with a reason per tool, an Implementation section, and carry specs, the ER design and the frontend class diagram (#155) into §4 prose.
6. Add Sprint milestones to #93, #94, #124, one assignee per issue, and fix the malformed refs in the Planned Activities table.

[↑ Back to all groups](#groups)

<a name="g14" id="g14"></a>

### G14 · G14: Cyber Sandbox (Cyber Squad)

*Offline PySide6 desktop sandbox where beginners investigate and contain simulated malware, with AI-generated scenarios.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/jvillacorte/CPSC490-G14-Cyber-Squad)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 10, about 36 to go) and 5–6 pages for §5–§8 (now ≈ 0); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PRs #179-#181 and write §5 and §7 in `proposal/proposal.md` for the Sun Nov 29 Preview, since both are still template text.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 18 of 18 stories have child issues (feature, task, sub-task); epics #22 and #23 sit above them. About 40 Sprint 4 children (#136-#175, minus #140) plus #114, #115 have no Sprint milestone; `sp:` remains on #99, a task under story #25; points belong on the story only; #88 and #92 have no assignee; #79, #80, #81, #44 and #45 have several; Sprint 4 meeting #177 is not in the proposal and has no assignee; #91 and #92 are cited as plain links, not typed refs; Of the Sprint 4 children #136-#175 none is closed; only #126, #129, #130 (PRs #127, #131) are done, and #115 is still open; PR #50 (Goal 2 spec) has no issue; §4 cites story #24 and §1 cites task #113. |
| 2. Paper §0–§8 (`develop`, ≈ 10 of 45+ pages in §0–§4, ≈ 0 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ✅ §8 References. Template text 〈…〉 still in §5, §6, §7 (14). Link tables in place of prose: §4 "Specification and design documents" opens with an 11-row link table, but each document then gets a prose summary; planned activities are prose paragraphs with refs. |
| 3. Prototype complete | ⚠️ partial | PySide6 start menu loads a sample or JSON scenario validated by Pydantic; user browses, creates and deletes simulated files in memory; optional Ollama generator script. Not built or not tested yet: Process manager, log and network viewers, malware behaviors, response and lifecycle controls, scenario configuration, NRP.ai integration, action log, report, hints (#139-#175). CI: main green 11/12 (ec16018), develop green 11/12 (2a0c3b8); Prototype job ran Install and test (Python) on team code, and CI fails if no tests are collected. Tests: 5 test files in `prototype/tests/`: scenario model, loader, simulation engine, scenario generator, UI (Qt offscreen); none for unbuilt stories. |
| 4. Word export (`develop`) | ⚠️ partial | 176 issue citation(s) become small in-text tags; 119 issue(s) fill 6 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 14 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | Only the file view and JSON loader work; most of the 18 stories are unbuilt and §5-§7 are template text, so neither paper nor prototype is complete. |

**Epic and story links outside §2:** 2 on `develop`: `[story:#24]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 7: #140, #177, #13, #88, #91, #92, #134. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 12 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 1 of them aren't linked anywhere yet: #177. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Outcomes is still the template quote and 〈…〉 placeholder. Write two paragraphs naming repository, prototype and paper, what it demonstrates and how to run it; §6 Timeline is template text and an empty 〈…〉 table. Write the CPSC 491 plan: objectives as tasks, hours, milestones, build order, assumptions; §7 AI Usage is the template placeholder. Disclose tools, tasks, fraction per artifact (proposal, diagrams, code) and how you verified output; §3 still says 'Sprint 2 priorities'; rewrite it to match the prototype. §1.2 has spelling errors; §2 is a 20-line bullet list; §4 implementation covers `ui/`, `sim/`, `scenario/`; extend as process, log and network views and AI generation land. §8 has five sources, all competitor sites.

**Merge first** (it doesn't count until it's in `develop` or `main`): PRs #179, #180, #181 (open, develop) - §6 spring timeline, §1.1 simulator comparison, §4 requirements and design narrative; PR #178 (open, develop) - file information on inspect, #25 AC2, with tests and README; branch develop - holds the fuller proposal (57k characters vs 50k on main); release it to main at sprint end.

**To do in Sprint 4:**

1. Merge PRs #179, #180, #181 into develop for the Preview (Sun Nov 29), then write §5 Outcomes and §7 AI Usage; check §6 has hours per objective, milestones and assumptions.
2. Merge PR #178 and build the simulated process manager, log viewer and network viewer (#139, #143, #105 design) with a test per acceptance criterion before your presentation (Thu Dec 3).
3. Implement malware behaviors, response controls and scenario lifecycle (#146, #149, #152), then scenario configuration, NRP.ai adapter, action log and report (#155-#167).
4. Add a Sprint milestone to the Sprint 4 children (#136-#175) and #114, #115; give #88 and #92 one owner; remove `sp:` from #99.
5. Rewrite §3 (still 'Sprint 2 priorities') to match the prototype; proofread §1.2; turn §2 bullets into sentences.
6. Link #177 as a typed ref in §4, then release develop to main at sprint end (Dec 2).

[↑ Back to all groups](#groups)

<a name="g15" id="g15"></a>

### G15 · HIBBI-01: ECS game engine and game demo

*C++ OpenGL 3.3 entity-component-system engine plus a game demo to measure performance on old hardware.* · **Sprint 4: Nov 12 – Dec 2** · presentation Thu Dec 3 · [repository](https://github.com/Isaiah714/CPSC490-G15-HIBBI-01)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 5, about 41 to go) and 5–6 pages for §5–§8 (now ≈ 0); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Build a first playable slice of the game demo (enemies, #26) in `prototype/game/`, since the demo and four stories have no code yet.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 4 of 8 stories have child issues (#30, #31, #32, #33); #26-#29 have none. Stories #26, #27, #28, #29 (game demo) still have no child feature, task or sub-task; `proposal/proposal.md` has 0 typed refs: bare `#N` cells and untyped `[story:https://...]` parents in the §4 table; #46 and new #101 are under story #32 yet carry `sp: 2`; Eighteen issues are not in the proposal: #43, #76, #78, #82, #84, #86-#94, #96, #97, #100, #101; #86-#88 and #94 are untyped; Standalone issues #86-#91, #94, #96, #100 and older ones have no `sp:`; #43 has no milestone, #44 no assignee; Stories #26-#30, #32, #33 each have 2 assignees; one assignee per issue. |
| 2. Paper §0–§8 (`main`, ≈ 5 of 45+ pages in §0–§4, ≈ 0 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ⚠️ §4 Environment · ⚠️ §4 Specs · ❌ §4 Design · ⚠️ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in §5, §6, §7 (14). Link tables in place of prose: §4 "Specification and design documents" is a 4-row link table; "Planned activities" is a 38-row table with no prose; §1.2 and §2 are a table and a bullet list. |
| 3. Prototype complete | ⚠️ partial | CMake project (SDL3, Assimp, ImGui, GLM) reorganized into `prototype/engine/` and `prototype/game/` (PR #99): ECS core, transform, mesh and camera components, orbit camera, renderer, model loader. Not built or not tested yet: Game demo stories #26-#29 (headers only in `prototype/game/include/`, no gameplay), multiplatform proof (#31), lighting, texture (#93, #97), loop cycle (#101), editor (#33). CI: develop green d42020f (11/28 21:36 PST); main green 11/12 PST (43fce39). Prototype job detected CMake, installed graphics libraries, configured, built C++ and ran Tests (CMake). Tests: README names target `test_engine_components` (`tests/test.cpp`, basic ECS checks); no tests for camera, renderer or game code. |
| 4. Word export (`main`) | ⚠️ partial | 2 issue citation(s) become small in-text tags; 2 issue(s) fill 1 table(s) in Appendix A; 25 issue URL(s) stay in the text because they aren't written as links (use `[task:#N](https://github.com/OWNER/REPO/issues/N)`); your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 14 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | The engine builds and a basic ECS test passes, but no game demo exists, and §4 design, implementation and §5-§7 are unwritten. |

**Issues under no story, without points:** 25: #86, #87, #88, #89, #90, #91, #96, #100, #43, #44, #47, #48, #49, #50, #54, #57, #58, #61, #64, #70, and more. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 29 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 12 of them aren't linked anywhere yet: #86, #87, #88, #89, #90, #91, #96, #100, #43, #76, #78, #94. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Outcomes, §6 Timeline and §7 AI Usage are still the template quote blocks and 〈…〉 placeholders; write all three, with the CPSC 491 plan and hours (#91); §4 specs: summarize `docs/specs/game-engine.md` and `game-demo.md` in prose (scope, FR/NFR, acceptance criteria, open questions); today only file names appear (#87); §4 design: write components, ECS data model, data flow, decisions with rejected alternatives, undesigned parts from `docs/design/architecture.md`; §4 environment is one line per tool (PR #102 open, not merged); Figures 1 and 2 have captions but no explaining paragraph; no implementation section (#90); §8 has four bare URLs with no author or title, and the [2]-[4] numbers in §1.1 do not match the table. The paper is about 2,900 words.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #102 (open, develop) - expands §4 environment, closes #88; branch feature/88-proposal-environment; branch 33-objective-24-implement-visual-editor-...: 1 commit not in develop; develop is ahead of main by PRs #85, #95, #98, #99; release it at sprint end (Wed Dec 2).

**To do in Sprint 4:**

1. Build the game demo stories #26-#29 (3 enemies, gameplay loop, input, building) in `prototype/game/`, with a test per acceptance criterion before your presentation (Thu Dec 3).
2. For the Preview (today, Sun Nov 29) write §5 Outcomes, §6 Timeline for CPSC 491 (objectives, hours, milestones, assumptions) and §7 AI Usage with tools, tasks and fractions.
3. Merge PR #102, then write §4 Specifications and Design as prose from `docs/specs/game-engine.md`, `game-demo.md` and `docs/design/architecture.md`, with decisions and rejected alternatives (#87).
4. Add a §4 Implementation section on what the CMake prototype builds and tests, citing #63, #66, #67, #82, #84, #92; explain Figures 1 and 2 in prose (#89, #90).
5. Create child issues under stories #26-#29, remove `sp:` from #46 and #101, and rewrite the §4 table with typed refs including #76, #78, #82, #84, #86-#94, #96, #97, #100, #101.
6. Merge the #33 branch with `Closes #N`; fix the 〈…〉 title in `prototype/README.md`, complete the four §8 entries, and release develop to main.

[↑ Back to all groups](#groups)

<a name="g16" id="g16"></a>

### G16 · G16: BridgeWatch, real-time cross-chain bridge exploit detection (SNX-3)

*Monitors cross-chain bridge vaults, learns normal outflow, and alerts on drains with measured false alarms.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/garybs16/CPSC490-G16-Neuroprosthetic)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 28, about 18 to go) and 5–6 pages for §5–§8 (now ≈ 4); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Find out why the Repository harness failed at Run gates on `main` (d7d3473), then run the false-alarm count on the SonarX Jul-Oct window (#123).

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 7 of 9 stories have child issues (#14, #15, #17-#21); closed #5 and #16 have none. Closed stories #5 and #16 have no child issues; PRs #75 and #35 have no `Closes #N`, both closed and old; every PR since #129 (through #141) closes an issue. |
| 2. Paper §0–§8 (`develop`, ≈ 28 of 45+ pages in §0–§4, ≈ 4 in §5–§8) | ✅ done | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ✅ §5 Outcomes · ✅ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ✅ §8 References. Link tables in place of prose: Table 9 indexes the specs and design doc and Table 11 is the CPSC 491 schedule; each is backed by prose, so no section depends on a table alone. |
| 3. Prototype complete | ⚠️ partial | Detector, SQLite store, Ethereum poller, SonarX Snowflake-share source and cross-check (#124, #136), five-hack replay, false-alarm evaluation, Slack notifier, FastAPI API, dashboard, demo mode. Not built or not tested yet: No live SonarX stream; false alarms on the SonarX window (#123), both-sides data check (#120) and stretch #19 not done; replay met target on 3 of 5. CI: develop ab4a954 green 11/29 11:00 PST, Prototype job ran Install and test (Python); main d7d3473 (11/28 12:57 PST, release 0.5) Prototype job green but Repository harness failed at Run gates. Tests: Four files in `prototype/tests/` (detector, live loop, baseline, data pipeline); PR #129 added dashboard FR-1, FR-2, FR-4 criteria; proposal reports sixty tests. |
| 4. Word export (`develop`) | ✅ done | 92 issue citation(s) become small in-text tags; 60 issue(s) fill 4 table(s) in Appendix A. |
| Ready to present | ⚠️ partial | Paper has every section drafted and the prototype runs in four modes on green develop CI, with user test done; SonarX false-alarm count (#123) is open and main's harness run failed. |

**Paper, what to write:** §0-§4 is about 13,800 words on develop (§4 8,400), roughly 28 pages against the 45-page bar; add about 8,000 words, mostly in §4 and §1; `main` lacks develop's §3 worked Orbit example and settings rationale (+2,050 words) and #136-#138 text; release develop to main again before the final; §6 still says 3.2 is "unchanged" and no fall work touched the user test, but §4 reports the four sessions (#122); update §6 and cite the results in §5; §5 describes the SonarX load but not the cross-check (#136) or the user-test result; add both, and #123 once the SonarX false-alarm count is run; §7 fractions are a `git blame` upper bound; add which parts the team rewrote by hand and who verified each.

**Merge first** (it doesn't count until it's in `develop` or `main`): branch 93-cpsc491-timeline: 1 commit not in develop; §6 already merged, so merge by PR or delete; develop to main - §3 worked example, #136-#138 results; main lacks them.

**To do in Sprint 4:**

1. Run #123 (false alarms on the SonarX Jul-Oct window) and #120 before your presentation (Thu Dec 10); add the results to §4 and §5.
2. Write a test in `prototype/tests/` for each acceptance criterion of Objectives 2.2, 2.3 and 3.1, and fix the Harmony and Ronin replay misses (#97).
3. Open the failed Repository harness run on `main` (d7d3473, Run gates step), fix the gate on develop, and make the release green.
4. For the Preview (Sun Nov 29) correct the stale user-test line in §6 and add the #122 and #136 results to §5; keep growing §1 and §4 toward 45 pages.
5. Add the SonarX data section the README points to (`--sonarx` run step, share window), merge or delete `93-cpsc491-timeline`, and release develop to main once at the end of Sprint 4 (Wed Dec 9).

[↑ Back to all groups](#groups)

<a name="g17" id="g17"></a>

### G17 · G17: SonicScape, galaxy-style music discovery map with swipe feedback

*A game-like map of genres, artists and songs where swipes steer personalized music discovery.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/vibhorbh/CPSC490-G17-SonicScape)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 15, about 31 to go) and 5–6 pages for §5–§8 (now ≈ 0); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Replace the template text in §5 to §8 of `proposal/proposal.md` with real content, starting with §6 hours per objective for CPSC 491, for the Preview (Sun Nov 29).

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 4 of 6 stories have child issues (#25, #27, #29, #30); #26 and #28 have none (tasks #46, #47, #53 hang off epic #21). `sp:` on 11 tasks under a story or under pointed tasks (#41-#43, #49, #51, #55, #57-#59, #65, #68); Eleven issues are not in the proposal: #41, #49, #51, #55, #57-#59, #62-#64, #76; 9 of 18 linked refs are untyped; #49 and #55 have no assignee; #74 has two and #76 three; #64 has no type label; Tasks hang off epics or other tasks: #46, #47, #53, #62 under epics; #51, #58, #59, #74, #76 under tasks; Standalone #62, #63, #64, #74 and #76 carry no `sp:`; 18 merged PRs lack `Closes #N`, including recent #75 and #67; main has 32 direct commits; Stories #29 and #30 are still open although login PRs #69 and #70 merged. |
| 2. Paper §0–§8 (`main`, ≈ 15 of 45+ pages in §0–§4, ≈ 0 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ⚠️ §1.2 Problem · ⚠️ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ✅ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ❌ §4 Implementation · ⚠️ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ❌ §8 References. Template text 〈…〉 still in §5, §6, §7, §8 (15). Link tables in place of prose: §1.1 and §1.2 are tables, §2 is nine bullets, the spec and design index is a link table, and Planned activities is a 7-row table with no prose. |
| 3. Prototype complete | ⚠️ partial | Arcade login and preferences screens (#62), swipe on the main screen (#72), SQLite `db.py` and `schema.sql` (#64), Last.fm client; not shown wired end to end. Not built or not tested yet: Galaxy map, recommendations (#26, #28), persisted swipe history and restore on sign-in (#30); no test for any acceptance criterion. CI: main c2f301d (11/18 PST) green; Prototype job ran Install and test (Python), but no `prototype/tests/` exists, so CI tests no team code. No develop branch. Tests: none; no `prototype/tests/` folder although the README claims four tests. |
| 4. Word export (`main`) | ⚠️ partial | 16 issue citation(s) become small in-text tags; 16 issue(s) fill 3 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 15 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | §5 to §8 are template text, the paper is far from 50 pages, and the prototype has screens and a database but no end-to-end flow or tests. |

**Issues under no story, without points:** 3: #62, #63, #64. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 2 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 2 of them aren't linked anywhere yet: #63, #64. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Project Outcomes, §6 Project Timeline, §7 AI Usage and §8 References still hold the template text; write all four, with CPSC 491 hours in §6; §1.1 is a four-row table with no prose and no citations; §8 has only the template examples. Add paragraphs arguing the difference, cited [1] onward; §1.2 is a table and §2 is bullets; write the problem statements and each epic and story as paragraphs ending in typed refs; §4 has no implementation details; describe `prototype/src/sonicscape` (screens, swipe, `db.py`, `lastfm.py`) with task refs; Whole paper is about 7,500 words; far short of 50 pages. Planned activities needs Sprint 3 and 4 work in prose.

**Merge first** (it doesn't count until it's in `develop` or `main`): branch feature/76-Proposal-building - 2 commits not in main (task #76); open a PR with `Closes #76` or delete.

**To do in Sprint 4:**

1. Write §5 Outcomes, §6 CPSC 491 Timeline with hours, §7 AI Usage with fractions and §8 References for the Preview (Sun Nov 29).
2. Rewrite §1.1, §1.2 and §2 as prose ending in typed refs, and cite sources numbered from [1] in §8.
3. Build the galaxy map and recommendations (#26, #28), then connect login, map, swipe and `db.py` so one run works end to end.
4. Add `prototype/tests/` with a test per acceptance criterion and fix the README run and test sections.
5. Remove `sp:` from child tasks, assign #49 and #55, link the eleven unlinked issues (#41, #49, #51, #55, #57-#59, #62-#64, #76) in §4 as typed refs, and give standalone tasks their own `sp:`.
6. Add Implementation details and Sprint 3 and 4 planned activities in prose to §4, and export the Mermaid figures as images.

[↑ Back to all groups](#groups)

<a name="g18" id="g18"></a>

### G18 · G18: Project Rogue, 2D action roguelite with flexible builds (Unity)

*A Unity 2D action roguelite where builds develop through weapons, attributes and branching three-Act runs.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/austin2578/CPSC490-G18-ProStrats)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 11, about 35 to go) and 5–6 pages for §5–§8 (now ≈ 2); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §6 and §8 of `proposal/proposal.md` on develop (hours per objective, cited sources), so the Preview (Sun Nov 29) has every section drafted.

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 3 of 10 stories have child issues (#32 via #72, #35 via #64, #41 via #48); #33, #34, #36-#40 have none. #64 (under story #35) carries `sp:`; #65, #56, #53 sit directly under an epic; #20, #18, #15, #5 under tasks; #74 and #58 have no Sprint milestone; #26 and #13 are untyped with no milestone; #79 has no type label; Twelve issues are not linked from proposal.md, among them new #93 and #88-#91; #76, #74, #61, #26, #13 have no `sp:`; Epics #29-#31 are cited in §1 and stories #32-#41 in §4; epics and stories belong in §2 only (§4 refs also call epics `task`); PR #97 (references, #90) is open against `main` while `develop` exists; PRs #80 and #82 have no `Closes`. |
| 2. Paper §0–§8 (`develop`, ≈ 11 of 45+ pages in §0–§4, ≈ 2 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ✅ §1 Intro · ✅ §1.1 Related work · ⚠️ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ⚠️ §4 Diagrams · ⚠️ §4 Implementation · ⚠️ §4 Planned activities · ⚠️ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ✅ §7 AI usage · ❌ §8 References. Template text 〈…〉 still in §6, §8 (13). Link tables in place of prose: §4 Planned activities is still a 28-row issue table with four short paragraphs; the spec and design index now has a paragraph per spec. |
| 3. Prototype complete | ⚠️ partial | Unity 6 project on develop: title screen, pause, retry and a one-room arena with three temporary enemies and an exit (#79); classes (#81), rooms (#83), run progression (#84). Not built or not tested yet: Enemies and encounters (#38), branching three-Act map (#39), playtests (#41), boons (#64); arena is one room, not a run; no automated tests. CI: develop b36e277 green 11/28 23:20 PST and main d6e8c9a green 11/4; Prototype job ran only Install and test (Python) on the scaffold, so no Unity code was compiled or tested. Tests: No automated tests; Editor scripts `ClassVerification.cs`, `ProgressionVerification.cs`, `MenuFlowVerification.cs` and the `Test_Combat` scene serve as manual checks. |
| 4. Word export (`develop`) | ⚠️ partial | 73 issue citation(s) become small in-text tags; 53 issue(s) fill 4 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 13 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ⚠️ partial | Title screen, arena, classes, rooms and progression run from develop, but §6 and §8 are still template, §5 is out of date, and the run map is unbuilt. |

**Epic and story links outside §2:** 16 on `develop`: `[epic:#29]` in §1, `[epic:#30]` in §1, `[epic:#31]` in §1, `[story:#41]` in §4, `[story:#32]` in §4, `[story:#33]` in §4, `[story:#34]` in §4, `[story:#35]` in §4, `[story:#36]` in §4, `[story:#37]` in §4, `[story:#38]` in §4, `[story:#39]` in §4, and more. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 5: #13, #26, #61, #74, #76. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 16 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 6 of them aren't linked anywhere yet: #88, #89, #90, #91, #93, #74. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §6 Project Timeline is still template text with 12 〈〉 placeholders on develop; write the CPSC 491 plan with hours per objective (#88); §8 References is still the template example on develop; PR #97 (#90) is open against `main`, so retarget it to develop and merge; §5 still cites only PRs #44 and #45 and says no complete run; update it for the playable arena, classes, rooms and progression (#91); §4 Specifications now have a paragraph per goal and objective; add non-functional requirements, acceptance criteria and open questions per epic. Design has context and architecture; add data model, data flow, decisions; §7 is a real disclosure (three tools, per-task, about one-third AI-assisted, verification); drop the stale "outstanding estimates" line and give a fraction per artifact. §0-§4 about 5,300 words.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #97 - §8 references (#90), open against `main`; retarget to develop; PR #96 - abstract paragraph (#93), open against develop; branch feature/40-node-reward-run-progression: 2 commits not in develop; check and delete; develop to main - §3, §4, §7 text, classes, rooms, run progression and arena; main last changed 11/4 PST.

**To do in Sprint 4:**

1. Write §6 CPSC 491 Timeline with hours per objective (#88) and §8 References (#90) on develop for the Preview (Sun Nov 29); retarget PR #97 to develop.
2. Build enemies and encounters (#38) and the branching three-Act map (#39), and connect the arena to rooms and progression, so a full run plays before your presentation (Thu Dec 10).
3. Add edit-mode tests for the resolver, classes and progression, and a CI step that runs them; record manual results in `prototype/README.md`.
4. Add non-functional requirements, acceptance criteria, data model and data flow to §4; render the Mermaid diagrams as captioned images; update §5 (#91).
5. Create sub-issues for #33, #34, #36-#40, remove `sp:` from #64, milestone #74 and #58, link the unlinked issues (#88-#91, #93 and others) as typed refs in §4.
6. Move epic and story refs out of §1 and §4 into §2, and merge develop into main at the end of Sprint 4 (Wed Dec 9).

[↑ Back to all groups](#groups)

<a name="g19" id="g19"></a>

### G19 · G19: Titan Security, Radar over WiFi drone detection (RTX-2)

*Detect small drones and estimate position and movement from Wi-Fi CSI, compared against conventional radar.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/sopper75/CPSC490-G19-TitanSecurity)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 8, about 38 to go) and 5–6 pages for §5–§8 (now ≈ 1); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Merge PR #104, then write §5, §6 and §7 in `proposal/proposal.md` on develop, replacing every 〈…〉 block, for the Preview (Sun Nov 29).

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 13 of 13 stories have child issues, but 8 children (#77-#84) have no type, assignee or Sprint milestone. #77-#84 are untyped, have no assignee or Sprint milestone, and none is linked from proposal.md; #99 is labelled user-story and task, carries `sp:` under story #97, and is cited as a task; 18 issues are not linked from §4, including #101, #98, #93, #75, #71, #53 and #43; #93 has no Sprint milestone; story #73 has no `sp:`; The §4 work-item table cites stories #6, #7, #13-#17; stories belong in §2 only; Sprint 3 (due 11/18) has 8 open and 4 closed issues; PR #104 is open. |
| 2. Paper §0–§8 (`develop`, ≈ 8 of 45+ pages in §0–§4, ≈ 1 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ✅ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ⚠️ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ⚠️ §4 Design · ✅ §4 Diagrams · ❌ §4 Implementation · ✅ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ⚠️ §8 References. Template text 〈…〉 still in §4, §5, §6, §7 (20). Link tables in place of prose: §4.3 is a link table with a leftover template placeholder block and no per-epic spec summaries; §4.4 is a 15-row table, with the prose in §4.5. |
| 3. Prototype complete | ⚠️ partial | CSI capture and quality-check scripts with a sample recording, preliminary feature extraction and event analysis (`features.py`, `event_analysis.py`, PR #102); scaffold `login.py` remains. Not built or not tested yet: Labeled datasets (#14), drone classifier (#15), distance tests (#16), radar comparison (#17); no detection slice and no tests for them. CI: develop 484bafe (11/18 PST) green; Install and test (Python) ran, but the only test is the course `test_login.py`, so no team code is tested. main 7fca571 (11/5 PST) is older. Tests: Only the course `prototype/tests/test_login.py`; nothing tests capture, quality check, features or event analysis. |
| 4. Word export (`develop`) | ⚠️ partial | 46 issue citation(s) become small in-text tags; 37 issue(s) fill 4 table(s) in Appendix A; your `proposal/to-word.lua` is not the current course version (Nov 18: it fits every picture to the page): replace it; 20 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ❌ not ready | §5 to §7 are template, §4 lacks specs and implementation prose, and the prototype has capture and offline analysis but no detector and no team tests. |

**Epic and story links outside §2:** 7 on `develop`: `[story:#13]` in §4, `[story:#14]` in §4, `[story:#15]` in §4, `[story:#7]` in §4, `[story:#6]` in §4, `[story:#16]` in §4, `[story:#17]` in §4. Your goals (epics) and objectives (stories) are cited in §2 only. Take these links out of the other sections.

**Issues under no story, without points:** 6: #91, #37, #38, #51, #73, #93. An issue can exist without a story, but then it carries its own `sp:`. Give each of these its points.

**Issues outside your epics, not linked yet:** 5 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 3 of them aren't linked anywhere yet: #37, #38, #43. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Project Outcomes, §6 Project Timeline and §7 AI Usage are template text; write all three, with CPSC 491 hours per objective in §6; §8 carries a "retained from the draft, requires verification" banner and a TO CONFIRM line; verify each source and remove both; §4.3: delete the two placeholder rows, summarize `wifi-csi-sensing.md`, `drone-detection.md`, `evaluation.md` per epic (PR #104 open); §4: add the data model, key decisions with rejected alternatives, and what is not designed; add an Implementation section for `capture.py`, `features.py`, `event_analysis.py`; Resolve the draft-status banner and the TO CONFIRM in §1.1 (name the conventional radar systems); paper is about 3,700 words, far short of 50 pages.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #104 - epic spec summaries and design narrative for #97, open against develop; develop to main - main last changed 11/5 PST and lacks all Sprint 3 work; branch feature/97-Documentation_for_project_proposal_enviornment: 1 commit not in develop.

**To do in Sprint 4:**

1. Merge PR #104 and write §5 Outcomes, §6 CPSC 491 Timeline with hours, and §7 AI Usage with fractions for the Preview (Sun Nov 29).
2. Collect labeled datasets (#14) and train the drone classifier (#15), then add pytest tests for capture, quality check, features and detection.
3. Replace `login.py` and `test_login.py`, and rewrite `prototype/README.md` run steps and the Sprint 3 row.
4. Type, assign and milestone #77-#84, link every child in §4 as a typed ref, fix #99.
5. Delete §4.3 placeholders and the draft banner, add data model, decisions and Implementation to §4, and verify §8 sources.
6. Release develop to main by one PR at the end of Sprint 4 (Wed Dec 9) and stop merging features into main.

[↑ Back to all groups](#groups)

<a name="g20" id="g20"></a>

### G20 · G20: Solos, Insomnia, first-person horror maze game in Unreal Engine

*Unreal Engine 5 first-person horror maze game with adaptive monsters, encounter director and responsive atmosphere.* · **Sprint 4: Nov 19 – Dec 9** · presentation Thu Dec 10 · [repository](https://github.com/muntay89/CPSC490-G20-Solos)

**Sprint 4 bar:** the whole paper, §0–§8, more than 50 pages without the Appendix at the Final (Dec 20): more than 45 pages in §0–§4 (now ≈ 12, about 34 to go) and 5–6 pages for §5–§8 (now ≈ 0); and a fully functional prototype with a test per acceptance criterion.

**Start here:** Write §6 of `proposal/proposal.md` (hours per objective for CPSC 491), then §5, §7 and §8, replacing the template text, for the Preview (Sun Nov 29).

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ proposal | ⚠️ gaps | 8 of 8 stories have child issues (#13, #14, #15, #18, #19, #20, #22, #23). Only 11 refs are typed; 39 of 51 issue refs are bare `#N` or `Task `[#N]` links, mostly in §4; Sprint 3 (due 11/18) has 19 open and 17 closed issues; stories #14, #15, #18-#20, #22, #23 are open; Epics #12, #17, #21 sit in Sprint 4 while their stories sit in Sprint 3; The §4 table lists #41 under Type 'Task' but cites it as 'Feature'; fix the Type column; New #95-#97 (§1-§8 expansion, `sp: 5` each) are untyped and not linked from proposal.md; PRs #98 and #99 closed unmerged, #100 open. |
| 2. Paper §0–§8 (`develop`, ≈ 12 of 45+ pages in §0–§4, ≈ 0 in §5–§8) | ⚠️ partial | ✅ §0 Abstract · ⚠️ §1 Intro · ⚠️ §1.1 Related work · ✅ §1.2 Problem · ✅ §2 Goals · ✅ §3 Approaches · ✅ §4 Environment · ⚠️ §4 Specs · ✅ §4 Design · ✅ §4 Diagrams · ✅ §4 Implementation · ✅ §4 Planned activities · ❌ §5 Outcomes · ❌ §6 Timeline (CPSC 491) · ❌ §7 AI usage · ❌ §8 References. Template text 〈…〉 still in §1, §3, §5, §6, §7, §8 (18). Link tables in place of prose: The spec and design index and the 41-row work-item table are tables, but each follows real prose; no section relies on a link table alone. |
| 3. Prototype complete | ⚠️ partial | Unreal Engine 5 project with sprint and crouch movement (#40), prototype maze (#71), objective tracker (#42), a chasing enemy (#48) and hide evasion (#73). Not built or not tested yet: Maze variation (#72), director and monster perception (#44, #45, #50-#52), game over (#49), flashlight (#39), reactive events (#74), audio (#75); nothing tested. CI: develop c686eb8 and main 8f44220 (11/18 PST) green, but the Prototype job ran only "Nothing to build", so CI did not exercise the Unreal project. Tests: None automated; manual tests are recorded in PR descriptions, and the README smoke test covers only the starter level. |
| 4. Word export (`develop`) | ⚠️ partial | 61 issue citation(s) become small in-text tags; 51 issue(s) fill 3 table(s) in Appendix A; `proposal/to-word.lua` or `proposal/reference.docx` is missing from your repository: copy both from the course repo; 18 〈placeholder〉(s) are still in the text and would print in Word. |
| Ready to present | ⚠️ partial | A maze with movement, objective and chasing enemy can be shown, but most stories are unbuilt, no tests exist, and §5 to §8 are template. |

**Issues outside your epics, not linked yet:** 16 issue(s) sit under no epic. That's fine as long as each carries its own `sp:`: your goals and objectives were set earlier, and such an issue can be linked from any place in `proposal.md`, the Appendix included. 3 of them aren't linked anywhere yet: #95, #96, #97. Link each one where the paper talks about that work, or list it in the Appendix. Issues created before Sprint 2, before your goals and objectives were final, don't need to be in the proposal and are not counted.

**Paper, what to write:** §5 Project Outcomes, §6 Project Timeline, §7 AI Usage and §8 References are template or empty on both branches; write all four, with hours in §6; §1.1 compares three games in short pros and cons and calls Insomnia a haunted-house game while §0 and §2 describe a maze; align it, cite [1]-[3] in text, move them to §8; Template text remains: quote blocks and the "Keep the details out" note in §3, an empty table header in §4, and 〈〉 cells in the §1.2 table; §4 Specifications: each summary is one paragraph; add numbered functional and non-functional requirements and acceptance criteria per epic; Paper is about 6,800 words; far short of 50 pages. Expand §1, §1.1, §3 and the implementation and verification prose as features land.

**Merge first** (it doesn't count until it's in `develop` or `main`): PR #100 - §4-§6 proposal update (#96), open against develop; merge it; branches issue-96-proposal-update (4 commits) and issue-96-Update-4-6-in-proposal (3): not in develop; merge by PR or delete.

**To do in Sprint 4:**

1. Merge PR #100 and the expansion for #95-#97, then write §5 Outcomes, §6 CPSC 491 Timeline with hours, §7 AI Usage with fractions and §8 References for the Preview (Sun Nov 29).
2. Build the open Sprint 3 features first: perception (#44, #45), director (#50, #51), game over (#49), maze variation (#72), then audio and events (#74, #75).
3. Update `prototype/README.md` for the maze level and controls, with a written manual test and result per acceptance criterion.
4. Rewrite the §4 work-item table and every `#N` in §4 prose as typed refs such as `feature:#40` and `task:#41`.
5. Move unfinished Sprint 3 issues to Sprint 4.
6. Delete the §3, §4 and §1.2 template text, align §1.1 with the maze concept, and add requirements per epic to the specs.

[↑ Back to all groups](#groups)

## About this page

This page checked Sprint 3 readiness (proposal §0–§4 and one working slice) from Nov 8 to Nov 19; those editions, and the Sprint 2 cards before them, are in this file's git history. The harness in your Actions tab still checks the repository rules on every pull request.
