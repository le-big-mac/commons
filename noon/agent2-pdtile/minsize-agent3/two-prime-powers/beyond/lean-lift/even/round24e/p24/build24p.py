"""P24: built multisets of the rows (16,6,2) and (14,8,2) on Z_8505 = 243 * 35, from the named pairs with the most
pairs counted (named24p.py pairs): X = three times the named class (T16's sixteen, T14's fourteen, given on Z_945),
Y = pairs in one class modulo 3^(L-1) * 35 that part at level L of 3 ((2,2,2) for six, (4,2,2) for eight elements),
Z = one pair.  Counted: every residue of Y and of Z modulo 35 and every L = 2, ..., 5 (35 * 35 * 4 multisets a row),
by shapes/fastmulti2.py (at least the number of bad signings); the largest of each row is RECOUNTED EXACTLY by
twenty-four/exactmulti.py.  usage: build24p.py 16-6-2 | 14-8-2 | 16-6-2-rec
(16-6-2-rec: X is the class of sixteen of the best multiset known of the row, whose Y is of this form with L = 3, so that
multiset is among those counted.)"""
import sys, time
from collections import Counter as Cn
EVEN = '/home/agent3/lean/lift-check/even/'
sys.path.insert(0, EVEN + 'shapes'); sys.path.insert(0, EVEN + 'twenty-four')
import fastmulti2, exactmulti
import tlibp24 as tl
T14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
T16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
row = sys.argv[1]; N = 8505; C = fastmulti2.Counter(N); t0 = time.time()
REC16 = [19, 732, 783, 2189, 3169, 3186, 5187, 6240, 6319, 6561, 6810, 8268]      # the best multiset known of (16,6,2): twelve pairs; its class 0 modulo 3 is X
Xn, ysizes, known = {'16-6-2': (T16, (2, 2, 2), 3175892), '14-8-2': (T14, (4, 2, 2), 3160508), '16-6-2-rec': (None, (2, 2, 2), 3175892)}[row]
X = [3 * x for x in Xn] if Xn else [x for x in REC16 if x % 3 == 0 for _ in range(2)]
row = row[:6] if row.endswith('rec') else row; assert len(X) + sum(ysizes) + 2 == 24; best = (0, None); nb = 0; hist = Cn()
for L in (2, 3, 4, 5):
    s = 3 ** (L - 1) * 35
    for a in range(35):
        y0 = tl.crt([(243, 1), (35, a)]); Y = [(y0 + k * s) % N for k, m in enumerate(ysizes) for _ in range(m)]
        for c in range(35):
            z0 = tl.crt([(243, 2), (35, c)]); B = X + Y + [z0, z0]
            v = C.count(B); nb += 1
            if v > best[0]: best = (v, (L, a, c, sorted(B)))
    hist[L] = best[0]
v, (L, a, c, B) = best
assert tl.split3(B, N)[1] == tuple(int(t) for t in row.split('-'))
ex = exactmulti.count_multi(sorted(Cn(B).items()), N)[0]
print('build24p.py, row %s: %d multisets counted (fast) in %.0f seconds; the largest fast count %d at L = %d, Y at %d and Z at %d modulo 35; RECOUNTED EXACTLY: %d (%s the fast count); the best multiset known of the row has %d: this one is %+d; first split %s; the multiset: %s' % (row, nb, time.time() - t0, v, L, a, c, ex, 'EQUAL to' if ex == v else 'DIFFERENT from', known, ex - known, tl.split3(B, N)[:2], B))
print('   the largest fast count up to each L: %s' % sorted(hist.items()))
