# Lemma N20 (a): "the kinds 11 and 13 do not occur together".  A built multiset of twenty on Z_1001 = Z_(7*11*13).
import numpy as np
from refcnt import bad_at, divisors, sums


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    for x in range(n):
        if all(x % m == r for r, m in zip(res, mods)):
            return x


n = 1001
# fourteen elements a_1..a_14 in the class 0 modulo 7, six single classes s_1..s_6 modulo 7
# modulo 13: s_1..s_6, a_1, a_2 in one class (eight), a_3..a_14 in the twelve others : ((8,1^12); 0)
# modulo 11: s_1..s_6, a_1..a_4 in one class (ten), a_5..a_14 in the ten others     : ((10,1^10); 0)
B = []
for j in range(1, 15):  # a_j
    r13 = 0 if j <= 2 else j - 2
    r11 = 0 if j <= 4 else j - 4
    B.append(crt((0, r11, r13), (7, 11, 13)))
for j in range(1, 7):
    B.append(crt((j, 0, 0), (7, 11, 13)))
print("B on Z_1001:", sorted(B))
for p in (7, 11, 13):
    cl = {}
    for b in B:
        cl[b % p] = cl.get(b % p, 0) + 1
    print("classes modulo", p, sorted(cl.values(), reverse=True))
s = sums(20)
out0 = s != 0
bad = {d: bad_at(B, d) & out0 for d in divisors(n) if d > 1}
for d in bad:
    print("outside F_0, bad at", d, ":", int(bad[d].sum()), "sums", sorted(set(s[bad[d]].tolist())))
pow7 = bad[7]
kind11 = bad[11] | bad[77]
kind13 = bad[13] | bad[91] | bad[143] | bad[1001]
print("bad at a power of 7:", int(pow7.sum()))
print("kind 11 (bad at 11 or 77):", int(kind11.sum()), "; of them at no power of 7:", int((kind11 & ~pow7).sum()))
print("kind 13 (bad at 13, 91, 143 or 1001):", int(kind13.sum()), "; of them not of kind 11 and at no power of 7:",
      int((kind13 & ~kind11 & ~pow7).sum()))
print("both kinds in one multiset:", bool(kind11.any() and kind13.any()))
tot = np.zeros(1 << 20, dtype=bool)
for d in bad:
    tot |= bad[d]
print("|N'| =", int(tot.sum()))
