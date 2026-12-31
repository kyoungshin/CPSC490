#!/usr/bin/env python3
"""CPSC 490 - the pull request check (CI job "PR links an issue and
discloses AI use").

Reads the pull request body from the environment variable BODY and fails
when one of the things a reviewer cannot reconstruct later is missing:

  1. a closing link to the story (Closes #12), written as plain text;
  2. what was verified, and how;
  3. the "AI use" section, with every line of it answered;
  4. no template comment or placeholder left behind;
  5. when the pull request changes the gate itself (a workflow, a harness
     script, an agent instructions file) or removes a test: a "Gate change"
     section that says what changed and why. CI passes the changed files in
     the environment variable CHANGED_FILES ("<status><TAB><path>" lines).

Text that is only quoted does not count: a closing keyword inside a code
block, an inline code span, a blockquote or an HTML comment is not a link,
and a section that holds only its heading and its empty labels is not an
answer.

Run it yourself before you open the pull request:

    BODY="$(cat my-pr-body.md)" python .github/scripts/check_pr_body.py
    python .github/scripts/check_pr_body.py --self-test
"""
from __future__ import annotations

import os
import re
import sys

CLOSES = re.compile(
    r"\b(clos(?:e|es|ed)|fix(?:es|ed)?|resolv(?:e|es|ed))[ \t]*:?[ \t]+#(\d+)\b", re.I)
# Accept the section however it is written: "## AI use", "**AI use**",
# "- AI use:", "AI usage".
AI_HEAD = re.compile(r"^\s*[#>*\-]{0,6}\s*\**\s*AI\s+(?:use|usage)\b[\s*:]*(.*)$", re.I)
VERIFIED_HEAD = re.compile(r"^\s*#{1,6}\s.*\bverif", re.I)
HEADING = re.compile(r"^\s*#{1,6}\s")
CHECKBOX = re.compile(r"^\s*[-*]\s*\[[ xX]\]")
EVIDENCE_WORD = re.compile(r"verif|tested|\bran\b|checked", re.I)
PLACEHOLDER = re.compile(r"<!--|〈|your answer here|#<story>", re.I)
# The labels of the "AI use" section in .github/PULL_REQUEST_TEMPLATE.md.
GATE_HEAD = re.compile(r"^\s*#{1,6}\s+Gate\s+change", re.I)
# The gate itself: the workflows, the harness scripts and the instructions
# every agent reads. Whoever writes the code (a person or an agent) must not
# be able to change what checks it without saying so.
GATE_FILE = re.compile(
    r"^(\.github/(workflows|scripts|instructions)/|\.github/copilot-instructions\.md$"
    r"|AGENTS\.md$|CLAUDE\.md$)")
TEST_FILE = re.compile(r"(^|/)(tests?|__tests__|spec)/|(^|/)test_[^/]+$|[._-](test|spec)\.[^/]+$", re.I)
AI_LABELS = ("Tool(s) used", "What it produced", "What I checked myself",
             "Still unverified", "Copilot code review")


def visible(body: str) -> list[str]:
    """The lines a reader sees as the author's own statements: no HTML
    comments, fenced code blocks, blockquotes or inline code spans."""
    text = re.sub(r"<!--.*?(-->|\Z)", "", body.replace("\r\n", "\n"), flags=re.S)
    out, fence = [], None
    for line in text.split("\n"):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            mark = m.group(1)[0]
            if fence is None:
                fence = mark
            elif fence == mark:
                fence = None
            continue
        if fence is not None or re.match(r"^\s*>", line):
            continue
        out.append(re.sub(r"`[^`\n]*`", "", line))
    return out


def has_text(s: str) -> bool:
    """True when something is left after the list marker and punctuation."""
    return len(re.findall(r"[^\W_]", s)) >= 2


def section(lines: list[str], start: int) -> list[str]:
    """The lines under the heading at `start`, up to the next heading."""
    out = []
    for line in lines[start + 1:]:
        if HEADING.match(line):
            break
        out.append(line)
    return out


def gate_changes(changed: str) -> list[str]:
    """The changed files that are part of the gate itself. `changed` holds
    one "<status>\\t<path>" line per file, as ci.yml passes it."""
    hits = []
    for line in (changed or "").splitlines():
        status, _, path = line.strip().partition("\t")
        if not path:
            continue
        if GATE_FILE.search(path):
            hits.append(path)
        elif status == "removed" and TEST_FILE.search(path):
            hits.append(path + " (test removed)")
    return hits


def check(body: str, changed: str = "") -> list[str]:
    errors: list[str] = []
    lines = visible(body or "")

    # 1. the closing link
    if not any(CLOSES.search(line) for line in lines):
        errors.append(
            "PR body must link its story as plain text, e.g. 'Closes #12' "
            "(a link inside a code block, a quote or a comment does not count).")

    # 2. the evidence
    v = next((i for i, line in enumerate(lines) if VERIFIED_HEAD.match(line)), None)
    if v is not None:
        if not any(has_text(line) for line in section(lines, v)):
            errors.append(
                "'What I verified' is empty: say what you ran or checked and "
                "what it showed (the evidence line).")
    else:
        own = [line for line in lines
               if not HEADING.match(line) and not CHECKBOX.match(line)
               and not any(label.lower() in line.lower() for label in AI_LABELS)]
        if not any(EVIDENCE_WORD.search(line) for line in own):
            errors.append(
                "PR body must say what you verified and how (the evidence line).")

    # 3. the AI use section
    a = next((i for i, line in enumerate(lines) if AI_HEAD.match(line)), None)
    if a is None:
        errors.append(
            "PR body must keep the 'AI use' section from the PR template and fill it in.")
    else:
        rest = AI_HEAD.match(lines[a]).group(1)
        body_lines = ([rest] if rest.strip() else []) + section(lines, a)
        answered, empty = False, []
        for line in body_lines:
            stripped = re.sub(r"^\s*[-*+]\s*", "", line).strip()
            label = next((name for name in AI_LABELS
                          if stripped.lower().startswith(name.lower())), None)
            if label is not None:
                answer = stripped[len(label):].lstrip(" :*")
                if has_text(answer):
                    answered = True
                else:
                    empty.append(label)
            elif has_text(stripped):
                answered = True
        if empty:
            errors.append(
                "'AI use' has no answer for: " + "; ".join(empty) +
                ". Answer each line ('none' and 'nothing' are answers).")
        elif not answered:
            errors.append(
                "'AI use' is empty: name the tool(s) you used, or write 'none'.")

    # 5. a change to the gate itself is declared
    hits = gate_changes(changed)
    if hits:
        g = next((i for i, line in enumerate(lines) if GATE_HEAD.match(line)), None)
        if g is None or not any(has_text(line) for line in section(lines, g)):
            shown = ", ".join(hits[:5]) + (" ..." if len(hits) > 5 else "")
            errors.append(
                "This pull request changes the gate itself (" + shown + "). Add a "
                "'## Gate change' section that says what changed in the checks, "
                "the instructions or the tests, and why. The reviewer reads "
                "those files first.")

    # 4. template leftovers (read from the raw body: comments count here)
    if PLACEHOLDER.search(body or ""):
        errors.append(
            "PR body still contains template comments/placeholders: fill them in.")
    return errors


GOOD = """Closes #12

## What changed
- login rejects an empty password

## What I verified (evidence — be specific)
- ran `pytest -q` in app/ → 4 passed

## AI use
- Tool(s) used: Copilot
- What it produced: the test file
- What I checked myself: read every line, ran the tests
- Still unverified: nothing
- Copilot code review: requested, 2 comments, all answered
"""

SELF_TESTS = [
    ("a filled-in template passes", GOOD, 0),
    ("a short free-form body passes",
     "Fixes #3\n\nTested by hand in the browser.\n\n**AI use:** none\n", 0),
    ("a closing link only inside a code block fails",
     GOOD.replace("Closes #12", "```\nCloses #12\n```"), 1),
    ("a closing link only inside inline code fails",
     GOOD.replace("Closes #12", "See `Closes #12` in the guide"), 1),
    ("a closing link only inside a quote fails",
     GOOD.replace("Closes #12", "> Closes #12"), 1),
    ("an AI use heading with nothing under it fails",
     GOOD.split("## AI use")[0] + "## AI use\n", 1),
    ("AI use labels left unanswered fail",
     GOOD.replace("Still unverified: nothing", "Still unverified:"), 1),
    ("an empty evidence section fails",
     GOOD.replace("- ran `pytest -q` in app/ → 4 passed", "-"), 1),
    ("a leftover template comment fails",
     GOOD.replace("Copilot\n", "Copilot <!-- e.g. Copilot, none -->\n"), 1),
    ("an empty body fails on link, evidence and AI use", "", 3),
]

# (name, body, changed files, expected number of errors)
GATE_TESTS = [
    ("a gate change with no 'Gate change' section fails",
     GOOD, "modified\t.github/workflows/ci.yml", 1),
    ("a removed test with no 'Gate change' section fails",
     GOOD, "removed\tapp/tests/test_login.py", 1),
    ("a gate change that is declared passes",
     GOOD + "\n## Gate change\n- ci.yml now runs our Gradle build and tests\n",
     "modified\t.github/workflows/ci.yml\nmodified\tAGENTS.md", 0),
    ("an empty 'Gate change' section fails",
     GOOD + "\n## Gate change\n-\n", "modified\tAGENTS.md", 1),
    ("an ordinary change needs no 'Gate change' section",
     GOOD, "modified\tapp/login.py\nmodified\tapp/tests/test_login.py\nadded\tdocs/specs/login.md", 0),
]


def self_test() -> int:
    bad = 0
    for name, body, want in SELF_TESTS:
        got = len(check(body))
        mark = "ok  " if got == want else "FAIL"
        if got != want:
            bad += 1
        print(mark, name, "(" + str(got) + " error(s), expected " + str(want) + ")")
    for name, body, changed, want in GATE_TESTS:
        got = len(check(body, changed))
        mark = "ok  " if got == want else "FAIL"
        if got != want:
            bad += 1
        print(mark, name, "(" + str(got) + " error(s), expected " + str(want) + ")")
    return 1 if bad else 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()
    errors = check(os.environ.get("BODY", ""), os.environ.get("CHANGED_FILES", ""))
    for e in errors:
        print("::error::" + e)
    if not errors:
        print("PR body: closing link, evidence and AI use are all there.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
