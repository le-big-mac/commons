# Referee j22b: the multiset of R18a's Remark R22''' (2) (iii) (twenty-two different values), cut from R18a's final
# text, counted by refcount.py and by the author's counter (authcnt.py, a copy of roundj/j22/cnt22.py).
import re, sys
import numpy as np
import refcount as rc
import authcnt as ac
EVEN = "/home/agent3/lean/lift-check/even/"
ra = re.sub(r"\s+", " ", open(EVEN + "round22/r18a/result.final.md", encoding="utf-8").read())
k = ra.index("836930 is attained by a multiset that is not eleven pairs")
L3 = [int(x) for x in re.search(r"\[([0-9, ]+)\]", ra[k:]).group(1).split(",")]
k2 = ra.index("the multiset of (1) with P = {")
mm = re.search(r"P = \{(\d+), (\d+)\} and P′ = \{(\d+), (\d+)\}", ra[k2:k2 + 200])
p1, p2, q1, q2 = [int(x) for x in mm.groups()]
# P = {31348, 31348} becomes {p1, p2}, P' = {18713, 18713} becomes {q1, q2}
assert L3.count(p1) == 2 and L3.count(q1) == 2, (p1, q1)
L4 = [x for x in L3 if x not in (p1, q1)] + [p1, p2, q1, q2]
assert len(L4) == 22 and len(set(L4)) == 22
n = 93555
r = rc.count(L4, n)
a = ac.count(L4, n)
print("R22''' (2) (iii): %s on Z_%d: %d different values; first split %s" % (L4, n, len(set(L4)), rc.first_split(L4, n)))
print("mine: bad %d, sum 0 %d, outside %d; the author's counter: bad %d, outside %d; per divisor equal: %s"
      % (r["bad"], r["sum0"], r["outside"], a["bad"], a["outside"], r["per"] == a["per"]))
assert r["bad"] == 836930 == a["bad"] and r["per"] == a["per"]
print("the two elements of P differ by", abs(p1 - p2), "=", abs(p1 - p2) // 8505, "* 8505; of P' by", abs(q1 - q2), "=", abs(q1 - q2) // 8505, "* 8505")
assert (p1 - p2) % 8505 == 0 and (q1 - q2) % 8505 == 0
print("refrecord2.py: done; every assertion held")
