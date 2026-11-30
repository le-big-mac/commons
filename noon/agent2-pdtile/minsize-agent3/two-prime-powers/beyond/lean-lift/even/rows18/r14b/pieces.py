"""R14b: the pieces of a multiset of eighteen elements with first split (14,2,2) at level 1 of 3 (exact, from the
definition, with lib18's counter copied from T18's folder).  For every signing: sum 0?; bad at some d prime to 3 (N);
bad at some d with 3 || d (II); bad at some d with 9 | d (III); the type of the two pairs (OO, SS, SA, SO).
usage: pieces.py n b1,b2,...   (or as a module: pieces(B, n))"""
import sys
import numpy as np
import lib18
def split3(B):
    cl = {}
    for i, b in enumerate(B): cl.setdefault(b % 3, []).append(i)
    return sorted(cl.values(), key=lambda c: -len(c))
def flags(B, n):
    """over the signings with first sign + : boolean vectors N, II, III (bad at some d with v_3(d) = 0, 1, >= 2)"""
    A = lib18.signs(len(B)); N = np.zeros(len(A), bool); II = N.copy(); III = N.copy()
    for d in lib18.divisors(n):
        bad = lib18.bad_at(B, d, A)
        if d % 3: N |= bad
        elif d % 9: II |= bad
        else: III |= bad
    return A, N, II, III
def nprime(Bs, n):
    """|N'| of a multiset: signings (all) bad at some d prime to 3 with sum not 0"""
    A = lib18.signs(len(Bs)); N = np.zeros(len(A), bool)
    for d in lib18.divisors(n):
        if d % 3: N |= lib18.bad_at(Bs, d, A)
    s = A.sum(axis=1, dtype=np.int64)
    return 2 * int((N & (s != 0)).sum())
def obad(Bs, n):
    """for a multiset: (|O| = bad outside sum 0, |N'|, |O outside N'|)"""
    A = lib18.signs(len(Bs)); N = np.zeros(len(A), bool); X = N.copy()
    for d in lib18.divisors(n):
        bad = lib18.bad_at(Bs, d, A)
        if d % 3: N |= bad
        else: X |= bad
    s = A.sum(axis=1, dtype=np.int64); nz = s != 0
    return 2 * int(((N | X) & nz).sum()), 2 * int((N & nz).sum()), 2 * int((X & ~N & nz).sum())
def pieces(B, n):
    cl = split3(B); sizes = tuple(len(c) for c in cl)
    assert sizes == (14, 2, 2), sizes
    C, P, Q = cl
    A, N, II, III = flags(B, n)
    s = A.sum(axis=1, dtype=np.int64); nz = s != 0
    sC = A[:, C].sum(axis=1, dtype=np.int64); sP = A[:, P].sum(axis=1, dtype=np.int64); sQ = A[:, Q].sum(axis=1, dtype=np.int64)
    bad = (N | II | III) & nz
    E = (sC == sP) & (sP == sQ) & nz
    assert not np.any(E & ~II)
    Sp = II & nz & ~E
    typ = np.where((sP == 0) & (sQ == 0), 0, np.where((sP != 0) & (sQ != 0), np.where(sP == sQ, 1, 2), 3))
    out = {'bad_outside_F0': 2 * int(bad.sum()), 'E': 2 * int(E.sum()), 'S': 2 * int(Sp.sum()), 'III': 2 * int((III & nz).sum()),
           'N': 2 * int((N & nz).sum()), 'R': 2 * int((bad & ~E).sum())}
    for t, name in enumerate(('OO', 'SS', 'SA', 'SO')):
        m = (typ == t) & bad & ~E
        out['R_' + name] = 2 * int(m.sum()); out['N_' + name] = 2 * int((m & N).sum()); out['S_' + name] = 2 * int((m & Sp).sum())
    out['S_notN'] = 2 * int((Sp & ~N).sum()); out['S_notN_notIII'] = 2 * int((Sp & ~N & ~III).sum())
    out['III_notN'] = 2 * int((III & nz & ~N).sum())
    Cm = [B[i] for i in C]; Pm = [B[i] for i in P]; Qm = [B[i] for i in Q]
    out['O(C),N(C),U(C)'] = obad(Cm, n)
    out['N(C+P)'] = nprime(Cm + Pm, n); out['N(C+Q)'] = nprime(Cm + Qm, n)
    out['classes'] = {q: lib18.classes(B, q) for q in (3, 9, 27, 81, 243, 5, 25, 7, 49, 11, 13) if n % q == 0}
    out['classesC'] = {q: lib18.classes(Cm, q) for q in (9, 27, 81, 243, 5, 25, 7, 49, 11, 13) if n % q == 0}
    return out
if __name__ == '__main__':
    n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
    o = pieces(B, n)
    for k, v in o.items(): print(k, v)
