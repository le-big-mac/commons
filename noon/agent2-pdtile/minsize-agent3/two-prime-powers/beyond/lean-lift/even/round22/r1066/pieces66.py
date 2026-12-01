"""R1066: the pieces of a multiset of twenty-two elements with three classes modulo its split level:
E (three equal sums, not 0), S' (the rest of II outside F_0), III outside F_0, III outside F_0 and N', N'.
usage: pieces66.py n:b1,...,b11 (pairs: each twice) | n:=b1,...,b22"""
import sys, time
import numpy as np
from lib66 import *

def pieces(n, B, verbose=True):
    m = len(B); t0 = time.time()
    j0, cls = split(B, n)
    S = exactn.Signings(m); N = 1 << m
    F0 = np.zeros(N, bool); Np = np.zeros(N, bool); II = np.zeros(N, bool); III = np.zeros(N, bool); low = np.zeros(N, bool)
    for d in divisors(n):
        idx = S.bad_at(B, d)
        if d == 1: F0[idx] = True
        if d % 3: Np[idx] = True
        elif v3(d) == j0: II[idx] = True
        elif v3(d) > j0: III[idx] = True
        else: low[idx] = True
    bad = Np | II | III | low
    Np &= ~F0
    assert not (low & ~F0 & ~Np).any()      # bad at 3^v e with v below the split level: bad at e
    sg = [sums(m, c) for c in cls]
    res = {'n': n, 'B': B, 'j0': j0, 'split': tuple(len(c) for c in cls), 'bad': int(bad.sum()), 'F0': int(F0.sum()), 'Np': int(Np.sum())}
    if len(cls) == 3:
        sx, sy, sz = sg
        eq = (sx == sy) & (sy == sz)
        E = eq & (sx != 0)
        assert not (E & ~II).any()
        Sp = II & ~F0 & ~eq
        res['E'] = int(E.sum()); res['Sp'] = int(Sp.sum())
        res['SX'] = int((Sp & (sy == sz)).sum()); res['SY'] = int((Sp & (sx == sz)).sum()); res['SZ'] = int((Sp & (sx == sy)).sum())
        res['D'] = res['Sp'] - res['SX'] - res['SY'] - res['SZ']
        res['Sp_out'] = int((Sp & ~Np).sum())
        res['III'] = int((III & ~F0).sum()); res['IIIo'] = int((III & ~F0 & ~Np).sum())
        res['IIIonly'] = int((III & ~F0 & ~Np & ~II).sum())
        res['union'] = int(((E | Sp | III | Np) & ~F0).sum())
        assert res['union'] == res['bad'] - res['F0']
    if verbose:
        print('Z_%d %s' % (n, B))
        print('   classes mod 5: %s   mod 7: %s   mod 11: %s' % tuple(sorted([list(b % q for b in B).count(r) for r in range(q)], reverse=True) if n % q == 0 else '-' for q in (5, 7, 11)))
        print('   ' + ', '.join('%s %s' % kv for kv in res.items() if kv[0] not in ('n', 'B')) + '   (%.0f s)' % (time.time() - t0), flush=True)
    return res

if __name__ == '__main__':
    for a in sys.argv[1:]:
        n, bs = a.split(':')
        B = [int(x) for x in bs[1:].split(',')] if bs.startswith('=') else sorted(int(x) for x in bs.split(',') for _ in (0, 1))
        pieces(int(n), B)
