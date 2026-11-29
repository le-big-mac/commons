"""The numbers of the proofs for nine and eleven elements, in exact fractions: the terms of Proposition 3 (third
text) for every way the multiset can split modulo 3, and the bounds of Proposition 5 (third text, with the exact
beta(3..8) for BB) for every structure (sizes of the full group, number R of elements outside)."""
from fractions import Fraction as Fr
from math import comb
BETA = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128)}
E3 = {1: Fr(0), 2: Fr(0), 3: Fr(1, 4), 4: Fr(0), 5: Fr(3, 16), 6: Fr(1, 32), 7: Fr(5, 32), 8: Fr(1, 32), 9: Fr(35, 256), 10: Fr(5, 128)}
def c(r): return Fr(comb(r, r // 2), 2 ** r) if r % 2 == 0 else Fr(0)
def P(k, v): return Fr(comb(k, (k + v) // 2), 2 ** k) if abs(v) <= k and (k + v) % 2 == 0 else Fr(0)
def parts(n, k, mx=None):
    """partitions of n into exactly k parts, each at least 1, non-increasing"""
    mx = n if mx is None else mx
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n - k + 1, mx), 0, -1):
        for rest in parts(n - a, k - 1, a): yield (a,) + rest
def term3(pat):
    if len(pat) == 1: return Fr(0)
    if len(pat) == 2:
        r0, r1 = pat
        if r0 in (3, 5) and r1 in (3, 5): return E3[r0] * E3[r1] / 2
        return c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
    g = sum(P(pat[0], v) * P(pat[1], v) * P(pat[2], v) for v in range(-20, 21) if v != 0)
    a = Fr(1); b = Fr(1)
    for r in pat: a *= c(r) + E3[r]; b *= c(r)
    return g + a - b
def lam(sizes, R):
    k = sum(1 for r in sizes if r == 1)
    om = Fr(1) if R == 0 else (Fr(0) if R == 1 else Fr(1, 2))
    if k == 0:
        assert sizes == (3, 2, 2, 2, 2) or R == 1, (sizes, R)      # the only structure without a single element (m = 11)
        return Fr(1, 32) * om
    phi = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: phi *= BETA[r + 1]
    return phi * om
for m, unit, heavy in ((9, 256, {5: (5, 1, 1, 1, 1), 7: (3,) + (1,) * 6}), (11, 1024, {5: (7, 1, 1, 1, 1), 7: (5,) + (1,) * 6, 11: (1,) * 11})):
    print('=== m = %d; all numbers in units of 1/%d' % (m, unit))
    best = Fr(0); second = Fr(0)
    for k in (1, 2, 3):
        for pat in parts(m, k):
            t = term3(pat); print('  3-split %-12s term %s' % (pat, t * unit))
            if pat == (m - 2, 1, 1): best = t
            else: second = max(second, t)
    print('  split (%d,1,1): %s; largest other term: %s' % (m - 2, best * unit, second * unit))
    tot_other = second; tot_heavy = best
    for q in heavy:
        top = Fr(0); other = Fr(0); n = 0
        for R in range(0, m - q + 1):
            for sizes in parts(m - R, q):
                l = lam(sizes, R); n += 1
                print('  prime %2d  sizes %-36s R=%d  bound %s' % (q, sizes, R, l * unit))
                if sizes == heavy[q] and R == 0: top = l
                else: other = max(other, l)
        print('  prime %d: %d structures; bound for %s with R=0: %s; largest bound of another structure: %s' % (q, n, heavy[q], top * unit, other * unit))
        tot_other += max(top, other)
    print('  sum for a split other than (%d,1,1): %s' % (m - 2, tot_other * unit))
