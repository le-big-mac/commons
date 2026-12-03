# fix6_l1.py : a heading and a count in result.md; the time of this last change.
import re, time
s = open("result.md").read()
now = time.gmtime()
old_time = re.search(r"this text was put together at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d) \(a first time at 23:53;", s)
reps = [
 ("*Step 6 ((iv), (v)).*", "*Step 6 ((iv), (v), (vi)).*"),
 ("and five lines of `consts.out` that a search for", "and six lines of `consts.out` that a search for"),
 (old_time.group(0), "this text was put together at %s UTC on %s (a first time at 23:53;" % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`fix1_l1.py` to `fix5_l1.py`, `fill_l1.py`", "`fix1_l1.py` to `fix6_l1.py`, `fill_l1.py`"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
