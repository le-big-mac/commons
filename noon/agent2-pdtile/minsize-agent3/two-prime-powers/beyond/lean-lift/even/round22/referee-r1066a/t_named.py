# Referee's named triples: |T| with its three parts from the definition (sparse exact engine), the bounds of Lemma F
# and Remark F', and for the multiset of twenty-two elements with these three classes: III, III \ F_0 and III°
# from the definition.   usage: t_named.py name [name ...]
import sys, time
from core22 import *
from sparse22 import Engine, row_counts
from t_triples import Cl, Tcount, bounds

PAT = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]

def crtd(res):
    n = 1
    b = 0
    for q, r in res.items():
        while b % q != r % q:
            b += n
        n *= q
    return b

def pairs3(r3s):
    return [r for r in r3s for _ in (0, 1)]

def six_pat(primes, allp, five=None):
    """the residues modulo the primes of three pairs (a_t, a'_t): 0 modulo 5 (or `five`), and modulo the k-th prime of
    `primes`: a_t = 0, a'_t = 1 if the k-th pattern has +1 at t, the other way round if -1; 0 modulo the other primes"""
    out = []
    for t in range(3):
        for second in (0, 1):
            res = {5: 0 if five is None else five[2 * t + second]}
            for q in allp:
                res[q] = 0
            for k, q in enumerate(primes):
                res[q] = second if PAT[k][t] == 1 else 1 - second
            out.append(res)
    return out

def make(name):
    """returns a, [(r3, res)] for X, Y, Z"""
    if name in ('A', 'B', 'C'):
        lY, l6, lZ = {'A': (2, 3, 4), 'B': (3, 2, 4), 'C': (2, 4, 3)}[name]
        X = pairs3([0, 3 ** (l6 - 1), 2 * 3 ** (l6 - 1), 1, 2])
        Y = pairs3([0, 3 ** (lY - 1), 2 * 3 ** (lY - 1)])
        Z = pairs3([0, 3 ** (lZ - 1), 2 * 3 ** (lZ - 1)])
        return 4, [(r, {}) for r in X], [(r, {}) for r in Y], [(r, {}) for r in Z]
    if name == '442':
        X = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2]
        Y = pairs3([0, 3, 6])
        Z = pairs3([0, 9, 18])
        return 3, [(r, {}) for r in X], [(r, {}) for r in Y], [(r, {}) for r in Z]
    if name.startswith('b'):       # v_Y < j_X < v_6 < v_Z, N'(X) not empty; bK: K primes for Y; b0s: Y laid out modulo 5
        ny = int(name[1]) if name[1].isdigit() else 0
        py = [7, 11, 13, 17][:ny]
        X = [(r, {**{5: t}, **{q: 0 for q in py}}) for r, t in zip([0, 9, 18, 3, 6], range(5)) for _ in (0, 1)]
        if name.endswith('s'):
            five = [0, 1, 0, 1, 0, 1]
        elif name.endswith('m'):
            five = [0, 1, 0, 1, 1, 0]
        else:
            five = None
        Yr = six_pat(py, py, five)
        Y = [(r, res) for r, res in zip(pairs3([0, 1, 2]), Yr)]
        Z = [(r, {**{5: 0}, **{q: 0 for q in py}}) for r in pairs3([0, 27, 54])]
        return 4, X, Y, Z
    if name.startswith('a'):       # v_Y < v_Z < j_X < v_6, N'(X) not empty; aKL: K primes for Y, L for Z
        ny, nz = int(name[1]), int(name[2])
        py, pz = [7, 11, 13, 17][:ny], [19, 23, 29, 31][:nz]
        allp = py + pz
        X = [(r, {**{5: t}, **{q: 0 for q in allp}}) for r, t in zip([0, 27, 54, 9, 18], range(5)) for _ in (0, 1)]
        Y = [(r, res) for r, res in zip(pairs3([0, 1, 2]), six_pat(py, allp))]
        Z = [(r, res) for r, res in zip(pairs3([0, 3, 6]), six_pat(pz, allp))]
        return 4, X, Y, Z
    raise ValueError(name)

def run(name):
    t0 = time.time()
    a, X, Y, Z = make(name)
    primes = sorted({q for (r, res) in X + Y + Z for q in res})
    n = 3 ** a
    for q in primes:
        n *= q
    def el(r, res, a_, shift=None):
        d = {3 ** a_: r if shift is None else 3 * r + shift}
        d.update(res)
        return crtd(d)
    Xe = [el(r, res, a) for r, res in X]
    Ye = [el(r, res, a) for r, res in Y]
    Ze = [el(r, res, a) for r, res in Z]
    eng = Engine(n, Xe + Ye + Ze)
    cX, cY, cZ = Cl(Xe, n, eng.masks(Xe)), Cl(Ye, n, eng.masks(Ye)), Cl(Ze, n, eng.masks(Ze))
    divs = divisors(n)
    idx = {d: i for i, d in enumerate(divs)}
    wit = [(1 << idx[d], 1 << idx[epart(d)]) for d in divs if v3(d) >= 1]
    tA, tB, tC = Tcount(cX, cY, cZ, n, wit)
    bF = bounds(cX, cY, cZ, False)
    bS = bounds(cX, cY, cZ, True)
    print('%s: Z_%d (%d divisors); X %s (j_X %s, |N\'(X)| %d, |O*| %d), Y %s (v_Y %s), Z %s (v_Z %s)' % (
        name, n, len(divs), cX.sizes, cX.j, len(cX.Np), len(cX.mu), cY.sizes, cY.vK, cZ.sizes, cZ.vK))
    print('   X', Xe, '\n   Y', Ye, '\n   Z', Ze)
    print('   |T| = %d = %d + %d + %d (T_A, T_B, T_C); bounds of Lemma F %s (sum %d); with the last term of Remark F\' %s (sum %d)   [%.0f s]' % (
        tA + tB + tC, tA, tB, tC, bF, sum(bF), bS, sum(bS), time.time() - t0))
    assert tA <= bS[0] and tB <= bS[1] and tC <= bS[2] <= bF[2]
    # the multiset of twenty-two elements: classes 0, 1, 2 modulo 3
    n2 = 3 * n
    X2 = [el(r, res, a + 1, 0) for r, res in X]
    Y2 = [el(r, res, a + 1, 1) for r, res in Y]
    Z2 = [el(r, res, a + 1, 2) for r, res in Z]
    eng2 = Engine(n2, X2 + Y2 + Z2)
    mX, mY, mZ = eng2.masks(X2), eng2.masks(Y2), eng2.masks(Z2)
    B = X2 + Y2 + Z2
    j0, sizes, _ = split(B, n2)
    assert j0 == 1 and sizes == (10, 6, 6)
    n3, n3f, n3o, notparts, IIIo = row_counts(X2, Y2, Z2, n2, eng2, mX, mY, mZ, j0)
    print('   the multiset of twenty-two elements on Z_%d: %s' % (n2, sorted(B)))
    print('   |III| = %d, |III \\ F_0| = %d, |III°| = %d; signings of III with a part that is not bad at the divisor: %d   [%.0f s]' % (
        n3, n3f, n3o, notparts, time.time() - t0))
    assert n3o <= tA + tB + tC and notparts == 0

for nm in sys.argv[1:]:
    run(nm)
