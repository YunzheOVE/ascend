"""Shared registration for exercises defined by standalone solution functions."""
import csv
from functools import wraps
from html import escape
import inspect
from pathlib import Path
from textwrap import indent, dedent

from .nodes import invoke

with (Path(__file__).resolve().parents[1] / "curriculum/neetcode150.tsv").open(encoding="utf8") as f:
    CATALOG = dict(enumerate(csv.DictReader(f, delimiter="\t"), 1))

REGISTRY = {}
DEFAULTS = [
    (9, "bronze/intro-sets"), (14, "silver/two-pointers"), (20, "gold/sliding-window"),
    (22, "silver/binary-search-sorted-array"), (23, "silver/binary-search"),
    (27, "silver/binary-search-sorted-array"), (38, "bronze/simulation"),
    (44, "gold/stacks"), (59, "silver/intro-tree"), (62, "silver/intro-tree"),
    (72, "bronze/complete-rec"), (79, "silver/priority-queues"), (92, "silver/graph-traversal"),
    (98, "gold/shortest-paths"), (121, "gold/intro-dp"), (129, "bronze/intro-greedy"),
    (135, "silver/greedy-sorting"), (142, "silver/intro-bitwise"), (150, "bronze/simulation")
]


def exercise(number, prompt, hint, examples, gen, brute, edges=(), check=None, module=None):
    def register(fn):
        row = CATALOG[number]
        assert number not in REGISTRY and row["status"] != "equivalent", number
        key = "NC" + "".join(s.capitalize() for s in row["slug"].split("-"))
        item = type(key, (), {})
        item.number = number
        item.title = row["title"]
        item.difficulty = row["difficulty"]
        item.func = fn.__name__
        item.source = "https://neetcode.io/problems/" + row["slug"] + "/question"
        item.statement = "<p>" + escape(prompt).replace("\n", "<br>") + "</p>"
        item.module = module or next(name for end, name in DEFAULTS if number <= end)
        item.question = hint
        item.examples, item.edges = list(examples), list(edges)
        item.gen, item.brute = staticmethod(gen), staticmethod(brute)
        if check:
            item.check = staticmethod(check)
        item.implementation = staticmethod(fn)

        @wraps(fn)
        def reference(*args):
            if number == 59:
                return invoke(number, fn.__globals__["Codec"]().serialize, args)
            return invoke(number, fn, args)

        item.ref = staticmethod(reference)
        REGISTRY[number] = item
        return fn
    return register


def solution(p):
    if p.number == 59:
        return inspect.getsource(p.implementation.__globals__["Codec"]).replace("class Codec:", "class Solution:")
    name = "def " + p.func + "("
    source = dedent(inspect.getsource(p.implementation))
    source = source[source.index(name):].replace(name, name + "self, ", 1)
    return "class Solution:\n" + indent(source, "    ")


def install(problem, originals, groups, module_of):
    from . import arrays, dynamic, graphs, pointers
    hints = {module_of(p): p.hint for p in originals}
    old = {p.id: p for p in originals}
    result = {}
    for n, row in CATALOG.items():
        if row["status"] == "equivalent":
            p = old[row["local_id"]]
            p.source = "https://neetcode.io/problems/" + row["slug"] + "/question"
        else:
            p = problem(REGISTRY[n])
            h = hints[p.module]
            p.hint = dict(module=h["module"], url=h["url"], pattern=p.question,
                          similar="NeetCode 150 · " + row["title"])
            groups.setdefault("NeetCode 150 · " + row["section"], []).append(p.id)
        p.nc_title = row["title"]
        p.nc_index = n
        result[row["slug"]] = p.id
    assert len(set(result.values())) == 150
    return result
