"""R1444: exact pieces of a multiset of twenty-two elements with first split (14,4,4), from the definition (lib22.bad_sets
over all 2^21 signings with first sign +; every number doubled), and the claims of my lemmas ASSERTED signing by signing:
  cover: every bad signing outside F_0 is in N'(B), II or III; E (three equal class sums, not 0) inside II, |E| = 100100;
  Lemma III14: every signing of III outside F_0 and N'(B) has sum 0 on Y and on Z and its part on C in Z(C);
               |Z(C)| <= 580, <= 570 unless C has 3-split (10,2,2); |III minus (F_0 u N')| <= 36 |Z(C)|;
  Lemma W18 (1): every signing of S' has sigma(Y) = sigma(Z) != sigma(C), (eps|C, -eps|Y) in N'(C u Y),
               (eps|C, -eps|Z) in N'(C u Z); |S'| <= W(C u Y), |S'| <= W(C u Z).
Z(C), N'(A) are computed for the sub-multisets by themselves (all their signings).
Z(C) = the signings c of C outside F_0(C) that are bad at some d = 3^v e | n, v > j_0, 3 not | e, and at no divisor of this e."""
import numpy as np
from collections import Counter
import lib22
WT = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}
def ZC(X, n, j0):
    A = lib22.full_signs(len(X)); out = np.zeros(len(A), dtype=bool)
    es = [e for e in lib22.divisors(n) if e % 3]
    cache = {g: lib22.bad_at(X, g, A) for g in es}
    for e in es:
        low = np.zeros(len(A), dtype=bool)
        for g in es:
            if e % g == 0: low |= cache[g]
        v = j0 + 1
        while n % (3 ** v * e) == 0:
            out |= lib22.bad_at(X, 3 ** v * e, A) & ~low; v += 1
    return out & (A.sum(axis=1, dtype=np.int64) != 0)
def Ostar(X, n):
    j, _ = lib22.split3(X, n); A = lib22.full_signs(len(X))
    if j is None: return np.zeros(len(A), dtype=bool)
    return lib22.bad_sub(X, [d for d in lib22.divisors(n) if d % 3 ** j == 0]) & (A.sum(axis=1, dtype=np.int64) != 0)
def Nprime(X, n):
    A = lib22.full_signs(len(X))
    return lib22.bad_sub(X, [d for d in lib22.divisors(n) if d % 3 and d > 1]) & (A.sum(axis=1, dtype=np.int64) != 0)
def Wof(X, n, ypos, Np=None):
    Np = Nprime(X, n) if Np is None else Np; A = lib22.full_signs(len(X)); idx = np.nonzero(Np)[0]
    tau = -A[idx][:, ypos].sum(axis=1, dtype=np.int64)
    return int(sum(WT[int(t)] for t in tau)), len(idx), Np
def pieces(B, n, check=True):
    m = len(B); j0, cls = lib22.split3(B, n); r = {'j0': j0, 'split': tuple(len(c) for c in cls)}
    assert r['split'] == (14, 4, 4)
    bs = lib22.bad_sets(B, n); F0 = bs[1]; z = np.zeros_like(F0); N = z.copy(); II = z.copy(); III = z.copy(); ALL = z.copy()
    for d, a in bs.items():
        ALL |= a; v = lib22.v3(d)
        if v == 0: N |= a
        elif v < j0: assert not (a & ~N).any()      # all of B in one class modulo 3^v: bad at d implies bad at d / 3^v (Lemma T); N is complete here only if the divisors come in order, so this is checked again below
        elif v == j0: II |= a
        else: III |= a
    c = lambda x: 2 * int(x.sum())
    Np = N & ~F0; IIIp = III & ~F0
    r.update(bad=c(ALL), out=c(ALL & ~F0), N=c(Np), III=c(IIIp))
    assert not (ALL & ~F0 & ~Np & ~II & ~III).any(), ('cover', B, n)
    A = lib22.half_signs(m); C, Y, Z = cls
    s = [A[:, cl].sum(axis=1, dtype=np.int64) for cl in cls]
    eq = (s[0] == s[1]) & (s[1] == s[2]); E = eq & ~F0; Sp = II & ~F0 & ~eq; W3 = IIIp & ~Np
    r.update(E=c(E), S=c(Sp)); r['III-N'] = c(W3); r['S-N'] = c(Sp & ~Np); r['SuN'] = c(Sp | Np)
    r['pieces_disjoint'] = (c(E) + c(Sp & ~Np) + c(W3 & ~Sp) + c(Np) == r['out'])
    assert not (E & ~II).any() and r['E'] == 100100, ('E', B, n)
    assert not (ALL & ~F0 & ~E & ~Sp & ~W3 & ~Np).any(), ('cover of Theorem R', B, n)
    XC = [B[i] for i in C]; Zc = ZC(XC, n, j0); r['ZC'] = int(Zc.sum()); jc, cc = lib22.split3(XC, n)
    r['splitC'] = tuple(len(t) for t in cc); r['Ostar'] = int(Ostar(XC, n).sum())
    AY = [B[i] for i in C + Y]; AZ = [B[i] for i in C + Z]
    wY, nY, NpY = Wof(AY, n, list(range(14, 18))); wZ, nZ, NpZ = Wof(AZ, n, list(range(14, 18)))
    r.update(WY=wY, WZ=wZ, NAY=nY, NAZ=nZ)
    if check:
        i3 = np.nonzero(W3)[0]
        if len(i3):
            R = A[i3]; assert Zc[lib22.code(R, C)].all(), ('III14: part on C not in Z(C)', B, n)
            assert (s[1][i3] == 0).all() and (s[2][i3] == 0).all(), ('III14: sums', B, n)
        assert r['III-N'] <= 36 * r['ZC'], ('III14 count', B, n)
        assert r['ZC'] <= (580 if r['splitC'] == (10, 2, 2) else 570), ('Z14', B, n, r['ZC'], r['splitC'])
        isp = np.nonzero(Sp)[0]
        if len(isp):
            R = A[isp]
            assert (s[1][isp] == s[2][isp]).all() and (s[1][isp] != s[0][isp]).all(), ('W(1) sums', B, n)
            cy = lib22.code(np.concatenate([R[:, C], -R[:, Y]], axis=1), list(range(18)))
            cz = lib22.code(np.concatenate([R[:, C], -R[:, Z]], axis=1), list(range(18)))
            assert NpY[cy].all() and NpZ[cz].all(), ('W(1) eta', B, n)
        assert r['S'] <= wY and r['S'] <= wZ, ('W(1) count', B, n, r['S'], wY, wZ)
    g = lib22.group5(B, n); r['five'] = g[1] if g else None
    if g:
        order = sorted(g[2], key=lambda c: -g[2][c]); q = 5 ** g[0]
        r['y'] = tuple(sum(1 for i in Y if B[i] % q == c) for c in order); r['z'] = tuple(sum(1 for i in Z if B[i] % q == c) for c in order)
        p5 = [d for d in lib22.divisors(n) if d > 1 and set(p for p, _ in lib22.ppfac(d)) == {5}]
        for key, X in (('P5Y', AY), ('P5Z', AZ)):
            r[key] = int((lib22.bad_sub(X, p5) & (lib22.full_signs(18).sum(axis=1, dtype=np.int64) != 0)).sum())
    r['vecY'] = tuple(sorted(Counter(B[i] % 5 ** g[0] for i in Y).values(), reverse=True)) if g else None
    first = np.zeros(len(F0), dtype=np.int64)
    for d in sorted(bs): first[(first == 0) & bs[d]] = d
    r['first'] = {d: 2 * k for d, k in sorted(Counter(first[first > 0].tolist()).items())}
    return r
HEAVY = {(6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234, (8, 8, 2, 2, 2): 6786,
         (10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}
def assert_row(r, B, n):
    """the numbers of Lemma W18 (2), Lemma S64 and Theorem R1444, and (not mine) N22's numbers for N'(B)"""
    assert r['WY'] <= 2400 and r['WZ'] <= 2400 and r['S'] <= 2400, ('W18 (2)', B, n, r['WY'], r['WZ'])
    cap = HEAVY.get(r['five'], 7998); assert r['N'] <= cap, ('N22', B, n, r['N'], r['five'])
    if r['five'] == (6, 4, 4, 4, 4):
        assert r['S'] <= 1728, ('S64', B, n, r['S'])
        kind = lambda v: v[0] == 4 or (v[0] == 2 and sorted(v[1:]) == [0, 0, 0, 2]) or (v[0] == 0 and sorted(v[1:]) == [0, 0, 2, 2])
        ky, kz = kind(r['y']), kind(r['z'])          # A = C u Y = B minus Z has the vector (6,4,4,4,4) - z
        assert (r['P5Y'] in (512, 480)) if kz else r['P5Y'] == 0, ('S64 levels', B, n, r['z'], r['P5Y'])
        assert (r['P5Z'] in (512, 480)) if ky else r['P5Z'] == 0, ('S64 levels', B, n, r['y'], r['P5Z'])
        if ky and kz: assert r['S'] <= 1408, ('S64 both', B, n, r['S'])
        r['s64'] = 'both' if ky and kz else 'not both'
    assert r['SuN'] <= r['S'] + r['N'] <= (9934 if r['five'] == (6, 4, 4, 4, 4) else cap + 2400), ('trade', B, n)
    assert r['out'] <= 100100 + 20880 + (9934 if r['five'] == (6, 4, 4, 4, 4) else cap + 2400) <= 131378, ('row', B, n, r['out'])
def show(B, n, name=''):
    r = pieces(B, n); assert_row(r, B, n)
    print(name, 'Z_%d' % n, sorted(B)); print('   ', {k: v for k, v in r.items() if k != 'first'}); print('    first:', r['first'])
    j0, cls = lib22.split3(B, n)
    for q in (5, 25, 7, 49, 11, 13):
        if n % q == 0: print('    mod %d: B %s' % (q, lib22.classes(B, q)), ' classes:', [dict(sorted(Counter(B[i] % q for i in c).items())) for c in cls])
    for j in range(1, 7):
        if n % 3 ** j == 0: print('    mod %d: %s' % (3 ** j, [lib22.classes([B[i] for i in c], 3 ** j) for c in cls]))
    import sys; sys.stdout.flush(); return r
if __name__ == '__main__':
    import sys
    named = [('planner best (14,4,4), 835916', 8505, [15, 873, 2967, 3873, 5701, 5701, 6279, 6549, 7512, 8291, 8291]),
             ('planner (14,4,4), 835628', 8505, [1206, 1953, 4779, 6387, 6429, 6483, 8196, 8320, 8320, 8390, 8390])]
    for a in sys.argv[1:]:
        nn, bs_ = a.split(':'); named.append(('given', int(nn), [int(x) for x in bs_.split(',')]))
    for name, n, P in named: show(sorted(P + P), n, name)
