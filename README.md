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
- **Local by default.** The app repository ignores [your practice files](data/README.md). [Private sync](#private-sync) is optional.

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
python test_sync.py   # two disposable devices and a local Git remote
python test_neetcode.py  # test all new reference submissions in the isolated judge
python audit_curriculum.py --check  # validate IDs, prerequisites and generated docs
```

## Private sync

**Before switching devices**, return to the roadmap and click **Sync**. Wait for **Practice synced**. On the other device click **Sync** before editing. Use one device and one tab at a time. Opening the app alone does no network sync.

Sync uses Git and GitHub CLI to exchange saved practice files, coaching notes and browser drafts with your existing private GitHub repository named `ascend-data` on `main`. The first click includes existing Ascend drafts from that browser profile. Keep using the same browser profile and URL. Theme, placement and review interval preferences stay local. Keep credentials out of notes and code. Git retains earlier versions.

### Laptop setup for an agent

1. On the original computer, sync once in the browser used for practice. On the laptop check for Git, GitHub CLI (`gh`) and Python 3.13. Use `python3` in place of `py -3.13` on macOS or Linux. Have the owner sign in with `gh auth login --hostname github.com` if needed. Never put tokens in files or URLs.
2. Run the following from a workspace with room for a fresh clone. Confirm the printed login is the owner of the existing private data repo. Stop if the name or visibility is wrong. If the app already exists, use a clean checkout updated with `git pull --ff-only`. Preserve any existing practice data. Never clone over it.

   ```powershell
   gh auth status --hostname github.com
   gh api --hostname github.com user --jq .login
   gh auth setup-git --hostname github.com
   git clone https://github.com/YunzheOVE/ascend.git
   cd ascend
   ```

3. Replace `OWNER` below with the verified GitHub login. Setup checks privacy, initializes Git inside the existing `data/` directory, pins the repository ID and downloads the private main branch. It preserves the app's `data/README.md`. Stop on errors. If already configured, skip setup and verify the nested repo root and remote.

   ```powershell
   gh repo view OWNER/ascend-data --json nameWithOwner,visibility
   py -3.13 practice_sync.py setup OWNER
   git -C data rev-parse --show-toplevel
   git -C data remote -v
   git -C data status --short
   git -C data var GIT_AUTHOR_IDENT
   git ls-files -- data
   ```

4. Verify the nested root ends in `data`, both URLs point to the private repo, its status is clean and the outer command lists only `data/README.md`. If Git lacks an author, configure the owner's chosen name and email locally in the verified nested repo. Run `py -3.13 server.py` from the app root and open [Ascend](http://localhost:8000). Click **Sync** to load browser drafts. Verify progress without submitting a test answer.

**If sync stops**, keep both copies. Check `gh auth status` and the nested root before inspecting `git -C data status`. After a network failure click Sync again. To retry only the download after an interrupted setup, use `py -3.13 practice_sync.py pull`. If both devices changed, preserve each data folder and browser draft, compare the private histories and reconcile with the owner before continuing. Never force-push, reset, clean, or stage private files in the app repository.

**Adding a problem:** copy any class in `problems.py`, give it a `ref`, a `brute`, a `gen(rng, big)`, and `examples`, then run `python problems.py`.
