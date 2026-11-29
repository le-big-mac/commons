"""h*(n) of Lemma C up to n = 100, three sets of bounds bb for beta(even r >= 10):
 'text'  : min(c_r + xbar*(r), 47/128) for 10 <= r <= 30 (Theorem 6 of w1/result.md), 47/128 beyond;
 'texts-only': the bounds of quarter/three Remark 6.1 (r = 10, 12) and of quarter/one table.out b(r) (r = 14..26, 28, 30), 47/128 beyond;
 'upper' : 47/128 for every even r >= 10."""
from fractions import Fraction as Fr
from math import comb
def c(r): return Fr(comb(r, r // 2), 2 ** r)
small = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128), 9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
xbar = {10: Fr(17, 256), 12: Fr(63, 1024), 14: Fr(289, 4096), 16: Fr(631, 8192), 18: Fr(10659, 131072), 20: Fr(24421, 262144), 22: Fr(96611, 1048576), 24: Fr(812941, 8388608),
        26: Fr(96350, 10 ** 6), 28: Fr(96056, 10 ** 6), 30: Fr(100201, 10 ** 6)}
texts = {10: Fr(83, 256), 12: Fr(615, 2048), 14: Fr(2759, 8192), 16: Fr(11431, 32768), 18: Fr(22301, 65536), 20: Fr(86387, 262144), 22: Fr(672239, 2097152),
         24: Fr(1307819, 4194304), 26: Fr(2555035, 8388608), 28: Fr(297685, 10 ** 6), 30: Fr(291776, 10 ** 6)}
def bb(r, variant):
    if r in small: return small[r]
    if r % 2: return Fr(1, 4)
    if variant == 'text' and r in xbar: return min(c(r) + xbar[r], Fr(47, 128))
    if variant == 'texts-only' and r in texts: return min(texts[r], Fr(47, 128))
    return Fr(47, 128)
for variant in ('text', 'texts-only', 'upper'):
    differ = []; notle = []
    for n in range(4, 102, 2):
        best = max(min(bb(n - r, variant) * c(r) for r in (n - r1 - r2, r1, r2)) for r2 in range(0, n // 3 + 1) for r1 in range(max(r2, 1), (n - r2) // 2 + 1))
        if best != c(n - 2) / 2: differ.append(n)
        if best > c(n): notle.append(n)
        if best < c(n - 2) / 2: print('  BELOW c_(n-2)/2 at', n)
    print('variant %-10s: even n in 4..100 with h*(n) != c_(n-2)/2: %s' % (variant, differ if len(differ) < 12 else 'from %d on (all of %d..%d: %s)' % (differ[0], differ[0], differ[-1], differ == list(range(differ[0], differ[-1] + 2, 2)))))
    print('                    even n in 4..100 with h*(n) > c_n:', notle)
