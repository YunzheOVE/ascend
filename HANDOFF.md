# Ascend · Interview roadmap

Start with [AGENTS.md](AGENTS.md), [the curriculum](ROADMAP.md), [problem coverage](docs/problem-audit.md) and the local data/LEARNER.md when present. All implementation is local. The 199 baseline IDs and original order are intact. The full bank has 344 exercises, including 145 new ones in nc/ and five reused IDs for the NeetCode collection. The curriculum has 82 Core, 143 Reinforcement and 119 Extra. Mixed interviews reuse IDs.

## Private sync

See [laptop setup](README.md#private-sync). The manual roadmap button flushes notes and syncs browser drafts through the localhost judge. Only the nested data repository exchanges practice files. Keep the outer repository limited to data/README.md under that path. Run test_sync.py and test_study.py with disposable fixtures. Two-device transfer and conflict refusal were tested locally. The next check is restoring on the actual laptop before practice.

## Topic map

Map is the default. The topicView browser preference remembers List or Map. Both views share one set of task panels, including quick checks and the original mixed interview action. Study progress drives the active marker. Browsing another topic changes only the open panel. The narrow layout places that panel directly below the selected stop.

Update the topic names together in study.js and audit_curriculum.py and regenerate ROADMAP.md. Keep the stage IDs stable.

## Implementation

- curriculum/local.tsv drives stage, priority, pattern, prerequisites and rank. server.py serves that metadata. study.js chooses one task using the browser's unfinished draft, due dates, recent misses, selected stage and prerequisites. It alternates due reviews with new work. Skipping is reversible. The original tree and four-week plan are at #/original.
- index.html and study.css share the existing editor, theme and navigation. #/roadmap, #/review, #/problems and #/p/<id> are stable routes. Hidden details contain hints, study links and spoiler code. Five exercises include interactive prediction traces.
- data/practice.json stores flags, deferrals, misses and later-day unassisted retry dates. Recall is an app signal, not proof of independent work. New schedules store their interval sequence, unversioned records keep 3, 7, 21 and 60 days. No migration required.
- Browser storage holds drafts, repeat attempts, selected starting stage and new interval settings. Save attempt writes data/solutions/<id>.py or data/retries/<id>.py. Only the latest file for each mode is retained. Never overwrite either in testing. See [data storage](data/README.md).
- Linked List Cycle takes two JSON inputs and passes one head to Python. The runner adapts tree, linked list and graph nodes. Several design questions use operation traces. See [README.md](README.md) for the commands.

## Verification

- All 344 exercises passed the full small-oracle and large-input self-check. All 344 starter templates compiled and all 344 reference submissions passed their example cases in the isolated runner. All 145 new exercises passed test_neetcode.py including hidden cases. Original IDs and order matched HEAD.
- test_server.py, test_study.py and audit_curriculum.py --check passed. The disposable HTTP test checked old notes, solutions and reviews, retry isolation, flags, skip clearing, recall and interval retention.
- Headless desktop and 375px browser checks covered navigation, skip and reload, source and Core filters, saved drafts, fresh retry and return, trace steps, a 30-case submission and the old plan. A synthetic planner check covered due alternation and Core completion. The offline pass used the fallback editor. A second pass with CodeMirror loaded verified keyboard navigation, dark theme switching, editing House Robber, resuming from Roadmap and restoring the draft. No exhaustive accessibility audit or physical device test.
- The map review covered all nine stops, keyboard use, light and dark themes, phone and desktop layouts, switching views without resetting answers, a returning learner, completed Core and all-skipped states.

## Next session

Keep the judge on localhost and test with disposable practice data. Restart the background server for Python changes. Refresh the browser for CSS and JS changes. A future cross-device sync feature would need to reconcile saved code and browser drafts as well as per-problem progress.
