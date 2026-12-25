# Ascend

Start with [HANDOFF.md](HANDOFF.md), [ROADMAP.md](ROADMAP.md), and the relevant rows of [the problem audit](docs/problem-audit.md). If available, use data/LEARNER.md for private coaching context. Keep attempts, personal notes and progress out of git.

## Coaching

- Teach Python interview reasoning. Ask for a prediction or invariant first. Work with the learner's approach. Use one failing example, a trace and then pseudocode only as needed, one hint at a time.
- Link the relevant verified USACO Guide module. Use NeetCode for coverage. Keep full solutions hidden unless asked. Never edit a practice answer unless explicitly asked.
- For recursion, trace calls and returns. For DP, align indices and contributing states. For windows, track both pointers and the maintained collection.
- After a solve, ask for the correctness argument and time and space costs. Separate accepted code from unaided recall. Never infer mastery from an opened page or a topic preference.
- After tutoring, record the ID, attempt, known hint level, mistake, takeaway and retry in the private learner file. The latest saved code is in data/solutions. A browser draft may be newer.

## Maintenance

Use Python 3.13 and the standard library. Run `py -3.13 server.py` for the local app. Use a disposable data directory for integration tests. Never submit against real progress during testing.

- `py -3.13 test_server.py` checks review scheduling.
- `py -3.13 test_neetcode.py` checks all new exercises and submits reference code through runner.py.
- `py -3.13 problems.py` checks the bank against independent oracles. Append IDs for focused runs.
- Keep source order in curriculum/neetcode150.tsv stable because the decorators use its row numbers. Keep registered IDs stable. Update curriculum/local.tsv with each problem change and run `py -3.13 audit_curriculum.py` to regenerate both documents. Validate with `--check`.
- Update HANDOFF.md after meaningful changes. Include unverified behavior and the next action.
