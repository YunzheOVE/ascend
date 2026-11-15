<p align="center">
  <img src=".github/readme/ascend-icon.svg" alt="Ascend logo" width="96" />
</p>

<h1 align="center">Ascend</h1>

<p align="center">
  <strong>A local, LeetCode-style judge for the problems behind usaco.guide.</strong><br />
  199 interview-relevant problems, each with hidden tests that catch slow solutions.
</p>

<p align="center">
  <a href="https://usaco.guide">usaco.guide</a> ·
  <a href="plan.md">Problem list</a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/judge-Python%20stdlib-3776ab?style=flat-square" />
  <img alt="CodeMirror" src="https://img.shields.io/badge/editor-CodeMirror-d30707?style=flat-square" />
  <img alt="Problems" src="https://img.shields.io/badge/problems-199-3fb08c?style=flat-square" />
  <img alt="Dependencies" src="https://img.shields.io/badge/dependencies-none-6b74e0?style=flat-square" />
</p>

<p align="center"><em>Personal project for SWE interview practice. Not affiliated with usaco.guide.</em></p>

<p align="center">
  <img src=".github/readme/problems.png" alt="The problem list: a sidebar with progress by difficulty, and every problem tagged by topic, level and difficulty" width="900" />
</p>

<p align="center">
  <img src=".github/readme/roadmap.png" alt="The roadmap: usaco.guide topics as a tree of arrows, with a switch between all 199 problems and the 4-week plan" width="900" />
</p>

## Overview

- **Run** your `class Solution` on the examples, or **Submit** it against ~30 hidden tests, including large inputs (n ≈ 10⁵) where an O(n²) solution won't finish in the 2 s limit.
- **Roadmap:** a NeetCode-style tree of usaco.guide topics, with DP split by type (knapsack, grid, LIS, range, bitmask, digit, tree), plus a 4-week plan of the core interview patterns. Switch the tree to **4-week plan** to see only the plan's 58 problems.
- Search, difficulty filters, and a random unsolved pick.
- **Hints and references:** each problem has a hidden pattern hint, a link to its usaco.guide module, and a spoiler solution.
- **Test** runs your code on your own input (one JSON value per line) and compares it with the reference answer.
- **Mock interview:** a random unsolved Medium from the 4-week plan with a 45-minute countdown. The topic and hints stay hidden until you're Accepted, so you practice spotting the pattern yourself.
- **Review queue:** a first solve schedules a re-solve in 3 days, then 7, 21 and 60; a miss brings it back tomorrow. So does a solve where you opened a hint or took over 30 minutes, without moving it up a step.
- **Notes** under each problem save automatically; **My notes** in the sidebar shows them all.
- **Your data stays local:** code in `data/solutions/<id>.py`, solved status in `data/progress.json`, the review schedule in `data/reviews.json`, solve times in `data/solves.json`, and notes in `data/notes.json`. The `data/` folder is git-ignored.

## How it works

1. Each problem in `problems.py` defines a reference solution, a slow brute force, a test generator, and examples.
2. `python problems.py` checks every reference solution against its brute force on random inputs.
3. `server.py` runs your code in a separate process with the usual LeetCode imports in scope and a time limit per test.

## Run it

Requires Python 3. No packages to install. Clone the repo, then start it below. Your solutions, progress and notes save into [`data/`](data/README.md), which git ignores, so they stay yours and `git pull` won't conflict with them.

**Double-click `launch.pyw`** (or a desktop shortcut to it). It starts the judge in the background if it isn't already running and opens http://localhost:8000. The judge keeps running until you sign out; after a `git pull` that changes `server.py` or `problems.py`, end `pythonw.exe` in Task Manager and launch again.

Or from a terminal:

```bash
python server.py     # then open http://localhost:8000
python problems.py   # self-check every problem
```

**Adding a problem:** copy any class in `problems.py`, give it a `ref`, a `brute`, a `gen(rng, big)`, and `examples`, then run `python problems.py`.
