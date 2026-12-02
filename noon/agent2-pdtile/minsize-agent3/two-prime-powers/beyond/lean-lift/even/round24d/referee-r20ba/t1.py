"""first test: the counter against floating point on small multisets; Li, Lh; U22's referee's multiset on Z_1785."""
import sys, time
import numpy as np
import refcount as rc, refframe as rf

t0 = time.time()
# counter against floating point
rng = np.random.default_rng(7)
cases = 0
for n in (15, 21, 45, 63, 105, 135, 225, 315, 525, 1155):
    for m in (6, 9, 12, 13):
        for rep in range(2):
            L = [int(x) for x in rng.integers(0, n, size=m)]
            if rep == 1:   # structured: many coincidences
                base = [int(x) for x in rng.integers(0, n, size=4)]
                L = [(base[k % 4] + (n // 3) * int(rng.integers(0, 3)) + (n // 5 if n % 5 == 0 else 0) * int(rng.integers(0, 5))) % n for k in range(m)]
            for d in rc.divisors(n):
                a = rc.bad_set(L, d)
                b = rc.float_check(L, n, d)
                assert len(a) == len(b) and (a == b).all(), (n, L, d)
                cases += 1
print('counter against floating point: %d (multiset, divisor) cases agree; %.0f s' % (cases, time.time() - t0))

for u in ((5, 5, 4, 4, 4), (6, 5, 4, 4, 3), (6, 6, 4, 3, 3), (5, 3, 4, 4, 4), (6, 3, 3, 4, 4), (5, 5, 4, 4, 2), (6, 5, 5, 2, 2), (7, 5, 4, 2, 2), (7, 7, 2, 2, 2), (6, 6, 6, 1, 1)):
    print('Li, Lh', u, rf.Li_Lh(u))
print('five equal sums, not 0:', {u: int(rf.pure_count(u)) for u in ((6, 6, 4, 4, 4), (6, 6, 4, 4, 2), (6, 4, 4, 4, 4))})
Q = sum(rf.Cnt(6, w) * rf.Cnt(4, w) ** 3 * rf.Cnt(2, w + tau) for w in range(-6, 7) if w != 0 for tau in (-2, 2))
print('Q (beta) =', Q, '; 2*C(20,11) =', 2 * __import__('math').comb(20, 11))

# U22's referee's multiset on Z_1785
B = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49, 1715, 1394]
t1 = time.time()
r = rf.analyse(B[:20], B[20:22], B[22:], 1785)
print('Z_1785 (U22 referee):', rf.line(r), '; B mod 5 sizes', sorted((len(v) for v in rf.classes5(B, 5).values()), reverse=True), '; %.0f s' % (time.time() - t1))
print('nvals eta on S:', r['_']['sets']['A']['nvals'], 'twice', r['twiceA'], '; eta\' twice', r['twiceAp'])
print('ALL ASSERTIONS HELD; %.0f s' % (time.time() - t0))
