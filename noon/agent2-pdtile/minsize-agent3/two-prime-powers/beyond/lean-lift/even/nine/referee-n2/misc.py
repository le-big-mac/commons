# Side numbers: the examples; G3 (bad share of 3, 4, 5, 6 elements) on small moduli, every multiset containing 0.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
t0 = time.time()
def per_div(B, n):
    res = bad_by_div(np.array([B]), n); S = signs(len(B)); out = {}
    u = np.zeros_like(res[1])
    for d in res:
        u |= res[d]
        if res[d].any(): out[d] = (2*int(res[d].sum()), sorted(set(int(abs(x)) for x in S[res[d][0]].sum(axis=1))))
    return 2*int(u.sum()), out
for B, n in (([0, 0, 0, 1, 2, 3, 39, 75, 90], 105), ([0, 1, 2, 3, 39, 75, 90], 105), ([0, 1, 2, 3, 9], 15),
             ([0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155)):
    tot, out = per_div(B, n)
    print(B, 'on Z_%d:' % n, tot, 'bad signings of', 2**len(B), '; by divisor (number, |sum of signs|):', out, '; sum over divisors', sum(v[0] for v in out.values()))
BBt = {3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(3, 8)}
for m, mods in ((3, (15, 21, 27, 45, 63, 75, 105)), (4, (15, 21, 27, 45, 63, 75, 105)), (5, (15, 21, 27, 45, 63)), (6, (15, 21, 27, 45))):
    for n in mods:
        best = 0; N = 0; buf = []
        def do(buf):
            global best, N
            cts = count_bad(np.array(buf), n); best = max(best, int(cts.max())); N += len(buf)
        for tail in itertools.combinations_with_replacement(range(n), m-1):
            buf.append((0,)+tail)
            if len(buf) == 20000: do(buf); buf = []
        if buf: do(buf)
        assert Fr(best, 2**m) <= BBt[m], (m, n, best)
        print('m = %d, Z_%d: %d multisets containing 0, largest number of bad signings %d of %d (BB = %s)' % (m, n, N, best, 2**m, BBt[m]), flush=True)
print(round(time.time()-t0), 's')
# The map for ten elements of part 7 (not a result): the same sums as bounds10.out describes them.
E = E3tab(9)
def T3ten(s):
    if len(s) == 1: return Fr(0)
    if s == (7, 3): return E[7]*E[3]/2
    return term2(s[0], s[1], E) if len(s) == 2 else term3(s, E)
bbx = {3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32)}
def lam10(st):
    if st is None: return Fr(0)
    sizes, R = st
    if 1 not in sizes:
        assert sizes == (2, 2, 2, 2, 2) and R == 0; return Fr(2, 1024)
    return lam(st, bbx)
s3 = [(10,)] + [(10-r, r) for r in range(1, 6)] + list(parts_exact(10, 3))
s5 = [None] + [(p, R) for R in range(0, 6) for p in parts_exact(10-R, 5)]
s7 = [None] + [(p, R) for R in range(0, 4) for p in parts_exact(10-R, 7)]
sums = [(T3ten(a)+lam10(b)+lam10(cc), a, b, cc) for a in s3 for b in s5 for cc in s7]
print('ten elements:', len(s3), 'first splits,', len(s5), 'structures of 5,', len(s7), 'of 7;', len(sums), 'triples; sum at most 40/1024:',
      sum(1 for x in sums if x[0] <= Fr(40, 1024)), '; above:', sum(1 for x in sums if x[0] > Fr(40, 1024)), '; largest sum in 1/1024:', max(x[0] for x in sums)*1024,
      '; without live level of 5 or 7 and above:', sum(1 for x in sums if x[2] is None and x[3] is None and x[0] > Fr(40, 1024)))
