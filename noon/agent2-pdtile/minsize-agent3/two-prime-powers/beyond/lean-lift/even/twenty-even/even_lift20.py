"""agent3, 30 November 2026.  Twenty elements on even moduli.  The FAMILY of multisets with 219190 bad signings on Z_2835
that is on disk: the placements of twenty/place20.py (the ten pairs of the search's twenty on Z_405 dealt to the classes
modulo 7 with sizes (4,4,4,2,2,2,2)); 210 of the 3150 placements have 219190.  Can one of them be lifted to Z_5670 with
twice as many?  On Z_(2n'), n' odd, a signing is bad exactly if it or its twist by the parities of the elements is bad
modulo n' (section 33 of the note), so a lift by a parity pattern has twice the odd count less the overlap of the bad set
with its twist by that pattern.
Here, for each placement: the bad set modulo 2835 EXACTLY (a multiset of ten pairs: the signed sum runs over
t in {-1,0,1}^10; integer reduction modulo the cyclotomic polynomial at every divisor, nine/mine/eng.py's redmat);
its indicator on all 2^20 signings; the overlap for ALL 2^20 parity patterns at once (the autocorrelation of the
indicator on the group of sign changes, exactly in integers by two Walsh-Hadamard transforms, as in
eighteen-even/even_lift18.py); the least overlap and how many patterns have it.
usage: even_lift20.py family            (all 3150 placements; those with 219190 are reported one by one)
       even_lift20.py lift LABELS      (LABELS = ten class numbers 0..6, e.g. 0,1,1,2,...: the lift by a best pattern
                                        counted from the definition on Z_5670, every divisor, all signings, in slices)"""
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
import numpy as np
from eng import redmat, divisors
BASE = [7, 76, 203, 250, 258, 289, 292, 325, 334, 346]; L0, L = 405, 2835; K = 10
T = np.array(list(itertools.product((-1, 0, 1), repeat=K)), dtype=np.int64)       # 59049 rows; row index = base-3 number of (t+1)
WT = (2 ** (T == 0).sum(axis=1)).astype(np.int64); assert int(WT.sum()) == 1 << 20
RED = {d: redmat(d) for d in divisors(L)}
def bad_rows(B, ds):
    out = np.zeros(len(T), dtype=bool)
    for d in ds:
        M = np.array([RED[d][b % d] for b in B], dtype=np.int64); out |= ~np.any(T @ M, axis=1)
    return out
def crt(b, c): return next(x for x in range(b, L, L0) if x % 7 == c)
# signing x (20 bits; bit i = 1 means the sign -1 on element i; elements 2k and 2k+1 are pair k) -> row of T
X = np.arange(1 << 20, dtype=np.int64); ROW = np.zeros(1 << 20, dtype=np.int64)
for k in range(K):
    e0 = 1 - 2 * ((X >> (2 * k)) & 1); e1 = 1 - 2 * ((X >> (2 * k + 1)) & 1); tk = (e0 + e1) // 2      # -1, 0, 1
    ROW = ROW * 3 + (tk + 1)        # pair 0 is the most significant digit, as in itertools.product
def wht(a):
    a = a.copy(); n = a.size; h = 1
    while h < n:
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def overlaps(badrow):
    f = badrow[ROW].astype(np.int64); F = wht(f); A = wht(F * F); assert not np.any(A % (1 << 20)); return f, A >> 20
def partitions(n, maxblocks):
    def rec(i, lab, used):
        if i == n: yield tuple(lab); return
        for c in range(min(used + 1, maxblocks)):
            lab.append(c); yield from rec(i + 1, lab, max(used, c + 1)); lab.pop()
    yield from rec(0, [], 0)
FIX = bad_rows(BASE, [d for d in divisors(L) if d % 7]); assert int(WT[FIX].sum()) == 219030, int(WT[FIX].sum())
D7 = [d for d in divisors(L) if d % 7 == 0]
# the divisors with 7, all at once and in single precision (exact: every entry of a product is an integer far below 2^24):
# one product of the 59049 rows with the reduction matrices of the ten divisors side by side
T32 = T.astype(np.float32); OFF = [0]
for d in D7: OFF.append(OFF[-1] + len(RED[d][0]))
MAXABS = max(int(np.abs(np.array(RED[d])).max()) for d in D7); assert K * MAXABS < (1 << 20), MAXABS
def bad_rows7(B):
    M = np.concatenate([np.array([RED[d][b % d] for b in B], dtype=np.float32) for d in D7], axis=1); P = T32 @ M
    out = np.zeros(len(T), dtype=bool)
    for a, b in zip(OFF, OFF[1:]): out |= ~np.any(P[:, a:b], axis=1)
    return out
_B0 = [crt(b, c) for b, c in zip(BASE, (0, 0, 1, 1, 2, 2, 3, 4, 5, 6))]; assert np.array_equal(bad_rows7(_B0), bad_rows(_B0, D7)), 'the single-precision product differs from the integer one'
if sys.argv[1] == 'family':
    t0 = time.time(); n = 0; hist = {}; least = {}
    for lab in partitions(K, 7):
        if tuple(sorted((2 * lab.count(c) for c in set(lab)), reverse=True)) != (4, 4, 4, 2, 2, 2, 2): continue
        B = [crt(b, c) for b, c in zip(BASE, lab)]; bad = FIX | bad_rows7(B); tot = int(WT[bad].sum()); n += 1
        hist[tot] = hist.get(tot, 0) + 1
        if tot != 219190: continue
        f, A = overlaps(bad); assert int(f.sum()) == tot and int(A[0]) == tot and int(A[(1 << 20) - 1]) == tot
        m = int(A.min()); k = int((A == m).sum()); p = int(np.argmin(A)); least[m] = least.get(m, 0) + 1
        print('placement %s: %d on Z_2835: pairs at %s; least overlap %d (for %d patterns; one: %s); best lift would have %d' % (','.join(map(str, lab)), tot, sorted(B), m, k, format(p, '020b'), 2 * tot - m), flush=True)
    print('placements of the kind (4,4,4,2,2,2,2): %d; by count: %s; %d s' % (n, sorted(hist.items(), reverse=True), time.time() - t0))
    print('RESULT: of the %d placements with 219190, by least overlap over all 1048576 parity patterns: %s' % (sum(least.values()), sorted(least.items())))
else:
    lab = tuple(int(x) for x in sys.argv[2].split(',')); B = [crt(b, c) for b, c in zip(BASE, lab)]
    bad = FIX | bad_rows(B, D7); f, A = overlaps(bad); tot = int(f.sum()); m = int(A.min()); p = int(np.argmin(A))
    el = [b for b in B for _ in (0, 1)]          # element 2k, 2k+1 = pair k
    lift = [b if ((b % 2) == ((p >> i) & 1)) else b + L for i, b in enumerate(el)]; assert all(x % L == b and x % 2 == ((p >> i) & 1) for i, (x, b) in enumerate(zip(lift, el)))
    print('placement %s: %d on Z_2835; least overlap %d; pattern %s; the lift on Z_%d: %s' % (sys.argv[2], tot, m, format(p, '020b'), 2 * L, sorted(lift)), flush=True)
    # from the definition on the even modulus: every divisor of 5670, all 2^20 signings, in slices
    n2 = 2 * L; S = (1 - 2 * ((X[:, None] >> np.arange(20)[None, :]) & 1)).astype(np.int64); badx = np.zeros(1 << 20, dtype=bool); by = {}
    for d in divisors(n2):
        R = redmat(d); M = np.array([R[b % d] for b in lift], dtype=np.int64); bd = np.zeros(1 << 20, dtype=bool)
        for i in range(0, 1 << 20, 16384): bd[i:i + 16384] = ~np.any(S[i:i + 16384] @ M, axis=1)
        new = bd & ~badx; by[d] = int(new.sum()); badx |= bd
    print('COUNTED FROM THE DEFINITION on Z_%d: %d bad signings of %d (twice %d less %d = %d); new at each divisor in increasing order: %s' % (n2, int(badx.sum()), 1 << 20, tot, m, 2 * tot - m, {d: c for d, c in by.items() if c}))
    assert int(badx.sum()) == 2 * tot - m
