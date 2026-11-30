"""R1244: exact pieces of a multiset of twenty elements with three classes at its first split, from the definition
(fast20.bad_sets over all 2^19 signings with first sign +; every number is doubled).
pieces(B, n) -> dict; with check=True the claims of my lemmas are ASSERTED signing by signing:
  (R0) every bad signing outside F_0 is in N', II or III;  E inside II, |E| = 26334 for (12,4,4);
  Lemma III12: every signing of III outside F_0 and N' has its part on C in O*(C) and sum 0 on Y and on Z;
  Lemma W20 (1): every signing of S' has sigma(Y) = sigma(Z) != sigma(C), (eps|C, -eps|Y) in N'(C u Y), (eps|C, -eps|Z) in N'(C u Z);
  |S'| <= W(C u Y), |S'| <= W(C u Z).
O*(C), N'(A) are computed for the sub-multisets by themselves (all their signings)."""
import sys
import numpy as np
from collections import Counter
import fast20, lib20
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
_F = {}
def full_signs(m):
    """all 2^m signings as a matrix of +-1; row index = code, bit k set <=> sign of element k is -"""
    if m not in _F:
        idx = np.arange(1 << m, dtype=np.int64)
        _F[m] = (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int8)
    return _F[m]
def bad_sub(X, n, divs):
    """boolean vector over ALL signings of the multiset X (code as in full_signs): bad at some d of divs"""
    A = full_signs(len(X)); out = np.zeros(len(A), dtype=bool)
    for d in divs: out |= lib20.bad_at(X, d, A)
    return out
def Ostar(X, n):
    """O*(X): outside F_0(X), bad at some d | n with 3^j | d, j the split level of X (empty if X has none)"""
    j, _ = split3(X, n); A = full_signs(len(X))
    if j is None: return np.zeros(len(A), dtype=bool)
    return bad_sub(X, n, [d for d in lib20.divisors(n) if d % 3 ** j == 0]) & (A.sum(axis=1, dtype=np.int64) != 0)
def Nprime(X, n):
    A = full_signs(len(X))
    return bad_sub(X, n, [d for d in lib20.divisors(n) if d % 3 and d > 1]) & (A.sum(axis=1, dtype=np.int64) != 0)
WT = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}
def Wof(X, n, ypos):
    """W(A) = sum over eta in N'(A) of w(tau(eta)), tau = -(sum of eta on the positions ypos); also |N'(A)|"""
    Np = Nprime(X, n); A = full_signs(len(X)); idx = np.nonzero(Np)[0]
    tau = -A[idx][:, ypos].sum(axis=1, dtype=np.int64)
    return int(sum(WT[int(t)] for t in tau)), len(idx), Np
def code(Arows, cols):
    """codes (as in full_signs) of the restrictions of the rows to the columns cols"""
    return (((1 - Arows[:, cols]) // 2).astype(np.int64) << np.arange(len(cols))[None, :]).sum(axis=1)
def pieces(B, n, check=True, want=False):
    m = len(B); j0, cls = split3(B, n); r = {'j0': j0, 'split': tuple(len(c) for c in cls)}
    bs = fast20.bad_sets(B, n); F0 = bs[1]; z = np.zeros_like(F0); N = z.copy(); II = z.copy(); III = z.copy(); ALL = z.copy(); LOW = z.copy()
    for d, a in bs.items():
        ALL |= a; v = v3(d)
        if v == 0: N |= a
        elif j0 is None or v < j0: LOW |= a
        elif v == j0: II |= a
        else: III |= a
    c = lambda x: 2 * int(x.sum())
    Np = N & ~F0; IIIp = III & ~F0
    r.update(bad=c(ALL), out=c(ALL & ~F0), N=c(Np), III=c(IIIp))
    if check: assert not (ALL & ~F0 & ~Np & ~II & ~III).any(), ('R0', B, n)
    if len(cls) == 3:
        A = fast20.signsf(m).astype(np.int8)
        s = [A[:, cl].sum(axis=1, dtype=np.int64) for cl in cls]
        eq = (s[0] == s[1]) & (s[1] == s[2]); E = eq & ~F0; Sp = II & ~F0 & ~eq
        r.update(E=c(E), S=c(Sp)); r['III-N'] = c(IIIp & ~Np); r['S-N'] = c(Sp & ~Np); r['SuN'] = c(Sp | Np)
        r['S&III'] = c(Sp & IIIp); r['S&III-N'] = c(Sp & IIIp & ~Np)
        r['rest'] = c((Sp | IIIp | Np) & ~E)
        if check: assert not (E & ~II).any(), ('E in II', B, n)
        C, Y, Z = cls
        if r['split'] == (12, 4, 4):
            XC = [B[i] for i in C]; Os = Ostar(XC, n); r['Ostar'] = int(Os.sum()); r['splitC'] = split3(XC, n)
            r['splitC'] = (r['splitC'][0], tuple(len(t) for t in r['splitC'][1]))
            AY = [B[i] for i in C + Y]; AZ = [B[i] for i in C + Z]
            wY, nY, NpY = Wof(AY, n, list(range(12, 16))); wZ, nZ, NpZ = Wof(AZ, n, list(range(12, 16)))
            r.update(WY=wY, WZ=wZ, NAY=nY, NAZ=nZ)
            if check:
                assert r['E'] == 26334
                i3 = np.nonzero(III & ~F0 & ~Np)[0]
                if len(i3):
                    R = A[i3]; assert Os[code(R, C)].all(), ('III12: part on C not in O*', B, n)
                    assert (s[1][i3] == 0).all() and (s[2][i3] == 0).all(), ('III12: sums', B, n)
                assert r['III-N'] <= 36 * r['Ostar'], ('III12 count', B, n)
                isp = np.nonzero(Sp)[0]
                if len(isp):
                    R = A[isp]
                    assert (s[1][isp] == s[2][isp]).all() and (s[1][isp] != s[0][isp]).all(), ('W(1) sums', B, n)
                    cy = code(np.concatenate([R[:, C], -R[:, Y]], axis=1), list(range(16)))
                    cz = code(np.concatenate([R[:, C], -R[:, Z]], axis=1), list(range(16)))
                    assert NpY[cy].all() and NpZ[cz].all(), ('W(1) eta', B, n)
                assert r['S'] <= wY and r['S'] <= wZ, ('W(1) count', B, n, r['S'], wY, wZ)
        if want: r['_'] = dict(A=A, bs=bs, cls=cls, F0=F0, N=Np, III=IIIp, S=Sp, E=E, II=II)
    first = np.zeros(len(F0), dtype=np.int64)
    for d in sorted(bs): first[(first == 0) & bs[d]] = d
    r['first'] = {d: 2 * k for d, k in sorted(Counter(first[first > 0].tolist()).items())}
    return r
def cl(B, q): return tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
def show(B, n, name='', check=True):
    r = pieces(B, n, check=check); j0, cls = split3(B, n)
    print(name, 'Z_%d' % n, sorted(B)); print('   ', {k: v for k, v in r.items() if k != 'first'}); print('    first:', r['first'])
    for q in (5, 25, 7, 49, 11, 13):
        if n % q == 0:
            print('    mod %d: B %s' % (q, cl(B, q)), ' classes:', [dict(sorted(Counter(B[i] % q for i in c).items())) for c in cls])
    for j in range(1, 7):
        if n % 3 ** j == 0: print('    mod %d: %s' % (3 ** j, [cl([B[i] for i in c], 3 ** j) for c in cls]))
    sys.stdout.flush(); return r
if __name__ == '__main__':
    named = [('brief best (12,4,4)', 2835, [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533]),
             ('T20 search B (12,4,4)', 2835, [215, 276, 972, 972, 1071, 1071, 1160, 1160, 1269, 1269, 2034, 2034, 2105, 2166, 2388, 2388, 2455, 2455, 2455, 2455])]
    for name, n, B in named: show(B, n, name)
