# The brief's multiset, its sixteen reductions, and the multiset that K21's Proposition 5 says has 247556.
import sys, time
from math import prod
import numpy as np
import cnt

BRIEF = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725,
         3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
N = 4849845
P5 = [1413126, 3646995, 690900, 4137630, 3873705, 3983070, 1151007, 1121190, 4072068, 1957065, 3343620, 1531200,
      2977975, 894075, 2759610, 2036034, 866775, 4465965, 61215, 1388100, 2127125]

assert len(BRIEF) == 21 and len(P5) == 21 and N == 3 * 5 * 7 * 11 * 13 * 17 * 19
sg = cnt.Signs(21)


def least(per, bad):
    seen = np.zeros(sg.N, dtype=bool)
    out = {}
    for d in sorted(per):
        s = per[d]
        new = s[~seen[s]]
        if len(new):
            out[d] = 2 * len(new)
        seen[s] = True
    return out


t0 = time.time()
c, per, bad = cnt.count_all(sg, BRIEF, N, want_sets=True)
print("the brief's multiset on Z_4849845:", c, "by least divisor:", least(per, bad), "seconds %.1f" % (time.time() - t0))
assert c == 248462
for p in (3, 5, 7, 11, 13, 17, 19):
    cl = {}
    for b in BRIEF:
        cl[b % p] = cl.get(b % p, 0) + 1
    print("  classes modulo", p, sorted(cl.values(), reverse=True))

T = {11: 994, 13: 272, 17: 20, 19: 6}
import itertools
vals = []
for r in range(5):
    for Pi in itertools.combinations((11, 13, 17, 19), r):
        n = 105 * prod(Pi)
        c, _, _ = cnt.count_all(sg, [b % n for b in BRIEF], n)
        want = 247170 + sum(T[q] for q in Pi)
        print("  Pi =", Pi, "modulus", n, "count", c, "247170 + sum t_q =", want, "EQUAL" if c == want else "DIFFERENT")
        assert c == want
        vals.append(c)
print("sixteen reductions: all equal to 247170 + the sum of 994, 272, 20, 6 over Pi (ASSERTED)")

t0 = time.time()
c, per, bad = cnt.count_all(sg, P5, N, want_sets=True)
print("the multiset of Proposition 5 on Z_4849845:", c, "by least divisor:", least(per, bad), "seconds %.1f" % (time.time() - t0))
for p in (3, 5, 7, 11, 13, 17, 19):
    cl = {}
    for i, b in enumerate(P5):
        cl.setdefault(b % p, []).append(i)
    big = max(cl.values(), key=len)
    print("  classes modulo", p, sorted((len(v) for v in cl.values()), reverse=True), "single elements at positions",
          sorted(v[0] for v in cl.values() if len(v) == 1), "the large class:", big)
assert c == 247556
