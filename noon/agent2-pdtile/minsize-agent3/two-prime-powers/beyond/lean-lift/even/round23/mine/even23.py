"""agent3, 30 November 2026.  The twenty-three elements of the round's lower end (mine/m23.args, on Z_111546435), counted
exactly by the counter that the reader of section 37's numbers wrote (exactn.count: every signing, every divisor, integer
arithmetic only), on Z_111546435 and reduced modulo 4849845; then, for each, the overlap of the exact bad set with its
twist by every parity pattern (a Walsh transform of the indicator, squared, transformed back): on a modulus 2n', n' odd, a
signing is bad exactly if it or its twist by the parities of the elements is bad modulo n' (section 33), so a lift of the
multiset to Z_2n' has twice the count less that overlap.  Prints the least overlap over the patterns that are not constant
and the count of the best lift of THIS multiset.  It says nothing about other multisets.
usage: even23.py"""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
n0, want, bs = open('/home/agent3/lean/lift-check/even/round23/mine/m23.args').read().split(); n0 = int(n0); want = int(want)
B0 = [int(x) for x in bs.split(',')]; M = len(B0); assert M == 23 and n0 == 111546435; N = 1 << M
def fwht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < a.size:
        v = a.reshape(-1, 2 * h); x = v[:, :h].copy(); y = v[:, h:].copy(); v[:, :h] = x + y; v[:, h:] = x - y; h *= 2
    return a
pat = lambda k: ''.join('-' if k >> i & 1 else '+' for i in range(M))
for n in (n0, n0 // 23):
    t0 = time.time(); B = [b % n for b in B0]
    cnt, first, bad = exactn.count(B, n)
    print('Z_%d: %d bad signings of %d (exact, by exactn.count); first bad at the divisor: %s; %d s' % (n, cnt, N, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
    assert cnt == want, cnt
    F = fwht(np.asarray(bad)); A = fwht(F * F); assert not (A % N).any(); A //= N
    assert A[0] == cnt == A[N - 1]
    inner = A[1:N - 1]; m = int(inner.min()); where = np.flatnonzero(inner == m) + 1
    print('   least overlap of the exact bad set with its twist over the %d patterns that are not constant: %d, at %d patterns (the first four: %s); the best lift of this multiset to Z_%d has %d bad signings; twice the count is %d; %d s'
          % (N - 2, m, len(where), ' '.join(pat(int(k)) for k in where[:4]), 2 * n, 2 * cnt - m, 2 * cnt, time.time() - t0), flush=True)
    vals, counts = np.unique(inner, return_counts=True)
    print('   the five least overlaps (overlap: patterns): %s' % ', '.join('%d: %d' % (int(v), int(c)) for v, c in list(zip(vals, counts))[:5]), flush=True)
