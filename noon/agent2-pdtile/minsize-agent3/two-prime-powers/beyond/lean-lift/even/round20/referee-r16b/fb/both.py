# Copy B: a multiset of twenty elements on Z_1001 built to have signings of the kind 11 AND of the kind 13 at once
# (T20's Lemma N20 (a) says "the kinds 11 and 13 do not occur together"; R16b's Lemma E20 has "at most 20 + 6").
# Fourteen elements a_1..a_14 congruent to 0 modulo 7 and six elements n_1..n_6 congruent to 1..6 modulo 7.
# Modulo 11: a_1..a_4 and n_1..n_6 in the class 0, a_5..a_14 in the classes 1..10:   structure ((10,1^10); 0).
# Modulo 13: a_1, a_2 and n_1..n_6 in the class 0, a_3..a_14 in the classes 1..12:   structure ((8,1^12); 0).
import sys
sys.argv = ["both", "rand", "1", "0"]
import test_e, exlib

r7 = [0] * 14 + [1, 2, 3, 4, 5, 6]
r11 = [0, 0, 0, 0] + list(range(1, 11)) + [0] * 6
r13 = [0, 0] + list(range(1, 13)) + [0] * 6
B, n = test_e.crt([(7, r7), (11, r11), (13, r13)])
assert n == 1001
out, fails = test_e.analyse(B, n)
print("B =", B, "on Z_%d" % n)
print("classes modulo 7:", sorted([r7.count(x) for x in set(r7)], reverse=True), " modulo 11:", sorted([r11.count(x) for x in set(r11)], reverse=True),
      " modulo 13:", sorted([r13.count(x) for x in set(r13)], reverse=True))
print("E, kind 7, kind 11, kind 13, outside F_0 and bad at a power of 7:", out["E"], out["k7"], out["k11"], out["k13"], out["p7"])
print("failures of the clauses of Lemma E20:", fails)
# by divisor, from the definition, over all signings with first sign +
import numpy as np
inF0 = np.zeros(1 << 19, dtype=bool)
inF0[exlib.bad_half(B, 1)] = True
for d in exlib.divisors(n):
    if d > 1:
        idx = exlib.bad_half(B, d)
        print("   bad at", d, ": all", 2 * len(idx), " outside F_0:", 2 * int((~inF0[idx]).sum()))

# The same for EIGHTEEN elements (T18's Lemma N18 (a): at most 6 of the kind 11, at most 2 of the kind 13):
# twelve elements a_1..a_12 congruent to 0 modulo 7, six elements n_1..n_6 congruent to 1..6 modulo 7;
# modulo 11: a_1, a_2 and n_1..n_6 in the class 0, a_3..a_12 in the classes 1..10:  ((8,1^10); 0);
# modulo 13: n_1..n_6 in the class 0, a_1..a_12 in the classes 1..12:               ((6,1^12); 0).
def crt18(parts):
    res = [0] * 18
    mod = 1
    for pa, r in parts:
        inv = pow(mod, -1, pa) if mod > 1 else 1
        for i in range(18):
            res[i] = res[i] + mod * (((r[i] - res[i]) * inv) % pa)
        mod *= pa
    return res, mod
r7 = [0] * 12 + [1, 2, 3, 4, 5, 6]
r11 = [0, 0] + list(range(1, 11)) + [0] * 6
r13 = list(range(1, 13)) + [0] * 6
A, n = crt18([(7, r7), (11, r11), (13, r13)])
print("eighteen elements: A =", A, "on Z_%d" % n)
inF0 = np.zeros(1 << 17, dtype=bool)
inF0[exlib.bad_half(A, 1)] = True
tot = np.zeros(1 << 17, dtype=bool)
k11 = np.zeros(1 << 17, dtype=bool)
k13 = np.zeros(1 << 17, dtype=bool)
k7 = np.zeros(1 << 17, dtype=bool)
for d in exlib.divisors(n):
    if d > 1:
        idx = exlib.bad_half(A, d)
        print("   bad at", d, ": all", 2 * len(idx), " outside F_0:", 2 * int((~inF0[idx]).sum()))
        tot[idx] = True
        q = max(exlib.factor(d))
        {7: k7, 11: k11, 13: k13}[q][idx] = True
print("   live levels:", {p: exlib.live_levels(A, p, 1) for p in (7, 11, 13)})
print("   outside F_0: bad at some d > 1:", 2 * int((tot & ~inF0).sum()), " largest prime 7:", 2 * int((k7 & ~inF0).sum()),
      " 11:", 2 * int((k11 & ~inF0).sum()), " 13:", 2 * int((k13 & ~inF0).sum()), " both 11 and 13:", 2 * int((k11 & k13 & ~inF0).sum()))
