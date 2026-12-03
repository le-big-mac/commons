# rev3_l1.py : last small changes of the revised result.md after my reading of its part 0 (each must match once).
import re, time
s = open("result.md").read()
now = time.gmtime()
old = re.search(r"and put together again at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("one sentence added to each of Statement 6 (i), (iii), (v); and the label of the table in (i).", "one sentence added to each of Statement 6 (i), (iii), (v); and the line that introduces the table in (i)."),
 ("(least room 6.5·10^(−6), at 10001), at the five sizes beyond", "(least room about 6.5·10^(−6), at 10001), at the five sizes beyond"),
 ("(the room at 25 is 2.7·10^(−6))", "(the room at 25 is about 2.7·10^(−6))"),
 ("The time for all odd sizes up to r grows about like r^2.9 (0.5 s to 2001, 10.4 s to 6001, 45.3 s to 10001).",
  "The time for all odd sizes up to r grows about like r^2.9 (0.5 s to 2001, 10.4 s to 6001, 45.3 s to 10001). *After the reports:* `rev_l1.py` forms again what the referees found (the least constant of the planner's form; the number 124; the sizes of Remark V; the two lists of Statement 7 (d); the equalities in Statement 5 (c) and in (B3)) and every number of the text that stands as a bound, with its rounding named (part 4, the item \"Added after the reports\"). By their reports the two referees formed U(r) at every odd r from 5 to 10001 by programs of their own, equal to mine."),
 (old.group(0), "and put together again at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`rev1_l1.py`, `rev2_l1.py` (the changes of this text and its last part)", "`rev1_l1.py`, `rev2_l1.py`, `rev3_l1.py` (the changes of this text and its last part)"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
