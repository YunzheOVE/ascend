<p align="center">
  <img src=".github/readme/ascend-icon.svg" alt="Ascend logo" width="96" />
</p>

<h1 align="center">Ascend</h1>

<p align="center">
  <strong>A local, LeetCode-style judge for the problems behind usaco.guide.</strong><br />
  344 problems with hidden tests, including the complete NeetCode 150 collection.
</p>

<p align="center">
  <a href="https://usaco.guide">usaco.guide</a> ·
  <a href="ROADMAP.md">Curriculum</a> · <a href="docs/problem-audit.md">NeetCode 150</a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/judge-Python%20stdlib-3776ab?style=flat-square" />
  <img alt="CodeMirror" src="https://img.shields.io/badge/editor-CodeMirror-d30707?style=flat-square" />
  <img alt="Problems" src="https://img.shields.io/badge/problems-344-3fb08c?style=flat-square" />
  <img alt="Dependencies" src="https://img.shields.io/badge/dependencies-none-6b74e0?style=flat-square" />
</p>

<p align="center"><em>Personal project for SWE interview practice. Not affiliated with usaco.guide.</em></p>

<p align="center">
  <img src=".github/readme/interview-roadmap.png" alt="Connected DSA topics and the next recommended exercise" width="900" />
</p>

## Interview collection

[Browse the 150 exercises](docs/problem-audit.md) or [review the curriculum](ROADMAP.md). The collection follows the [NeetCode 150](https://neetcode.io/practice/practice/neetcode150) ordering. Five original IDs cover equivalent tasks. The other 145 exercises use original Ascend prompts, examples, reference implementations and tests. Input formats and bounds can differ from the source. The local statement is the judging contract.

Pointer problems use ListNode, TreeNode and Node objects. Enter lists, level-order trees with null gaps, or adjacency lists as JSON. Design exercises generally use a sequence of operations so each test can start fresh.

## Overview

- **Run** your `class Solution` on the examples, or **Submit** it against ~30 hidden tests, including large inputs (n ≈ 10⁵) where an O(n²) solution won't finish in the 2 s limit.
- **Roadmap** opens in Map view. Follow the nine connected stops, or choose List for expandable topics. Your browser remembers the last view. Select any stop to practice without changing the recommendation. Press Escape to return to its marker.
- **Core progress** counts 82 problems. Resume a draft, retry one due item, then keep learning. Open any stage, skip and restore tasks, or try optional exercises without changing the Core denominator. The original tree and 58-problem plan remain under **View original plan**.
- **DSA topics** include visual quick checks. Pick an answer to see a clue or an updated diagram, then use **Try again** to replay it. The small progress marks track Core solves only.
- **All Problems** filters by priority, pattern, difficulty, status and source. Pick NeetCode 150 for the curated order or USACO for the 199 original problems in their original order.
- **Hints and references:** each problem has a hidden pattern hint, a link to its usaco.guide module, and a spoiler solution.
- **Test** runs your code on your own input (one JSON value per line) and compares it with the reference answer.
- **Mock interview:** a random unsolved Medium from the 4-week plan with a 45-minute countdown. The topic and hints stay hidden until you're Accepted, so you practice spotting the pattern yourself.
- **Review** collects due retries, flagged exercises and unsuccessful submissions. New review schedules default to 1, 3 and 7 days. Adjust these intervals for new schedules on the Review page. Existing schedules retain their previous timing. Hints and attempts over 30 minutes bring the problem back tomorrow.
- **Recall** is recorded for a fresh retry accepted on a later day without opening a hint or reference in Ascend. This indicator cannot detect help outside the app. **Save attempt** writes code locally without running it.
- **Predict the next step** offers interactive traces for Climbing Stairs, House Robber, Maximum Depth of Binary Tree, Subsets and Longest Substring Without Repeating Characters.
- **Notes** under each problem save automatically; **My notes** in the sidebar shows them all.
- **Your data stays local:** code in `data/solutions/<id>.py`, solved status in `data/progress.json`, the review schedule in `data/reviews.json`, solve times in `data/solves.json`, and notes in `data/notes.json`. The `data/` folder is git-ignored.

## How it works

1. Each problem in `problems.py` or `nc/` defines a reference solution, a slow brute force, a test generator, and examples.
2. `python problems.py` checks every reference solution against its brute force on random inputs.
3. `server.py` runs your code in a separate process with the usual LeetCode imports in scope and a time limit per test.

## Run it

Ascend is for trusted local practice. Submitted Python runs with the permissions of the user running Ascend. The time limit and separate process do not sandbox untrusted code. Keep this judge bound to localhost.

Requires Python 3. No packages to install. Clone the repo, then start it below. Your solutions, progress and notes save into [`data/`](data/README.md), which git ignores, so they stay yours and `git pull` won't conflict with them.

**Double-click `launch.pyw`** (or a desktop shortcut to it). It starts the judge in the background if it isn't already running and opens http://localhost:8000. The judge keeps running until you sign out; after a `git pull` that changes `server.py` or `problems.py`, end `pythonw.exe` in Task Manager and launch again.

Or from a terminal:

```bash
python server.py     # then open http://localhost:8000
python problems.py   # self-check every problem
python test_server.py  # review timing
python test_study.py  # temporary local HTTP fixture
python test_neetcode.py  # test all new reference submissions in the isolated judge
python audit_curriculum.py --check  # validate IDs, prerequisites and generated docs
```

**Adding a problem:** copy any class in `problems.py`, give it a `ref`, a `brute`, a `gen(rng, big)`, and `examples`, then run `python problems.py`.
