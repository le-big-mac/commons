"""R10: exact pieces of a multiset with three classes (first split), from the definition, on top of lib18.bad_at.
pieces(B, n) -> dict with E, S' (II outside F_0 with unequal sums), III' = III outside F_0, N', the union, overlaps."""
import numpy as np, sys
from collections import Counter
import lib18
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split3(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, [list(range(len(B)))]
def masks(B, n):
    A = lib18.signs(len(B))
    return A, {d: lib18.bad_at(B, d, A) for d in lib18.divisors(n)}
def pieces(B, n, want_masks=False):
    m = len(B); A, mk = masks(B, n); j0, cls = split3(B, n)
    F0 = mk[1]; z = np.zeros_like(F0); N = z.copy(); II = z.copy(); III = z.copy(); ALL = z.copy(); LOW = z.copy()
    for d, a in mk.items():
        ALL |= a; v = v3(d)
        if v == 0: N |= a
        elif j0 is None or v < j0: LOW |= a
        elif v == j0: II |= a
        else: III |= a
    r = {'j0': j0, 'split': tuple(len(c) for c in cls), 'bad': 2 * int(ALL.sum()), 'out': 2 * int((ALL & ~F0).sum())}
    Np = N & ~F0; IIIp = III & ~F0
    r['N'] = 2 * int(Np.sum()); r['III'] = 2 * int(IIIp.sum())
    if len(cls) == 3:
        s = [A[:, c].sum(axis=1, dtype=np.int64) for c in cls]
        eq = (s[0] == s[1]) & (s[1] == s[2]); E = eq & ~F0; Sp = II & ~F0 & ~eq
        r['E'] = 2 * int(E.sum()); r['EinII'] = 2 * int((E & II).sum()); r['S'] = 2 * int(Sp.sum())
        r['S&N'] = 2 * int((Sp & Np).sum()); r['III&N'] = 2 * int((IIIp & Np).sum()); r['S&III'] = 2 * int((Sp & IIIp).sum())
        r['E&N'] = 2 * int((E & Np).sum()); r['E&III'] = 2 * int((E & IIIp).sum())
        r['rest'] = 2 * int(((Sp | IIIp | Np) & ~E).sum())     # what must be at most 2024 for (10,4,4)
        r['SuIIIuN'] = 2 * int((Sp | IIIp | Np).sum())
        r['III-N'] = 2 * int((IIIp & ~Np).sum()); r['S-N'] = 2 * int((Sp & ~Np).sum()); r['S-N-III'] = 2 * int((Sp & ~Np & ~IIIp).sum())
        if want_masks: r['_'] = dict(A=A, mk=mk, cls=cls, F0=F0, N=Np, III=IIIp, S=Sp, E=E, II=II)
    first = np.zeros(len(F0), dtype=np.int64)
    for d in sorted(mk): first[(first == 0) & mk[d]] = d
    r['first'] = {d: 2 * c for d, c in sorted(Counter(first[first > 0].tolist()).items())}
    return r
def cl(B, q): return tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
def show(B, n, name=''):
    r = pieces(B, n); j0, cls = split3(B, n)
    print(name, 'Z_%d' % n, sorted(B)); print('   ', {k: v for k, v in r.items() if k != 'first'}); print('    first:', r['first'])
    for q in (5, 25, 7, 49, 11, 13):
        if n % q == 0:
            print('    mod %d: B %s' % (q, cl(B, q)), ' classes:', [dict(sorted(Counter(B[i] % q for i in c).items())) for c in cls])
    for j in range(1, 6):
        if n % 3 ** j == 0: print('    mod %d: %s' % (3 ** j, [cl([B[i] for i in c], 3 ** j) for c in cls]))
    sys.stdout.flush(); return r
if __name__ == '__main__':
    named = [('referee 57558', 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
             ('T18 test_rows best (10,4,4)', 405, [21, 24, 24, 84, 84, 120, 120, 182, 182, 198, 198, 247, 247, 247, 247, 291, 317, 317]),
             ('brief 57604', 2835, [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381])]
    for name, n, B in named: show(B, n, name)
