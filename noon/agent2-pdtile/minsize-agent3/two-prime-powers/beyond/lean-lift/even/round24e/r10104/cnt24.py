"""R10104: twenty-four elements with first split (10,10,4), counted EXACTLY over all 16777216 signings, by structure:
a signing is (eta, kappa, zeta) on the classes X, Y, Z; it is bad at d iff the three integer vectors u_X(eta),
u_Y(kappa), u_Z(zeta) (r10lib.lmatrix: linear in the signs) add up to 0; the vectors of X are met with those of (Y, Z)
by a hash (a random integer form), and every match is compared entry by entry.  Integers only.
row(B, n) returns the pieces and ASSERTS, for the multiset B:
  the 3-split is (10,10,4); a signing bad at d = 3^v e with 0 < v < j_0 is bad at e (Lemma T);
  E (three equal class sums, not 0) lies in II and has 381600 signings;
  the cover: every bad signing outside F_0 lies in E, S', III° or N'(B);
  S' is the disjoint union of S_X, S_Y, S_ZD;  |S_ZD| <= 578;  |S_X| <= Wt(X u Z) <= 7560, |S_Y| <= Wt(Y u Z) <= 7560
  (Lemma S10104+; Wt computed from N' of the fourteen elements), |N'(X u Z)|, |N'(Y u Z)| <= 34; |S'| <= 15698;
  |III°| <= 6 |Pi(X, Y)| with Pi(X, Y) counted from the definition, and a1010.analyse's assertions for the pair (X, Y)
  if the modulus is at most 3000;  |N'(B)| <= 30928;  the number of bad signings outside F_0 is at most 498906;
  and, added after the runs with the seeds 1 and 21, signing by signing: every signing of III° has sum 0 on Z and its
  parts on X, Y form a pair of Pi(X, Y); for every eps in S' the signings (eps|X, -eps|Z), (eps|Y, -eps|Z) of the two
  unions of fourteen are bad at a divisor prime to 3.
usage: cnt24.py n b1,b2,...,b24   (or import)"""
import sys, time
from math import comb
import numpy as np
import r10lib as L
import a1010 as A

RNG = np.random.default_rng(20261202)


def matches(uX, uYZ):
    """pairs (i, k) with uX[i] + uYZ[k] = 0, exactly"""
    r = RNG.integers(1, 2 ** 40, size=uX.shape[1], dtype=np.int64)
    hX = uX @ r; hT = -(uYZ @ r)
    o = np.argsort(hX, kind='stable'); hs = hX[o]
    lo = np.searchsorted(hs, hT, 'left'); hi = np.searchsorted(hs, hT, 'right'); c = hi - lo
    tot = int(c.sum())
    if tot == 0: return np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64)
    ks = np.repeat(np.arange(len(hT), dtype=np.int64), c)
    st = np.repeat(lo - (np.cumsum(c) - c), c); xs = o[np.arange(tot) + st]
    ok = np.ones(tot, dtype=bool)
    for a in range(0, uX.shape[1], 16):
        ok &= (uX[xs, a:a + 16] + uYZ[ks, a:a + 16] == 0).all(axis=1)
    return xs[ok], ks[ok]


def weight14(Xc, Zc, n, es):
    """N'(A) for A = Xc u Zc (ten and four elements) and Wt(A) = sum over N'(A) of C(10, (10 + tau)/2), tau = minus the
    sum of the signs on Zc"""
    Aset = list(Xc) + list(Zc); sg = L.signs(14).astype(np.int64)
    bad = np.zeros(1 << 14, dtype=bool)
    for e in es: bad |= ~(sg @ L.lmatrix(Aset, e)).any(axis=1)
    s = sg.sum(axis=1); Np = bad & (s != 0)
    tau = -sg[:, 10:].sum(axis=1)
    w = np.array([comb(10, (10 + int(t)) // 2) for t in tau[Np]], dtype=np.int64)
    return int(Np.sum()), int(w.sum()), bad


def row(B, n, verbose=False, pairs=True):
    j0, cls = L.split(B, n)
    assert tuple(len(c) for c in cls) == (10, 10, 4), ('3-split', tuple(len(c) for c in cls))
    X = [B[i] for i in cls[0]]; Y = [B[i] for i in cls[1]]; Z = [B[i] for i in cls[2]]
    sgX = L.signs(10).astype(np.int64); sgZ = L.signs(4).astype(np.int64)
    sX = sgX.sum(axis=1); sZ = sgZ.sum(axis=1)
    NS = 1 << 24
    idx = np.arange(NS, dtype=np.int64)
    SX = sX[idx & 1023].astype(np.int8); SY = sX[(idx >> 10) & 1023].astype(np.int8); SZ = sZ[idx >> 20].astype(np.int8)
    del idx
    F0 = (SX.astype(np.int16) + SY + SZ) == 0
    bN = np.zeros(NS, dtype=bool); bLow = np.zeros(NS, dtype=bool); bII = np.zeros(NS, dtype=bool); bIII = np.zeros(NS, dtype=bool)
    ds = L.divisors(n)
    for d in ds:
        v = L.v3(d)
        tgt = bN if v == 0 else bLow if v < j0 else bII if v == j0 else bIII
        if d == 1:
            tgt |= F0; continue
        M = L.lmatrix(X + Y + Z, d)
        uX = sgX @ M[:10]; uY = sgX @ M[10:20]; uZ = sgZ @ M[20:]
        for z in range(16):
            xs, ks = matches(uX, uY + uZ[z][None, :])
            if len(xs): tgt[xs + (ks << 10) + (z << 20)] = True
    assert not (bLow & ~bN).any(), 'Lemma T, v < j_0'
    bad = bN | bII | bIII
    Np = bN & ~F0
    eq = (SX == SY) & (SY == SZ)
    E = eq & (SX != 0)
    assert int(E.sum()) == 381600 and not (E & ~bII).any(), 'E'
    Sp = bII & ~F0 & ~eq
    S_X = Sp & (SY == SZ); S_Y = Sp & (SX == SZ); S_ZD = Sp & (SZ != SX) & (SZ != SY)
    assert int(S_X.sum()) + int(S_Y.sum()) + int(S_ZD.sum()) == int(Sp.sum()) and not (S_X & S_Y).any()
    IIIo = bIII & ~F0 & ~Np
    out = bad & ~F0
    assert not (out & ~(E | Sp | IIIo | Np)).any(), 'cover'
    es = [d for d in ds if d % 3]
    nXZ, wXZ, badXZ = weight14(X, Z, n, es); nYZ, wYZ, badYZ = weight14(Y, Z, n, es)
    # Lemma S10104 (1), signing by signing, for the two unions with Z (added after the runs with the seeds 1 and 21):
    # for eps in S' the signings (eps|X, -eps|Z) and (eps|Y, -eps|Z) are bad at a divisor prime to 3
    ii = np.flatnonzero(Sp); zneg = 15 - (ii >> 20)
    assert badXZ[(ii & 1023) | (zneg << 10)].all() and badYZ[((ii >> 10) & 1023) | (zneg << 10)].all(), 'Lemma S10104 (1)'
    res = dict(n=n, j0=j0, total=int(bad.sum()), F0=int(F0.sum()), out=int(out.sum()), E=int(E.sum()), S=int(Sp.sum()),
               S_X=int(S_X.sum()), S_Y=int(S_Y.sum()), S_ZD=int(S_ZD.sum()), III0=int(IIIo.sum()), Np=int(Np.sum()),
               S_notNp=int((Sp & ~Np).sum()), IIIF=int((bIII & ~F0).sum()), nXZ=nXZ, nYZ=nYZ, wXZ=wXZ, wYZ=wYZ,
               union4=int((E | Sp | IIIo | Np).sum()), X=X, Y=Y, Z=Z)
    assert res['F0'] == comb(24, 12) == 2704156
    assert nXZ <= 34 and nYZ <= 34, "N' of fourteen"
    assert res['S_ZD'] <= 578, 'S_ZD'
    assert res['S_X'] <= wXZ <= 7560 and res['S_Y'] <= wYZ <= 7560, ('S_X, S_Y', res['S_X'], wXZ, res['S_Y'], wYZ)
    assert res['S'] <= 15698
    assert res['Np'] <= 30928, "N'(B)"
    if pairs:
        tx = L.bad_table_sparse(X, n, ds); ty = L.bad_table_sparse(Y, n, ds)
        acc = L.pairs(X, Y, n, tx, ty); res['Pi'] = int(acc.sum())
        assert res['III0'] <= 6 * res['Pi'], ('III°', res['III0'], res['Pi'])
        # the proof of Lemma III10104, signing by signing (added after the runs with the seeds 1 and 21)
        ii = np.flatnonzero(IIIo)
        assert (SZ[ii] == 0).all() and acc[ii & 1023, (ii >> 10) & 1023].all(), 'Lemma III10104, signing by signing'
        if max(ds) <= 3000:
            case, P, bound, info = A.analyse(n, X, Y)
            assert P == res['Pi']
            res['case'] = case; res['casebound'] = bound
    assert res['out'] <= 498906, 'THEOREM'
    return res


def line(res):
    s = '%d bad signings on Z_%d (j_0 = %d): F_0 %d; outside F_0 %d; E %d, S\' %d (S_X %d, S_Y %d, S_ZD %d; outside N\': %d), III° %d (III outside F_0: %d), N\' %d; |E u S\' u III° u N\'| = %d; Wt(X u Z) = %d, Wt(Y u Z) = %d; |N\'| of the two unions of fourteen: %d, %d' % (
        res['total'], res['n'], res['j0'], res['F0'], res['out'], res['E'], res['S'], res['S_X'], res['S_Y'], res['S_ZD'], res['S_notNp'], res['III0'], res['IIIF'], res['Np'], res['union4'], res['wXZ'], res['wYZ'], res['nXZ'], res['nYZ'])
    if 'Pi' in res: s += '; |Pi(X, Y)| = %d, 6 times it %d' % (res['Pi'], 6 * res['Pi'])
    if 'case' in res: s += '; case %s (its number %d)' % (res['case'], res['casebound'])
    return s


if __name__ == '__main__':
    n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
    t0 = time.time(); res = row(B, n)
    print('%s: %s  [%d s]' % (sorted(B), line(res), time.time() - t0))
