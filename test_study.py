"""Disposable HTTP fixture. No reads or writes to the learner's data files."""
import json
import os
import tempfile
import threading
import unittest
from contextlib import contextmanager
from datetime import date, timedelta
from unittest.mock import patch
from urllib.request import Request, urlopen

import server as s


@contextmanager
def fixture(port=0):
    with tempfile.TemporaryDirectory() as folder, s.ThreadingHTTPServer(("127.0.0.1", port), s.Handler) as http:
        host = f"127.0.0.1:{http.server_port}"
        files = {name: os.path.join(folder, os.path.basename(getattr(s, name)))
                 for name in ("SOLUTIONS", "REVIEWS", "NOTES", "PROGRESS", "SOLVES")}
        with patch.multiple(s, DATA=folder, ALLOWED_HOSTS={host}, _tests={}, **files):
            t = threading.Thread(target=http.serve_forever, daemon=True)
            t.start()
            try:
                yield "http://" + host
            finally:
                http.shutdown()
                t.join()


class StudyTests(unittest.TestCase):
    def test_practice(self):
        with fixture() as base:
            def request(path, **payload):
                body = json.dumps(payload).encode() if payload else None
                with urlopen(Request(base + "/api/" + path, body, {"Content-Type": "application/json"})) as resp:
                    return json.load(resp)

            pid = "RangeSums"
            s.save_json(s.PROGRESS, {pid: "solved"})
            s.save_json(s.NOTES, {pid: "old note"})
            s.save_json(s.REVIEWS, {pid: {"step": 3, "due": "2020-01-01"}})
            s.save_json(s.SOLVES, {pid: [{"date": "2019-01-01", "hint": True, "min": 10}]})
            request("save", id=pid, code="# old solution")
            request("preference", id=pid, field="flagged", value=True)
            res = request("submit", id=pid, code=s.ref_code(s.P.BY_ID[pid]), retry=True, fresh=True)
            self.assertTrue(res["recalled"])
            self.assertNotIn(pid, s.load_json(s.REVIEWS))
            old = request("problems/" + pid)
            self.assertEqual(old["code"], "# old solution")
            self.assertEqual(old["note"], "old note")
            self.assertEqual(len(s.load_json(s.SOLVES)[pid]), 2)
            problems = request("problems")
            self.assertEqual(len(problems), 344)
            self.assertEqual(sum(x["priority"] == "Core" for x in problems), 82)
            self.assertTrue(next(x for x in problems if x["id"] == pid)["practice"]["flagged"])

            key = "NCClimbingStairs"
            ref = s.ref_code(s.P.BY_ID[key])
            request("preference", id=key, field="skipped", value=True)
            for kind in ("run", "custom", "submit"):
                result = request(kind, id=key, code=ref, input="5")
                self.assertEqual(result["verdict"], "Accepted")
            review = s.load_json(s.REVIEWS)[key]
            self.assertEqual(review["days"], [1, 3, 7])
            self.assertEqual(review["due"], (date.today()+timedelta(1)).isoformat())
            self.assertFalse(next(x for x in request("problems") if x["id"] == key)["practice"]["skipped"])
            reviews = {key: dict(review, due=date.today().isoformat())}
            s.save_json(s.REVIEWS, reviews)
            request("submit", id=key, code=ref, retry=True, fresh=True, hinted=True)
            self.assertEqual(s.load_json(s.REVIEWS)[key]["step"], 0)
            s.save_json(s.REVIEWS, reviews)
            request("submit", id=key, code=ref, intervals=[2, 4, 8])
            self.assertEqual(s.load_json(s.REVIEWS)[key]["due"], (date.today()+timedelta(3)).isoformat())
            self.assertEqual(len(s.load_json(s.SOLVES)[key]), 3)


if __name__ == "__main__":
    unittest.main()
