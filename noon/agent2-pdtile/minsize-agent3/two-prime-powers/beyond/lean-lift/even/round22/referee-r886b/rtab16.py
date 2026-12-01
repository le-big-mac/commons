# Referee: the numbers a(L, k_X) of Statement U16 (ii) for all 365 vectors, held against exact counts:
# for each of the three lists one multiset of sixteen elements on Z_5 with these class sizes; N_5 = bad at 5, not of
# sum 0, counted from the definition; for every one of the 12870 parts X of eight elements the largest number of
# signings of N_5 with one common part on X, compared with the formula.
import numpy as np
import rlib
from rrow import a_of, p, LARGE
from runion import masks8, maxpart

seen = {}
for L in LARGE:
    A = [c for c in range(5) for _ in range(L[c])]
    idx = rlib.bad_at(A, 5)
    sm = rlib.sum_of(16)
    n5 = idx[sm[idx] != 0]
    want = 2
    for l in L:
        want *= p(l, 2)
    assert len(n5) == want, (L, len(n5), want)
    M = masks8(16)
    got = maxpart(n5, M)
    cm = [sum(1 << t for t in range(16) if A[t] == c) for c in range(5)]
    for j in range(len(M)):
        kX = tuple(bin(int(M[j]) & m).count("1") for m in cm)
        if (L, kX) not in seen:
            seen[(L, kX)] = a_of(kX, tuple(l - x for l, x in zip(L, kX)))
        a = seen[(L, kX)]
        assert int(got[j]) == a, (L, kX, a, got[j])
    print("list", L, "|N_5| =", len(n5), "parts compared:", len(M), "largest a:", int(got.max()))
print("vectors (L, k_X) covered:", len(seen))
cap = {L: 16 * (2 * p(L[0], 2) * p(L[1], 2) * p(L[2], 2) * p(L[3], 2) * p(L[4], 2) + 8) for L in LARGE}
worst = 0
for (L, kX), a in seen.items():
    kXp = tuple(l - x for l, x in zip(L, kX))
    b = seen[(L, kXp)]
    worst = max(worst, min(cap[L], 34 * a + 128) + min(cap[L], 34 * b + 128))
print("largest sum of the two minima, with a and b from the exact counts:", worst)
