"""Generate catalogs without reading learner data or changing the judge."""
import csv
from collections import Counter
from pathlib import Path
import sys

import problems

ROOT = Path(__file__).resolve().parent
STAGES = ["Arrays & Hashing", "Two Pointers, Sliding Window & Binary Search", "Linked Lists, Stacks & Queues",
  "Trees, BSTs & Tries", "Backtracking", "Graphs & Graph Traversal",
  "Heaps, Intervals & Greedy Algorithms", "Dynamic Programming"]
SOURCE = "https://neetcode.io/practice/practice/neetcode150"


def read(name):
    with (ROOT / "curriculum" / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check(local, refs):
    ids = [p.id for p in problems.PROBLEMS]
    assert len(ids) == len(set(ids))
    assert Counter(ids) == Counter(row["id"] for row in local)
    assert len(refs) == len(set(r["slug"] for r in refs)) == 150
    assert Counter(r["difficulty"] for r in refs) == {"Easy": 28, "Medium": 101, "Hard": 21}
    assert list(Counter(r["section"] for r in refs).values()) == [
        9, 5, 6, 7, 11, 6, 15, 3, 10, 7, 13, 6, 12, 11, 8, 6, 7, 8]
    credited = set()
    for r in refs:
        assert r["status"] in {"equivalent", "related variant", "missing", "unverified"}
        if r["status"] in {"equivalent", "related variant"}:
            assert r["local_id"] in ids and r["comparison"] != "-", r
        else:
            assert r["local_id"] == "-", r
        if r["status"] == "equivalent":
            assert r["local_id"] not in credited
            credited.add(r["local_id"])
    # Require a topological ordering within the file, including optional work.
    seen = {}
    for row in local:
        assert row["priority"] in {"Core", "Reinforcement", "Extra"}
        assert row["pattern"] and row["reason"] and 1 <= int(row["stage"]) <= len(STAGES)
        if row["prerequisites"] != "-":
            for key in row["prerequisites"].split(","):
                assert key in seen and seen[key]["stage"] <= row["stage"], row
                assert row["priority"] != "Core" or seen[key]["priority"] == "Core", row
        seen[row["id"]] = row


def link(key):
    return f"[{key}](http://localhost:8000/#/p/{key})" if key != "-" else "-"


def generate(local, refs):
    counts = Counter(r["status"] for r in refs)
    tiers = Counter(r["priority"] for r in local)
    audit = ["# NeetCode 150 · playable collection", "",
             f"[Official list]({SOURCE}) · [Local curriculum](../ROADMAP.md)", "",
             f'{len(problems.NEETCODE)} playable. Baseline before expansion — {counts["equivalent"]} equivalent · {counts["related variant"]} related variants · '
             f'{counts["missing"]} missing · {counts["unverified"]} unverified', "",
             "The titles open the source questions. Local IDs open Ascend when its server is running. "
             "Only equivalent entries can reuse an existing exercise. A reversible change of labels or "
             "edge direction and wider local bounds are acceptable when the same algorithm and answer apply. "
             "For Course Planner, exclude self-edges as required by Ascend. No progress is transferred.", "",
             "The public list supplied the names, links, groups and difficulties. Match decisions are local editorial judgments. "
             "Missing means no candidate identified in the existing bank. Those rows were screened by task, "
             "without an independent constraint review of every unmatched source page. "
             "The Play column links to the new exercise or a reused match. Ascend uses original examples and local input conventions.", "",
             "Generated from [neetcode150.tsv](../curriculum/neetcode150.tsv)."]
    last = None
    for r in refs:
        if last != r["section"]:
            last = r["section"]
            audit.extend(["", f"## {last}", "", "Question | Difficulty | Play | Baseline | Original ID | Comparison",
                          "---|---|---|---|---|---"])
        audit.append(f'[{r["title"]}](https://neetcode.io/problems/{r["slug"]}/question) | '
                     f'{r["difficulty"]} | {link(problems.NEETCODE[r["slug"]])} | {r["status"]} | {link(r["local_id"])} | {r["comparison"]}')
    plan = ["# Ascend interview curriculum", "",
            f'{len(local)} local problems · {tiers["Core"]} Core · {tiers["Reinforcement"]} Reinforcement · {tiers["Extra"]} Extra', "",
            "The original four-week plan remains available alongside this sequence. "
            "Core introduces a reusable decision. Reinforcement practices a variation or easier bridge. "
            "Extra keeps specialized techniques available. Mixed interviews reuse IDs without adding credit.", "",
            "The [NeetCode collection](docs/problem-audit.md) maps 150 references to 145 new exercises and five existing ones.", "",
            "## Local selection", "",
            "Edit [local.tsv](curriculum/local.tsv) and run `py -3.13 audit_curriculum.py`. "
            "Keep prerequisites earlier in the file. Use `--check` to detect stale documents. "
            "Start Ascend on port 8000 to use the local links."]
    for tier in ("Core", "Reinforcement", "Extra"):
        plan.extend(["", f"## {tier}"])
        for n, stage in enumerate(STAGES, 1):
            rows = [r for r in local if r["priority"] == tier and int(r["stage"]) == n]
            if not rows:
                continue
            plan.extend(["", f"### {n}. {stage} ({len(rows)})", "",
                         "Problem | ID | Pattern | Prerequisites | Reason", "---|---|---|---|---"])
            for r in rows:
                key = r["id"]
                p = problems.BY_ID[key]
                plan.append(f'{p.title} | {link(key)} | [{r["pattern"]}]({p.hint["url"]}) | '
                            f'{r["prerequisites"]} | {r["reason"]}')
    return {"ROADMAP.md": plan, "docs/problem-audit.md": audit}


if __name__ == "__main__":
    local, refs = read("local.tsv"), read("neetcode150.tsv")
    check(local, refs)
    for name, lines in generate(local, refs).items():
        path = ROOT / name
        body = "\n".join(lines) + "\n"
        if "--check" in sys.argv:
            assert path.read_text(encoding="utf-8") == body, name
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(body, encoding="utf-8")
        print(name, lines[2 if name == "ROADMAP.md" else 4])
