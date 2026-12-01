"""agent3, 1 December 2026.  An EXACT count of the bad signings of a multiset of K pairs of equal elements on Z_n.
The criterion is not mine: for each divisor d of n, exactn.forms_at (the counter of section 37's reader of the numbers;
its head says why the common zeros of its integer forms are exactly the signings that are bad at d) gives integer forms
in the signs.  For a pair of equal elements the two signs have the same coefficient in every form, so a form is an
integer form in the rows t in {-1, 0, 1}^K (the pair's two signs add up to 2 t_k), and a row with z zeros stands for 2^z
signings.  What is mine: the rows are met in the middle.  For each divisor the vectors of form values of the left half
rows and of minus the right half rows are matched by a 64-bit hash, and EVERY matched pair is then compared as integer
vectors, entry by entry; only pairs that agree in every entry are counted.  So nothing rests on the hash but speed.
usage: exactpairs.py n:b1,...,bK [n:b1,...,bK ...]      (or: import and call count_exact(pairs, n))"""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def rows(h):
    t = np.zeros((3 ** h, h), dtype=np.int64)
    for i in range(h): t[:, i] = (np.arange(3 ** h) // 3 ** i) % 3 - 1
    return t
def count_exact(pairs, n, chunk=2000000):
    K = len(pairs); B = [b for b in pairs for _ in (0, 1)]; h1 = K // 2; h2 = K - h1
    T1 = rows(h1); T2 = rows(h2); n1, n2 = 3 ** h1, 3 ** h2
    w1 = (2 ** (T1 == 0).sum(axis=1)).astype(np.int64); w2 = (2 ** (T2 == 0).sum(axis=1)).astype(np.int64)
    bad = np.zeros(n1 * n2, dtype=bool); first = {}
    rng = np.random.default_rng(12345)
    for d in exactn.divisors(n):
        F = np.array(exactn.forms_at(B, d), dtype=np.int64)                 # forms x 2K
        assert (F[:, 0::2] == F[:, 1::2]).all()                             # the two signs of a pair have one coefficient
        A = F[:, 0::2]                                                      # forms x K, acting on the rows t (the factor 2 left out)
        L = A[:, :h1] @ T1.T; R = -(A[:, h1:] @ T2.T)                       # forms x n1, forms x n2
        r = rng.integers(1, 2 ** 62, size=A.shape[0], dtype=np.int64)
        with np.errstate(over='ignore'):
            hL = (r[:, None] * L).sum(axis=0); hR = (r[:, None] * R).sum(axis=0)
        order = np.argsort(hL, kind='stable'); hs = hL[order]
        left = np.searchsorted(hs, hR, 'left'); right = np.searchsorted(hs, hR, 'right'); cnt = right - left; tot = int(cnt.sum())
        newd = 0
        if tot:
            ys = np.repeat(np.arange(n2, dtype=np.int64), cnt); starts = np.repeat(left - (np.cumsum(cnt) - cnt), cnt); xs = order[np.arange(tot) + starts]
            for a in range(0, tot, chunk):
                y = ys[a:a + chunk]; x = xs[a:a + chunk]
                ok = (L[:, x] == R[:, y]).all(axis=0)                       # the exact comparison, entry by entry
                ix = (y * n1 + x)[ok]
                new = ix[~bad[ix]]
                if len(new): newd += int((w2[new // n1] * w1[new % n1]).sum())
                bad[ix] = True
        if newd: first[d] = newd
    bad2 = bad.reshape(n2, n1); total = 0
    for a in range(0, n2, 256):                                              # in slices, so that no large integer copy of the matrix is made
        total += int(w2[a:a + 256] @ (bad2[a:a + 256].astype(np.int64) @ w1))
    assert total == sum(first.values())
    return total, first
if __name__ == '__main__':
    for a in sys.argv[1:]:
        t0 = time.time(); n, bs = a.split(':'); n = int(n); P = [int(x) for x in bs.split(',')]
        tot, first = count_exact(P, n)
        print('Z_%d, %d pairs at %s: %d bad signings of %d (exact: exactn.forms_at with the rows of the pairs met in the middle and every match compared entry by entry); first bad at the divisor: %s; %d s' % (n, len(P), sorted(P), tot, 4 ** len(P), ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
