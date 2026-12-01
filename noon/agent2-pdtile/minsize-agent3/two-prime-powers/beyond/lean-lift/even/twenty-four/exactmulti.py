"""agent3, 1 December 2026.  An EXACT count of the bad signings of a multiset on Z_n given as residues with
multiplicities, as exactpairs.py does it for pairs: the integer forms of exactn.forms_at (the counter of section 37's
reader of the numbers), read on the SUMS of the signs at each residue (a residue with mu elements has the sum
t = -mu, -mu+2, ..., mu, in C(mu, (mu+t)/2) ways), the residues met in the middle, the two halves matched by a hash and
every match compared entry by entry.  That a residue with many elements can be one variable with weights is the way of
section 42's reader of the numbers (its cyc_count.py); the program is mine.
usage: exactmulti.py n:b1*mu1,b2*mu2,...      (or: import and call count_multi([(b, mu), ...], n))"""
import os, sys, time
from math import comb
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def table(mus):
    """all rows of sums for residues with the multiplicities mus, and the weight of each row"""
    T = np.zeros((1, 0), dtype=np.int64); w = np.ones(1, dtype=np.int64)
    for mu in mus:
        vals = np.arange(-mu, mu + 1, 2, dtype=np.int64); wt = np.array([comb(mu, (mu + int(t)) // 2) for t in vals], dtype=object)
        T = np.concatenate([np.repeat(T, len(vals), axis=0), np.tile(vals, len(T))[:, None]], axis=1)
        w = np.repeat(w.astype(object), len(vals)) * np.tile(wt, len(w))
    return T, w
def count_multi(items, n, chunk=2000000):
    items = sorted(items, key=lambda x: -x[1]); B = [b for b, mu in items for _ in range(mu)]; K = len(items)
    # the residues with many elements go to the right half, which may be the larger one
    order = list(range(K)); h1 = K // 2; left = order[K - h1:]; right = order[:K - h1]
    T1, w1 = table([items[i][1] for i in left]); T2, w2 = table([items[i][1] for i in right]); n1, n2 = len(T1), len(T2)
    first_index = {}; pos = 0
    for i, (b, mu) in enumerate(items): first_index[i] = pos; pos += mu
    bad = np.zeros((n2, n1), dtype=bool); first = {}
    rng = np.random.default_rng(12345)
    for d in exactn.divisors(n):
        F = np.array(exactn.forms_at(B, d), dtype=np.int64)
        for i, (b, mu) in enumerate(items):
            a = first_index[i]; assert (F[:, a:a + mu] == F[:, a:a + 1]).all()      # equal elements have one coefficient in every form
        A = F[:, [first_index[i] for i in range(K)]]
        L = A[:, left] @ T1.T; R = -(A[:, right] @ T2.T)
        r = rng.integers(1, 2 ** 62, size=A.shape[0], dtype=np.int64)
        with np.errstate(over='ignore'):
            hL = (r[:, None] * L).sum(axis=0); hR = (r[:, None] * R).sum(axis=0)
        o = np.argsort(hL, kind='stable'); hs = hL[o]
        lo = np.searchsorted(hs, hR, 'left'); hi = np.searchsorted(hs, hR, 'right'); cnt = hi - lo
        newd = 0; csum = np.cumsum(cnt); a0 = 0
        while a0 < n2:                                       # the right rows in blocks, so that the lists of matches stay small
            a1 = a0 + 1
            while a1 < n2 and csum[a1 - 1] - (csum[a0 - 1] if a0 else 0) < chunk: a1 += 1
            c = cnt[a0:a1]; tot = int(c.sum())
            if tot:
                ys = np.repeat(np.arange(a0, a1, dtype=np.int64), c); st = np.repeat(lo[a0:a1] - (np.cumsum(c) - c), c); xs = o[np.arange(tot) + st]
                ok = (L[:, xs] == R[:, ys]).all(axis=0); ys = ys[ok]; xs = xs[ok]
                fresh = ~bad[ys, xs]
                if fresh.any():
                    yy, xx = ys[fresh], xs[fresh]; key = np.unique(yy * n1 + xx)
                    newd += int(sum(int(w2[k // n1]) * int(w1[k % n1]) for k in key)) if len(key) < 200000 else int((w2[key // n1] * w1[key % n1]).sum())
                bad[ys, xs] = True
            a0 = a1
        if newd: first[d] = newd
    total = sum(first.values())
    return total, first
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        t0 = time.time(); n, bs = arg.split(':'); n = int(n); items = [(int(x.split('*')[0]), int(x.split('*')[1]) if '*' in x else 2) for x in bs.split(',')]
        tot, first = count_multi(items, n); m = sum(mu for b, mu in items)
        print('Z_%d, %d elements: %d bad signings of 2^%d (exact); first bad at the divisor: %s; %d s' % (n, m, tot, m, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
