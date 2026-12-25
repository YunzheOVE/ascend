# Your data

The app repository ignores everything here except this file. Optional [private sync](../README.md#private-sync) uses a separate Git repository in this directory.

| Path | What it holds |
|------|---------------|
| `solutions/<id>.py` | Your latest code for each problem (saved on Run, Test or Submit) |
| `retries/<id>.py` | Latest saved retry, separate from the original solution |
| `practice.json` | Flags, skipped tasks, recent misses and recall dates |
| `LEARNER.md` | Optional personal coaching notes, starting from [the template](../docs/LEARNER.template.md) |
| `progress.json` | Solved / attempted status per problem |
| `reviews.json` | Your spaced-repetition review schedule |
| `solves.json` | Each accepted solve: date, minutes taken, and whether you opened a hint |
| `notes.json` | Your notes on each problem |
| `drafts.json` | Browser drafts, retry state and active draft saved by Sync |

Files appear as you practice. **Save attempt** writes code to disk. **Sync** exchanges practice files and drafts between configured devices. Placement and review interval preferences stay in browser storage.
