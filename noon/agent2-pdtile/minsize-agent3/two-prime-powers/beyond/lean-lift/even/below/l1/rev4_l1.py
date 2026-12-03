# rev4_l1.py : the quotation of R's Statement 3 in part 5 says where it is cut; the time again (each must match once).
import re, time
s = open("result.md").read()
now = time.gmtime()
old = re.search(r"and put together again at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("R's Statement 3 is given \"Q2's Lemma 1 (cells)", "R's Statement 3 is given (the first part of its \"Given\" line, cut before the words \"for (iii′) only\", which name what its clause (iii′) alone takes, and before the bracket that follows them) \"Q2's Lemma 1 (cells)"),
 ("begins \"Let m be odd and B a multiset of m elements of Z_n. Then\" and ends \"so **|N(B)|", "begins \"Let m be odd and B a multiset of m elements of Z_n. Then\", and its last clause, before the list of the numbers U(m), reads \"so **|N(B)|"),
 (old.group(0), "and put together again at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`rev1_l1.py`, `rev2_l1.py`, `rev3_l1.py` (the changes of this text and its last part)", "`rev1_l1.py` to `rev4_l1.py` (the changes of this text and its last part)"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
