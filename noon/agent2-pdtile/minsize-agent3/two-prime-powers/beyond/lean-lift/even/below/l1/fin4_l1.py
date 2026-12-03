# fin4_l1.py : the first sentence said of both referees what the facts of the second looks say of one; the time again.
import re, time
s = open("result.md").read()
now = time.gmtime()
old = re.search(r"put together at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("At short second looks both referees found their changes made and required eight changes, none of them a number or a bound of a numbered statement; those are made,",
  "At short second looks the two referees required eight changes, none of them a number or a bound of a numbered statement (part 0 has their words); those are made,"),
 (old.group(0), "put together at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`fin1_l1.py` to `fin3_l1.py` (the changes of this text)", "`fin1_l1.py` to `fin4_l1.py` (the changes of this text)"),
]
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
