"""Cross-check original exercises and run their actual spoiler code in isolated judge processes."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
import random
import sys
import traceback

import problems as P
import server as S
from nc.base import REGISTRY
from nc.nodes import invoke


def verify(p):
    try:
        compile(P.starter(p), "starter.py", "exec")
        src = S.ref_code(p)
        compile(src, "solution.py", "exec")
        rng = random.Random("check" + p.id)
        cases = list(p.examples) + list(p.edges) + [p.gen(rng, False) for _ in range(300)]
        for args in cases:
            expected = p.brute(*deepcopy(args))
            actual = p.ref(*deepcopy(args))
            if not S.same(p, actual, expected, args) or not S.same(p, expected, actual, args):
                raise AssertionError(str((args, expected, actual))[:600])
        tests = P.build_tests(p)
        assert p.examples and len(tests) >= 28
        for args, exp in tests:
            assert len(args) == len(P.params(p)), args
        custom = "\n".join(json.dumps(v) for v in tests[0][0])
        assert S.parse_custom_input(p, custom) == (tests[0][0], "")
        result = S.judge(src, p, tests, True)
        assert result["verdict"] == "Accepted", str(result)[:1100]
        assert any(not S.same(p, None, exp, args) for args, exp in tests)
    except Exception:
        return f"{p.number} {p.func}: {traceback.format_exc()[-1400:]}"


if __name__ == "__main__":
    assert len(P.BY_ID) == 344 and len(P.NEETCODE) == 150
    assert len(REGISTRY) == 145
    assert all(n == P.BY_ID[k].nc_index for n,k in enumerate(P.NEETCODE.values(),1))
    for number,args in [(33, [[[2,0]]]), (82, [[[2],[1]]])]:
        try:
            invoke(number, lambda x: x, args)
        except ValueError:
            pass
        else:
            raise AssertionError("accepted original in place of deep copy")
    selected = [REGISTRY[int(s)] for s in sys.argv[1:]] or list(REGISTRY.values())
    with ThreadPoolExecutor(max_workers=4) as pool:
        errors = [x for x in pool.map(verify, selected) if x]
    for error in errors:
        print(error)
    print(f"{len(selected)-len(errors)} / {len(selected)} passed")
    sys.exit(bool(errors))
