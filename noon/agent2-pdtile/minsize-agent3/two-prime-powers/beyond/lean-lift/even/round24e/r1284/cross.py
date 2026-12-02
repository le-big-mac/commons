"""R1284: the two criteria against each other on a multiset of twenty-four elements given as pairs: for every divisor
d <= LIMIT of the modulus, the set of the rows (sums at the residues) that are bad at d by the integer forms of
exactn.py (pieces1284.bad_sets) and by the criterion of r1284lib.py (Phi_d divides sum eps_b x^b exactly if the product
with the polynomials x^(d/p) - 1 vanishes modulo x^d - 1), formed here on the rows in blocks.  ASSERTED: the two
sets are equal for each such d.
usage: cross.py FILE:LINE LIMIT      (the multiset: "spec" of an output line of lift25.py)"""
import sys, re, time
import numpy as np
import pieces1284 as P
import r1284lib as L

f, ln = sys.argv[1].split(':'); limit = int(sys.argv[2]); line = open(f).read().splitlines()[int(ln) - 1]
spec = re.search(r'spec (\d+):(\S+)', line); n = int(spec.group(1))
items = [(int(x.split('*')[0]), int(x.split('*')[1])) for x in spec.group(2).split(',')]
t0 = time.time(); res = P.pieces(items, n, want_sets=True); T, w, sets = res['T'], res['w'], res['sets']
N = len(T); done = []
for d in sorted(sets):
    if d > limit: continue
    bad = np.zeros(N, dtype=bool)
    for a in range(0, N, 100000):
        blk = T[a:a + 100000].astype(np.int16); C = np.zeros((len(blk), d), dtype=np.int16)
        for i, (b, mu) in enumerate(items): C[:, b % d] += blk[:, i]
        for p in L.factor(d): C = np.roll(C, d // p, axis=1) - C
        bad[a:a + 100000] = ~C.any(axis=1)
    assert (bad == sets[d]).all(), ('the two criteria differ at', d)
    done.append((d, int(w[bad].sum())))
print('Z_%d, %d residues, total %d: the sets "bad at d" by the two criteria are equal for the %d divisors d <= %d; signings bad at d: %s  [%d s]' % (
    n, len(items), res['total'], len(done), limit, ', '.join('%d: %d' % x for x in done), time.time() - t0))
