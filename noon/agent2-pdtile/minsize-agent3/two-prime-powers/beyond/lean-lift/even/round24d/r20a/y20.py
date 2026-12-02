"""R20a: Lemma Y20 against exact counts.  A multiset C of twenty elements with the 3-split (16,2,2), classes C_16, Q, Q'.
ASSERTED for each: theta(c) = (c|C_16, -c|Q) maps Y(C) = S'(C) n Z_II(C) into N'(C_16 u Q), at most two-to-one, a value
taken twice lies in Exc(C_16 u Q) and its two signings have sum 0 on Q; |N'| <= 544 and |Exc| <= 34 for the eighteen;
|Y(C)| <= |N'| + |Exc| <= 578; |Z_III(C)| <= 8904; Z(C) inside E(C) u Y(C) u Z_III(C); |Z(C)| <= 32362.  The same with Q'.
usage: y20.py seconds seed"""
import sys, time, random
import numpy as np
import rlib
from rlib import v, divisors

M16 = (1 << 16) - 1

def boolset(N, idx):
    a = np.zeros(N, dtype=bool); a[idx] = True
    return a

def analyse(C, n):
    C, j1 = rlib.order_row(C, n)
    C16, Q, Qb = C[:16], C[16:18], C[18:]
    ds = divisors(n); es = [d for d in ds if d % 3]
    N = 1 << 20
    sets = rlib.bad_sets(C, n)
    b = {d: boolset(N, sets[d]) for d in ds}
    allidx = np.arange(N)
    s16 = rlib.sigma_bits(allidx, range(16)); sq = rlib.sigma_bits(allidx, (16, 17)); sqb = rlib.sigma_bits(allidx, (18, 19))
    F0 = b[1]
    # witnesses
    ZII = np.zeros(N, dtype=bool); ZIII = np.zeros(N, dtype=bool); WIT = {}
    for e in es:
        U = np.zeros(N, dtype=bool)
        for g in es:
            if e % g == 0: U |= b[g]
        j = 1
        while 3 ** j * e in b:
            w = b[3 ** j * e] & ~U
            if w.any():
                assert j >= j1, 'W18 Lemma 1: j >= j_1'
                if j == j1:
                    ZII |= w; WIT[e] = w
                else:
                    ZIII |= w
            j += 1
    Z = ZII | ZIII
    eq = (s16 == sq) & (sq == sqb)
    E = eq & (s16 != 0)
    assert int(E.sum()) == 22880 and (Z[E]).all()
    Y = ZII & ~eq
    assert not (Z & F0).any()
    assert (Z == (E | Y | ZIII)).all(), 'W18 Lemma 1: the decomposition'
    nY, nZ, nZIII = int(Y.sum()), int(Z.sum()), int(ZIII.sum())
    assert nZIII <= 8904, 'Z20 Theorem 7: 4 * 2226'
    assert nZ <= 32328 and nY <= 544, 'Lemma Y20: 32328, 544 (after the reports; as returned 32362)'
    out = dict(n=n, Z=nZ, Y=nY, ZIII=nZIII)
    Yidx = np.flatnonzero(Y)
    assert (sq[Yidx] == sqb[Yidx]).all() and (sq[Yidx] != s16[Yidx]).all()
    for name, (lo, hi) in (('Q', (16, 18)), ('Qb', (18, 20))):
        A = C16 + C[lo:hi]
        NA = 1 << 18
        sA = rlib.bad_sets(A, n, es)
        bA = {e: boolset(NA, sA[e]) for e in es}
        u = np.zeros(NA, dtype=bool)
        for e in es:
            if e > 1: u |= bA[e]
        u &= ~bA[1]
        idx = np.flatnonzero(u)
        Dm = np.zeros((len(idx), len(es)), dtype=bool)
        for k, e in enumerate(es):
            if e > 1: Dm[:, k] = bA[e][idx]
        mn = Dm.copy()
        for k, e in enumerate(es):
            for k2, e2 in enumerate(es):
                if e2 > 1 and e2 != e and e % e2 == 0: mn[:, k] &= ~Dm[:, k2]
        exc = idx[mn.sum(axis=1) >= 2]
        assert len(idx) <= 544, 'T18 Lemma N18'
        assert len(exc) <= 34, 'R16a Lemma U18 (II)'
        th = (Yidx & M16) | (((~(Yidx >> lo)) & 3) << 16)
        assert u[th].all(), 'theta in N\''
        for e, w in WIT.items():
            sub = np.flatnonzero(w & Y)
            if len(sub):
                assert bA[e][(sub & M16) | (((~(sub >> lo)) & 3) << 16)].all(), 'theta bad at e'
        vals, inv, cnt = np.unique(th, return_inverse=True, return_counts=True)
        assert cnt.max(initial=0) <= 2, 'at most two-to-one'
        two = vals[cnt == 2]
        assert np.isin(two, exc).all(), 'a value taken twice lies in Exc'
        for t in np.flatnonzero(cnt == 2):
            mem = Yidx[inv == t]
            assert (sq[mem] == 0).all()
        assert nY <= len(idx) + len(exc) <= 544, 'Lemma Y20: |N\'| + |Exc| <= 544 (after the reports; as returned 578)'
        assert len(exc) == 0 or len(idx) <= 484, 'R16a, proof of Lemma I20 (b): Exc empty wherever |N\'| is above 484'
        out[name] = (len(idx), len(exc), len(two))
    return out

NAMED = [
    ('section 36\'s record of twenty as a class (Z20\'s builds.py)', 2835, [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]),
    ('R16a\'s B_X', 15015, [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]),
    ('R16a\'s B_Y', 15015, [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]),
    ('Z20\'s Fact 8 (c)', 14175, [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]),
]

if __name__ == '__main__':
    limit = float(sys.argv[1]); rnd = random.Random(int(sys.argv[2]))
    t0 = time.time(); k = 0; best = dict(Z=0, Y=0, two=0, exc=0); ntwo = 0
    def note(o):
        global ntwo
        best['Z'] = max(best['Z'], o['Z']); best['Y'] = max(best['Y'], o['Y'])
        best['two'] = max(best['two'], o['Q'][2], o['Qb'][2]); best['exc'] = max(best['exc'], o['Q'][1], o['Qb'][1])
        if o['Q'][2] or o['Qb'][2]: ntwo += 1
    for name, n, C in NAMED:
        o = analyse(C, n); k += 1; note(o)
        print('%s on Z_%d: |Z(C)| = %d, |Y(C)| = %d, |Z_III(C)| = %d; (|N\'|, |Exc|, values of theta taken twice) for C_16 u Q: %s, for C_16 u Q\': %s' % (name, n, o['Z'], o['Y'], o['ZIII'], o['Q'], o['Qb']), flush=True)
    while time.time() - t0 < limit:
        name, n, C = rnd.choice(NAMED)
        C = C[:]
        j1, cl = rlib.split3(C, n)
        m3 = 3 ** v(3, n)
        mode = rnd.randrange(3)
        for _ in range(rnd.choice([1, 1, 2, 3])):
            i = rnd.randrange(20)
            if mode == 0:        # move one element by a multiple of the 3-part (its residues at the other primes change)
                C[i] = (C[i] + m3 * rnd.randrange(n // m3)) % n
            elif mode == 1:      # copy another element's residues prime to 3 into this one
                o_ = C[rnd.randrange(20)]
                x = C[i]
                while (x - o_) % (n // m3): x = (x + m3) % n
                C[i] = x
            else:                # change the residue modulo the 3-part inside the class modulo 3^(j1)
                C[i] = (C[i] + 3 ** j1 * (n // m3) * rnd.randrange(1, max(2, m3 // 3 ** j1))) % n
        j, cl = rlib.split3(C, n)
        if j is None or [len(c) for c in cl] != [16, 2, 2]:
            continue
        o = analyse(C, n); k += 1; note(o)
    print('RESULT: %d classes of twenty with the 3-split (16,2,2) counted exactly, every assertion held; the largest |Z(C)| %d, the largest |Y(C)| %d, the largest |Exc| of the eighteen %d; classes on which theta is not one-to-one: %d (the most values taken twice: %d)' % (k, best['Z'], best['Y'], best['exc'], ntwo, best['two']))
