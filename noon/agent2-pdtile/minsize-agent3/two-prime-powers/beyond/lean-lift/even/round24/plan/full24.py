"""Plan for twenty-four elements: exact count and pieces (T, S', S, W, N') of a multiset of single elements, over all
2^m signings, by exactn.Signings.bad_at (the counter of section 37's reader of the numbers: integer forms, exact).
usage: import full24; full24.analyse(n, B, label)"""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
import lib24

def sigma_bits(m, idxs):
    s = np.zeros(1 << m, dtype=np.int8)
    ar = np.arange(1 << m, dtype=np.int32)
    for i in idxs:
        s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s

def analyse(n, B, label='', show=True):
    m = len(B); t0 = time.time(); N = 1 << m
    S = exactn.Signings(m)
    j0 = 1
    while len(set(x % 3 ** j0 for x in B)) == 1: j0 += 1
    cls = {}
    for i, x in enumerate(B): cls.setdefault(x % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -len(v))
    bad = np.zeros(N, dtype=bool); F0 = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    first = {}; per = {}
    for d in exactn.divisors(n):
        idx = S.bad_at(B, d)
        if len(idx) == 0: continue
        new = int((~bad[idx]).sum())
        if new: first[d] = new
        bad[idx] = True
        if d == 1: F0[idx] = True
        if d % 3: Np[idx] = True
        elif lib24.v3(d) == j0: II[idx] = True
        elif lib24.v3(d) > j0: III[idx] = True
        per[d] = len(idx)
    Np &= ~F0
    sg = [sigma_bits(m, p) for p in parts]
    eq = np.ones(N, dtype=bool)
    for s in sg[1:]: eq &= (s == sg[0])
    T = II & ~F0 & eq; Sp = II & ~F0 & ~eq; Sset = Sp & ~Np; W = III & ~F0 & ~Np
    res = dict(total=int(bad.sum()), F0=int(F0.sum()), T=int(T.sum()), Sp=int(Sp.sum()), S=int(Sset.sum()), W=int(W.sum()), Np=int(Np.sum()),
               IIIF=int((III & ~F0).sum()), TW=int((T & W).sum()), SW=int((Sset & W).sum()), first=first, split=[len(p) for p in parts])
    if show:
        print('%sZ_%d, %d elements %s' % (label, n, m, sorted(B)))
        for line in lib24.tree3(B, n): print('   3-tree: ' + line)
        for q in (5, 25, 7, 49, 11, 13):
            if n % q == 0: print('   classes modulo %d: %s' % (q, lib24.classes(B, q)))
        print('   bad signings: %d of %d; first bad at: %s' % (res['total'], N, ', '.join('%d: %d' % kv for kv in sorted(first.items()))))
        print('   3-split %s; |T| = %d, |S\'| = %d, |S| = %d, |III minus F_0| = %d, |W| = %d (overlap with T: %d, with S: %d), |N\'| = %d; T + S + W + N\' = %d; Bad minus F_0 = %d' % (
            res['split'], res['T'], res['Sp'], res['S'], res['IIIF'], res['W'], res['TW'], res['SW'], res['Np'], res['T'] + res['S'] + res['W'] + res['Np'], res['total'] - res['F0']))
        print('   %d s' % (time.time() - t0), flush=True)
    return res

def crt(res, mods):
    x, M = 0, 1
    for r, q in zip(res, mods):
        # solve x' = x (mod M), x' = r (mod q)
        k = ((r - x) * pow(M, -1, q)) % q
        x += M * k; M *= q
    return x
