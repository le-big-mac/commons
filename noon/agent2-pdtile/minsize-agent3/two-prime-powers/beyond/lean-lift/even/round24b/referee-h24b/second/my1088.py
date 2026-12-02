# Referee h24b, second look: Statement 3 (e') bounds T+(B, i), the signings at the LIVE higher levels (1024).
# The author's program (h24lib.py:81) asserts 1024 for ALL signings outside F_0 at divisors with a higher exponent of 5.
# Here: (2,2,2,2,2) with a class K_0 of fourteen at level 2 on Z_4375 = 625 * 7; K_0 is one class modulo 125 (level 3 not live)
# and (4,4,2,2,2) modulo 625 (level 4 live); modulo 7 K_0 is (2^7) and each class of H is one residue; each class of H is one residue modulo 625.
import numpy as np
import mycount as mc
import mylib3 as ml

def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

r5 = []
r7 = []
for d in range(5):                       # H: the class 0 modulo 5, five classes modulo 25, each of two equal residues modulo 625
    r5 += [5 * d, 5 * d]
    r7 += [d, d]
for d, size in enumerate([4, 4, 2, 2, 2]):   # K_0: the class 1 modulo 125, five classes modulo 625
    r5 += [1 + 125 * d] * size
k7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
# spread the residues of 7 over K_0 so that no class modulo 625 is special: take them in an order that mixes
order = [0, 2, 4, 6, 8, 10, 12, 1, 3, 5, 7, 9, 11, 13]
r7 += [k7[j] for j in order]
n = 4375
B = [crt(t, (625, 7)) for t in zip(r5, r7)]
N, per, allp = mc.count(B, n, detail=True)
i = 2
for k in range(1, 5):
    print("level", k, "of 5:", mc.level_structure(B, n, k))
pure = per[25]
tpp = np.setdiff1d(mc.union(per, [d for d in per if d % 25 == 0 and d % 125 != 0]), pure)
high_all = mc.union(per, [d for d in per if d % 125 == 0])
live = [k for k in range(3, 5) if mc.level_structure(B, n, k)[0]]
tplus = mc.union(per, [d for d in per if any(d % 5 ** k == 0 and d % 5 ** (k + 1) != 0 for k in live)])
A = mc.union(per, [d for d in per if d % 5 != 0])
print("Z_%d | B = %s" % (n, sorted(B)))
print("|N'| = %d ; pure at 25: %d ; |A| = %d ; |T''(B, 2)| = %d ; live levels above 2: %s ; |T+(B, 2)| (live higher levels) = %d ; "
      "all signings outside F_0 at divisors with a higher exponent of 5: %d ; by divisor: %s" % (
      N, len(pure), len(A), len(tpp), live, len(tplus), len(high_all), {d: len(per[d]) for d in sorted(per) if d % 125 == 0}))
assert len(tplus) <= 1024 and N <= 10012
print("Statement 3 (e'): |T+| <= 1024 holds; |N'| <= 10012 holds")
print("the clause 'all signings at a higher exponent of 5 are at most 1024':", "HOLDS" if len(high_all) <= 1024 else "FAILS (%d)" % len(high_all))
