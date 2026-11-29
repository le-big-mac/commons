"""h*(n) of Lemma C recomputed: max over class sizes (r0 >= r1 >= r2 >= 0, at least two positive, sum n)
of min over u of bb(n - r_u) c_(r_u), with the bounds bb the text names; compared with c_(n-2)/2."""
from fractions import Fraction as Fr
from math import comb
def c(r): return Fr(comb(r, r // 2), 2 ** r)
small = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128), 9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
xbar = {10: Fr(17, 256), 12: Fr(63, 1024), 14: Fr(289, 4096), 16: Fr(631, 8192), 18: Fr(10659, 131072), 20: Fr(24421, 262144), 22: Fr(96611, 1048576), 24: Fr(812941, 8388608),
        26: Fr(96350, 10 ** 6), 28: Fr(96056, 10 ** 6), 30: Fr(100201, 10 ** 6)}
def bb(r, variant):
    if r in small: return small[r]
    if r % 2: return Fr(1, 4)
    if variant == 'text' and r in xbar: return min(c(r) + xbar[r], Fr(47, 128))
    return Fr(47, 128)
for variant in ('text', 'upper (47/128 for every even r >= 10)'):
    print('variant:', variant); differ = []
    for n in range(2, 62, 2):
        best = None
        for r2 in range(0, n // 3 + 1):
            for r1 in range(max(r2, 1), (n - r2) // 2 + 1):
                r0 = n - r1 - r2
                v = min(bb(n - r, variant) * c(r) for r in (r0, r1, r2))
                if best is None or v > best[0]: best = (v, (r0, r1, r2))
        tgt = c(n - 2) / 2 if n >= 4 else None
        same = (best[0] == tgt)
        if n <= 12 or not same: print('  n = %2d  h* = %s = %.6f at %s   c_(n-2)/2 = %s  equal: %s   h* <= c_n: %s' % (n, best[0], float(best[0]), best[1], tgt, same, best[0] <= c(n)))
        if not same: differ.append(n)
    print('  n (even, 2..60) with h* != c_(n-2)/2:', differ)
