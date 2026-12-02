# Copy Y of referee r20ab, second look: Lemma Y20 as rewritten, against exact counts.
# From the definitions (W18's words): Z(C), witness, Z_II, Z_III, E(C), S'(C), Y(C) = S'(C) and Z_II(C);
# theta(c) = (c|C_16, -c|Q); N', D(eta), Exc for the eighteen elements A = C_16 u Q and A' = C_16 u Q'.
# The bad sets come from the main copy's counter (bad_mask: exact, tensor basis of Z[zeta_d], two halves met).
import sys, math, random, time
sys.path.insert(0, '..')
import numpy as np
from cnt24 import bad_mask, divisors, split3, vp, crt, factor

H18 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2)]

def list5(A, n):
    # (level i, sizes) at the first level of 5 where A does not lie in one class; None if it never parts
    for i in range(1, vp(n, 5) + 1):
        cl = {}
        for b in A:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1:
            return i, tuple(sorted(cl.values(), reverse=True))
    return None, None

def popc(k):
    s = np.arange(1 << k, dtype=np.int64)
    c = np.zeros(1 << k, dtype=np.int64)
    for t in range(k):
        c += (s >> t) & 1
    return c

def eighteen(A, n):
    # N'(A), Exc(A) (masks over 2^18), the bad masks at the divisors prime to 3, and the assertions on A alone
    assert len(A) == 18
    es = [d for d in divisors(n) if d % 3 != 0 and d > 1]
    F0 = bad_mask(A, 1)
    N = 1 << 18
    Np = np.zeros(N, dtype=bool)
    g = np.zeros(N, dtype=np.int64)
    bm = {}
    for e in es:
        b = bad_mask(A, e)
        bm[e] = b
        Np |= b
        g[b] = np.gcd(g[b], e)
    Np &= ~F0
    atg = np.zeros(N, dtype=bool)
    for e in es:
        atg |= (g == e) & bm[e]
    Exc = Np & ~atg          # no member of D(eta) divides all the others
    nN = int(Np.sum()); nE = int(Exc.sum())
    i, sizes = list5(A, n)
    inH = sizes in H18
    # signings outside F0 bad at powers of 5
    P5 = np.zeros(N, dtype=bool)
    for e in es:
        f = factor(e)
        if list(f) == [5]:
            P5 |= bm[e]
    P5 &= ~F0
    n5 = int(P5.sum())
    info = dict(N=nN, Exc=nE, list5=sizes, level5=i, H18=inH, n5=n5)
    # the assertions of Lemma Y20 (b)'s two cases, and their sources as they stand
    assert nN <= 544, ('N18', A, n, nN)
    assert nE <= 34, ('U18 (II)', A, n, nE)
    assert nN + nE <= 544, ('N+Exc', A, n, nN, nE)
    if inH:
        assert nE == 0, ('U18 (III)', A, n, nE)
    else:
        assert nN <= 484, ('484', A, n, nN)
        assert nN + nE <= 518, ('518', A, n)
    if nN > 484:
        assert nE == 0 and inH, ('Exc empty wherever N above 484', A, n)
    if n5 > 256:
        assert sizes in H18 + [(10, 2, 2, 2, 2)], ('C18 (5)', A, n, sizes, n5)
        if sizes == (10, 2, 2, 2, 2):
            assert nN <= 484
    else:
        assert nN <= 456, ('N18 (c),(d)', A, n, nN, n5)
    return Np, Exc, bm, info

def twenty(C0, n):
    j1, cls = split3(C0, n)
    assert [len(c) for c in cls] == [16, 2, 2], [len(c) for c in cls]
    C = [C0[i] for i in cls[0] + cls[1] + cls[2]]
    C16 = C[:16]; Q = C[16:18]; Qp = C[18:20]
    ds = divisors(n)
    es = [d for d in ds if d % 3 != 0]
    a3 = vp(n, 3)
    M = 1 << 20
    bm = {d: bad_mask(C, d) for d in ds}
    Z = np.zeros(M, dtype=bool); ZII = np.zeros(M, dtype=bool); ZIII = np.zeros(M, dtype=bool)
    wit = {}                                   # e -> signings with the witness (j1, e)
    for e in es:
        nb = np.ones(M, dtype=bool)
        for gg in es:
            if e % gg == 0:
                nb &= ~bm[gg]
        for j in range(1, a3 + 1):
            w = bm[3 ** j * e] & nb
            if not w.any():
                continue
            assert j >= j1, ('W18 Lemma 1: j >= j1', C0, n)
            Z |= w
            if j == j1:
                ZII |= w; wit[e] = w
            else:
                ZIII |= w
    idx = np.arange(M, dtype=np.int64)
    pc16 = popc(16)
    s16 = 2 * pc16[idx & 0xFFFF] - 16
    qb = (idx >> 16) & 3; qpb = (idx >> 18) & 3
    sq = np.array([-2, 0, 0, 2])[qb]; sqp = np.array([-2, 0, 0, 2])[qpb]
    E = (s16 == sq) & (sq == sqp) & (s16 != 0)
    alleq = (s16 == sq) & (sq == sqp)
    Y = ZII & ~alleq
    assert not (Z & ~(E | Y | ZIII)).any(), ('W18 decomposition', C0, n)
    assert int(E.sum()) == 22880
    out = dict(n=n, j1=j1, Z=int(Z.sum()), Y=int(Y.sum()), ZIII=int(ZIII.sum()), E_in_Z=int((E & Z).sum()))
    yi = np.nonzero(Y)[0]
    # sigma(Q) = sigma(Q') != sigma(C_16) on Y
    assert (sq[yi] == sqp[yi]).all() and (s16[yi] != sq[yi]).all(), ('sums on Y', C0, n)
    for name, A, bits_other in (('A', C16 + Q, 16), ("A'", C16 + Qp, 18)):
        Np, Exc, bmA, info = eighteen(A, n)
        pb = (yi >> bits_other) & 3
        th = (yi & 0xFFFF) | ((3 - pb) << 16)
        assert Np[th].all(), ('(a): theta into N-prime', C0, n)
        # theta(c) is bad at e for every witness (j1, e) of c
        for e, w in wit.items():
            wi = np.nonzero(w & Y)[0]
            if len(wi) == 0:
                continue
            assert e > 1
            t2 = (wi & 0xFFFF) | ((3 - ((wi >> bits_other) & 3)) << 16)
            assert bmA[e][t2].all(), ('(a): theta bad at the witness e', C0, n, e)
        u, cnt = np.unique(th, return_counts=True)
        assert (cnt <= 2).all(), ('(a): two-to-one', C0, n)
        tw = u[cnt == 2]
        assert Exc[tw].all(), ('(a): twice in Exc', C0, n)
        # two signings with one theta have tau = 0
        if len(tw):
            twice_mask = np.isin(th, tw)
            assert (sq[yi[twice_mask]] == 0).all(), ('tau = 0', C0, n)
        assert out['Y'] == len(u) + len(tw) <= info['N'] + info['Exc'] <= 544, ('(b)', C0, n)
        out[name] = (info['N'], info['Exc'], int(len(tw)), info['list5'], info['H18'])
    assert out['Y'] <= 544, ('(b) 544', C0, n)
    assert out['ZIII'] <= 8904, ('8904', C0, n)
    assert out['Z'] <= 22880 + out['Y'] + out['ZIII'] and out['Z'] <= 32328, ('(c)', C0, n)
    return out

def setres(x, n, q, r):
    # y = x modulo n/q and y = r modulo q (q a full prime power of n)
    m = n // q
    y, _ = crt({m: x % m, q: r % q})
    return y

AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
NAMED = {
 'R16a B_X': ([13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931], 15015),
 'R16a B_Y': ([10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928], 15015),
 'section 36 record of twenty': ([x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)], 2835),
 'Z20 Fact 8 (c)': ([261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016], 14175),
}

def ppowers(n):
    return [p ** a for p, a in factor(n).items()]

def run_twenty(mode, seed, tmax):
    rng = random.Random(seed)
    t0 = time.time(); cnt = 0; kinds = {}
    best = dict(Z=0, Y=0, Exc=0, twice=0, noninj=0, NwithExc=0, H18=0, notH18=0)
    def do(label, C, n, kind):
        nonlocal cnt
        o = twenty(C, n)
        cnt += 1; kinds[kind] = kinds.get(kind, 0) + 1
        best['Z'] = max(best['Z'], o['Z']); best['Y'] = max(best['Y'], o['Y'])
        for nm in ('A', "A'"):
            N_, E_, tw, l5, h = o[nm]
            best['Exc'] = max(best['Exc'], E_); best['twice'] = max(best['twice'], tw)
            if E_ > 0: best['NwithExc'] = max(best['NwithExc'], N_)
            best['H18' if h else 'notH18'] += 1
        if o['A'][2] or o["A'"][2]: best['noninj'] += 1
        print(label, '|', o, flush=True)
    if mode == 'named':
        for k, (C, n) in NAMED.items():
            do(k, C, n, 'named')
        # the record of twenty with its level of 5 moved to level 2 (H18 at level 2 for the eighteen): Z_14175
        C, n = NAMED['section 36 record of twenty']
        C2 = [crt({81: x % 81, 7: x % 7, 25: 5 * (x % 5) + 2})[0] for x in C]
        do('record of twenty, the classes at 5 moved to level 2 of 5 (Z_14175)', C2, 14175, 'H18 at level 2')
        C3 = [crt({81: x % 81, 7: x % 7, 25: (x % 5) + 5 * rng.randrange(5)})[0] for x in C]
        do('record of twenty, second digits at 25 dealt (Z_14175)', C3, 14175, 'H18 at level 1 on a modulus with 25')
    while time.time() - t0 < tmax:
        if mode == 'variants':
            k = rng.choice(list(NAMED)); C, n = NAMED[k]; C = C[:]
            qs = [q for q in ppowers(n) if q % 3 != 0]
            for _ in range(rng.choice([1, 1, 2, 3])):
                t = rng.randrange(20); q = rng.choice(qs)
                C[t] = setres(C[t], n, q, rng.randrange(q))
            try:
                do('variant of ' + k, C, n, 'variant of a named class')
            except AssertionError as ex:
                if ex.args and isinstance(ex.args[0], list):   # the 3-split changed: not (16,2,2)
                    continue
                raise
        elif mode == 'crossed':
            # R16a's recipe on A_X: Q two elements of A_X (class 1 modulo 3), C_16 the sixteen others (class 0), Q' crossed at f | 5005
            u, v = rng.sample(range(18), 2)
            f = rng.choice([55, 91, 65, 77, 35, 143, 5, 7, 11, 13, 385, 455, 715, 1001])
            fp = 5005 // f
            pu, pv = AX[u], AX[v]
            q = crt({f: pu % f, fp: pv % fp})[0]; q2 = crt({f: pv % f, fp: pu % fp})[0]
            C = [crt({3: 0, 5005: AX[t]})[0] for t in range(18) if t not in (u, v)]
            C += [crt({3: 1, 5005: pu})[0], crt({3: 1, 5005: pv})[0], crt({3: 2, 5005: q})[0], crt({3: 2, 5005: q2})[0]]
            if rng.random() < 0.3:     # one element of C_16 moved at one prime
                t = rng.randrange(16); qq = rng.choice([5, 7, 11, 13]); C[t] = setres(C[t], 15015, qq, rng.randrange(qq))
            do('A_X with Q = (%d, %d) crossed at %d' % (u, v, f), C, 15015, 'built on A_X, Q-prime crossed')
        elif mode == 'ten':
            # C_16 u Q one full group (10,2,2,2,2) or a list of H18 at 5 (level 1 or 2), on Z_(9*25*7) or Z_(9*25*7*11)
            n = rng.choice([9 * 25 * 7, 3 * 25 * 7 * 11, 9 * 25 * 7 * 11])
            lst = rng.choice([(10, 2, 2, 2, 2), (10, 2, 2, 2, 2), (8, 4, 2, 2, 2), (6, 6, 2, 2, 2), (6, 4, 4, 2, 2), (4, 4, 4, 4, 2), (10, 4, 2, 1, 1), (9, 3, 2, 2, 2), (12, 2, 2, 1, 1)])
            lvl2 = rng.random() < 0.3
            cls = []
            for c, s in enumerate(lst): cls += [c] * s
            rng.shuffle(cls)
            a3 = vp(n, 3)
            A = []
            pool7 = rng.sample(range(7), rng.choice([2, 3, 7])); pool11 = rng.sample(range(11), rng.choice([1, 2, 11]))
            tens = rng.choice(['2x5', '6+4', 'rand'])
            cntten = 0
            for t in range(18):
                c = cls[t]
                if lvl2:
                    r25 = 5 * c + 3
                else:
                    if c == 0 and lst[0] >= 9:
                        if tens == '2x5': d2 = cntten % 5
                        elif tens == '6+4': d2 = 0 if cntten < 6 else cntten - 5
                        else: d2 = rng.randrange(5)
                        cntten += 1
                    else:
                        d2 = rng.randrange(5) if rng.random() < 0.3 else 0
                    r25 = c + 5 * d2
                res = {25: r25, 7: rng.choice(pool7)}
                if n % 11 == 0: res[11] = rng.choice(pool11)
                # class modulo 3: the first sixteen 0, the two last 1
                r3 = (0 if t < 16 else 1) + 3 * rng.randrange(3 ** (a3 - 1)) if a3 > 1 else (0 if t < 16 else 1)
                res[3 ** a3] = r3
                A.append(crt(res)[0])
            # Q' : two elements in the class 2 modulo 3 with the residues of Q elsewhere (or dealt)
            Qp = []
            for t in (16, 17):
                x = A[t]
                y = setres(x, n, 3 ** a3, 2 + (3 * rng.randrange(3 ** (a3 - 1)) if a3 > 1 else 0))
                if rng.random() < 0.3:
                    qq = rng.choice([q for q in ppowers(n) if q % 3 != 0]); y = setres(y, n, qq, rng.randrange(qq))
                Qp.append(y)
            C = A + Qp
            try:
                do('built: C_16 u Q with list %s%s' % (str(lst), ' at level 2' if lvl2 else ''), C, n, 'built at 5: ' + ('(10,..) ' if lst[0] >= 9 else 'H18 list ') + ('level 2' if lvl2 else 'level 1'))
            except AssertionError as ex:
                if ex.args and isinstance(ex.args[0], list):
                    continue
                raise
    print('KINDS', kinds)
    print('BEST', best)
    print(f'RESULT: mode {mode} seed {seed}: {cnt} classes of twenty with the 3-split (16,2,2) counted over all 1048576 signings; every assertion held', flush=True)

def run_eighteen(seed, tmax):
    # multisets of eighteen elements alone: the two cases of Lemma Y20 (b) (R16a's proof of its Lemma I20 (b)) and their sources
    rng = random.Random(seed)
    t0 = time.time(); cnt = 0; kinds = {}
    mx = dict(N=0, Exc=0, sum=0, N_notH18=0, N_ten=0, NwithExc=0, sum_withExc=0, exc_sets=0)
    def do(A, n, kind):
        nonlocal cnt
        Np, Exc, bm, info = eighteen(A, n)
        cnt += 1; kinds[kind] = kinds.get(kind, 0) + 1
        mx['N'] = max(mx['N'], info['N']); mx['Exc'] = max(mx['Exc'], info['Exc']); mx['sum'] = max(mx['sum'], info['N'] + info['Exc'])
        if not info['H18']: mx['N_notH18'] = max(mx['N_notH18'], info['N'])
        if info['list5'] == (10, 2, 2, 2, 2): mx['N_ten'] = max(mx['N_ten'], info['N'])
        if info['Exc']:
            mx['exc_sets'] += 1; mx['NwithExc'] = max(mx['NwithExc'], info['N']); mx['sum_withExc'] = max(mx['sum_withExc'], info['N'] + info['Exc'])
    do(AX, 5005, 'R16a A_X')
    while time.time() - t0 < tmax:
        r = rng.random()
        if r < 0.3:
            A = AX[:]
            for _ in range(rng.choice([1, 1, 2, 3])):
                t = rng.randrange(18); q = rng.choice([5, 7, 11, 13]); A[t] = setres(A[t], 5005, q, rng.randrange(q))
            do(A, 5005, 'A_X with one to three elements moved')
        elif r < 0.45:
            # A_X lifted to Z_25025 with second digits at 25 dealt
            A = [crt({25: (x % 5) + 5 * rng.randrange(5), 1001: x % 1001})[0] for x in AX]
            do(A, 25025, 'A_X lifted to Z_25025')
        else:
            n = rng.choice([35, 175, 385, 1925, 455, 5005, 25025, 875])
            lst = rng.choice([(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (10, 2, 2, 2, 2), (5, 5, 4, 2, 2), (12, 2, 2, 1, 1), (9, 3, 2, 2, 2), (10, 4, 2, 2), (6, 4, 4, 4), (7, 4, 4, 2, 1)])
            v5 = vp(n, 5)
            lvl = rng.randrange(1, v5 + 1)
            cls = []
            for c, s in enumerate(lst): cls += [c] * s
            rng.shuffle(cls)
            tens = rng.choice(['2x5', '6+4', 'rand']); cntten = 0
            pools = {q: rng.sample(range(q), rng.choice([1, 2, 3, q])) for q in (7, 11, 13)}
            seven = rng.choice(['pool', '4422222', '2x7+4'])
            A = []
            for t in range(18):
                c = cls[t]
                if lvl == 1:
                    d = []
                    for k in range(1, v5):
                        if c == 0 and lst[0] >= 9 and k == 1:
                            if tens == '2x5': d2 = cntten % 5
                            elif tens == '6+4': d2 = 0 if cntten < 6 else cntten - 5
                            else: d2 = rng.randrange(5)
                            cntten += 1
                        else:
                            d2 = rng.randrange(5) if rng.random() < 0.2 else 0
                        d.append(d2)
                    r5 = c + sum(dd * 5 ** (k + 1) for k, dd in enumerate(d))
                else:
                    r5 = 2 + sum(0 for _ in range(1)) + c * 5 ** (lvl - 1) + (rng.randrange(5) * 5 ** lvl if lvl < v5 and rng.random() < 0.2 else 0)
                res = {5 ** v5: r5 % 5 ** v5}
                if n % 7 == 0:
                    if seven == '4422222': r7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6][t]
                    elif seven == '2x7+4': r7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 0, 1, 2, 3][t]
                    else: r7 = rng.choice(pools[7])
                    res[7 ** vp(n, 7)] = r7
                for q in (11, 13):
                    if n % q == 0: res[q] = rng.choice(pools[q])
                A.append(crt(res)[0])
            if seven != 'pool':
                rng.shuffle(A)
            do(A, n, 'built at 5 with list %s' % ('in H18' if lst in H18 else ('(10,2,2,2,2)' if lst == (10, 2, 2, 2, 2) else 'other')))
    print('KINDS', kinds)
    print('LARGEST', mx)
    print(f'RESULT: eighteen seed {seed}: {cnt} multisets of eighteen elements counted over all 262144 signings; every assertion held', flush=True)

if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); tmax = float(sys.argv[3])
    if mode == 'eighteen':
        run_eighteen(seed, tmax)
    else:
        run_twenty(mode, seed, tmax)
