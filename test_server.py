"""Self-check for the review schedule: `python test_server.py`. Uses a temporary file, never your data/."""
import os
import tempfile
from datetime import date, timedelta

import server as S

day = lambda n: (date.today() + timedelta(n)).isoformat()

with tempfile.TemporaryDirectory() as tmp:
    S.REVIEWS = os.path.join(tmp, "reviews.json")
    sched = lambda **kw: (S.schedule_review("P", **kw), S.load_json(S.REVIEWS).get("P"))

    # a quick, clean first solve: due in 3 days, step 0
    note, r = sched(accepted=True, first_solve=True, minutes=12, hinted=False)
    assert r == {"step": 0, "due": day(3)} and note.startswith("Solved in 12 min."), (note, r)

    # an on-time clean re-solve moves up a step
    S.save_json(S.REVIEWS, {"P": {"step": 0, "due": day(0)}})
    note, r = sched(accepted=True, first_solve=False, minutes=20, hinted=False)
    assert r == {"step": 1, "due": day(7)}, r

    # a hinted re-solve comes back tomorrow at the same step
    S.save_json(S.REVIEWS, {"P": {"step": 2, "due": day(0)}})
    note, r = sched(accepted=True, first_solve=False, minutes=10, hinted=True)
    assert r == {"step": 2, "due": day(1)} and "you opened a hint" in note, (note, r)

    # a slow first solve goes in the queue for tomorrow
    S.save_json(S.REVIEWS, {})
    note, r = sched(accepted=True, first_solve=True, minutes=S.SLOW_MIN + 1, hinted=False)
    assert r == {"step": 0, "due": day(1)} and f"it took {S.SLOW_MIN + 1} min" in note, (note, r)

    # a slow solve of a problem that isn't due yet pulls it forward
    S.save_json(S.REVIEWS, {"P": {"step": 1, "due": day(5)}})
    note, r = sched(accepted=True, first_solve=False, minutes=45, hinted=False)
    assert r == {"step": 1, "due": day(1)}, r

    # exactly SLOW_MIN is not slow; a wrong answer on a due review still resets it
    S.save_json(S.REVIEWS, {})
    note, r = sched(accepted=True, first_solve=True, minutes=S.SLOW_MIN, hinted=False)
    assert r["due"] == day(3), r
    S.save_json(S.REVIEWS, {"P": {"step": 2, "due": day(0)}})
    note, r = sched(accepted=False, first_solve=False, minutes=5, hinted=False)
    assert r == {"step": 0, "due": day(1)} and note == "Review missed: it comes back tomorrow.", (note, r)

    # no time measured (old page): same as before
    S.save_json(S.REVIEWS, {})
    note, r = sched(accepted=True, first_solve=True)
    assert r["due"] == day(3) and not note.startswith("Solved in"), (note, r)

print("review schedule: all checks pass")
