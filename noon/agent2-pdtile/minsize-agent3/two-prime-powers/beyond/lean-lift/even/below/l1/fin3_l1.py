# fin3_l1.py : one sentence of the second list said more than the search shows; the time again (each must match once).
import re, time
s = open("result.md").read()
now = time.gmtime()
old = re.search(r"put together at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("\"three finer\", \"the fourteen\" and \"read by nobody\" after the changes; the first eight stand only inside notes that tell what the text had as revised or what a program prints.",
  "\"three finer\" and \"the fourteen\" after the changes (`srch_l1.out`): they stand inside notes that tell what the text had as revised or as returned, or what a program prints, and in two sentences that are right as they are (Step 4, \"24 sizes\", of the sizes from 203 to 249; part 0, item 3, \"What is needed, and proved here\"). The marks \"read by nobody\" that the first revision set where its additions stand are left as they were set; part 0 tells what the second looks read."),
 (old.group(0), "put together at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`fin1_l1.py`, `fin2_l1.py` (the changes of this text), `numchk3_l1.py` (the look-up of the final text, with and without the referees' reports).",
  "`fin1_l1.py` to `fin3_l1.py` (the changes of this text), `numchk3_l1.py` (the look-up of the final text, with and without the referees' reports), `srch_l1.py` (the search for the old phrases)."),
]
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
