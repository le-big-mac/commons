# The referee's multiset of twenty elements on Z_1001 with signings of the kind 11 AND of the kind 13 (T20's Lemma N20 (a) says they do not occur together).
# Fourteen elements t = 0..13 are 0 modulo 7, six elements M_1..M_6 are 1..6 modulo 7.
# Modulo 13: t = 0, 1 and the six M in the class 0 (a subclass of eight), t = 2..13 single in the classes 1..12:  (8,1^12).
# Modulo 11: t = 0, 1, 2, 3 and the six M in the class 0 (a subclass of ten), t = 4..13 single in the classes 1..10: (10,1^10).
import numpy as np
import rc, chk
rows = []
for t in range(14):
    rows.append([0, 0 if t < 4 else t - 3, 0 if t < 2 else t - 1])
for i in range(1, 7): rows.append([i, 0, 0])
B = [rc.crt(r, [7, 11, 13]) for r in rows]; n = 1001
print("B =", B, "on Z_1001; classes modulo 7:", sorted([sum(1 for b in B if b % 7 == c) for c in range(7)], reverse=True),
      "; modulo 11:", sorted([sum(1 for b in B if b % 11 == c) for c in range(11)], reverse=True),
      "; modulo 13:", sorted([sum(1 for b in B if b % 13 == c) for c in range(13)], reverse=True))
ds, cl = chk.classes(B, n)
tab = {}
for D, s, cnt in cl:
    if s == 0: continue
    D = [d for d in D if d > 1]
    if D: tab[(tuple(D), abs(s))] = tab.get((tuple(D), abs(s)), 0) + cnt
print("signings outside sum 0, by the set of divisors > 1 at which they are bad and the absolute sum:", tab)
print("in all outside sum 0:", sum(tab.values()), "; bad at 77:", sum(v for (D, s), v in tab.items() if 77 in D), "; bad at 91:", sum(v for (D, s), v in tab.items() if 91 in D),
      "; bad at a power of 7:", sum(v for (D, s), v in tab.items() if 7 in D))
st = chk.new20(); print("check20 (E, kind 7, kind 11, kind 13, N'):", chk.check20(B, n, st))
