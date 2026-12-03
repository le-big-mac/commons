# rev6_l1.py : one "every" of part 0 that said more than rev_l1.py does; the time; (each must match once).
import re, time
s = open("result.md").read()
now = time.gmtime()
old = re.search(r"and put together again at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("and every number of the text that stands as a bound, with its rounding named (part 4, the item \"Added after the reports\").",
  "and the numbers of the text that stood as bounds and were printed to the nearest (the sum beyond 400, the two listing constants, table (g), B), each with its rounding named (part 4, the item \"Added after the reports\"); the other bounds I held against the formats of my programs by reading (part 10)."),
 (old.group(0), "and put together again at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`rev1_l1.py` to `rev5_l1.py` (the changes of this text and its last part)", "`rev1_l1.py` to `rev6_l1.py` (the changes of this text and its last part)"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
