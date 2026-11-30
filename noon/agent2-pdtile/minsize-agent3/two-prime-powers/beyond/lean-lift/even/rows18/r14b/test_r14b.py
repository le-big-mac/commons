"""R14b: the statements of my text against exact counts (lib18's counter, all signings, from the definition).
B is given as C (fourteen elements, all = 0 mod 3), P (two elements = 1 mod 3), Q (two elements = 2 mod 3), on Z_n,
so the first split is (14,2,2) at level j_0 = 1.  For every multiset the program computes, for every signing of B
(first sign +): N (bad at some d prime to 3), II (3 || d), III (9 | d); for every signing of C the same three with C's
own split level; N' of C u P and of C u Q; and ASSERTS the clauses listed in part 3 of the text.
usage: test_r14b.py SEED SECONDS KIND   (KIND: fam, named, or a file of lines n:b1,...,b18)"""
import sys, time, random, json
import numpy as np
import lib18
UB = {eval(k): v for k, v in json.load(open('t14table.json'))['U'].items()}
VB = {eval(k): v for k, v in json.load(open('t14table.json'))['V'].items()}
def split_level(C, n):
    """(j, sizes): the first level j of 3 at which C meets more than one class (None if never on this modulus)"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in C: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return j, tuple(sorted(cl.values(), reverse=True))
        j += 1
    return None, (len(C),)
def flags3(Bs, n, j):
    """N, II, III over the signings with first sign +, relative to the split level j (j None: only N)"""
    A = lib18.signs(len(Bs)); N = np.zeros(len(A), bool); II = N.copy(); III = N.copy()
    for d in lib18.divisors(n):
        v = 0
        while d % 3 ** (v + 1) == 0: v += 1
        if j is not None and v < j and v > 0: continue          # Lemma T: bad at such d implies bad at its part prime to 3 (asserted in check())
        bad = lib18.bad_at(Bs, d, A)
        if v == 0: N |= bad
        elif j is None: assert not np.any(bad & ~N_all(Bs, n, A)), 'Lemma T, one class'
        elif v == j: II |= bad
        else: III |= bad
    return A, N, II, III
def N_all(Bs, n, A):
    N = np.zeros(len(A), bool)
    for d in lib18.divisors(n):
        if d % 3: N |= lib18.bad_at(Bs, d, A)
    return N
MAXV = {}
BESTM = {}
def mx(key, val):
    if val > MAXV.get(key, -1): MAXV[key] = val
def all_live(A_, d):
    """every level of d is live for the multiset A_ (some group at that level has all its subclasses occupied)"""
    for p, q in lib18.ppfac(d):
        groups = {}
        for x in A_: groups.setdefault(x % (q // p), set()).add(x % q)
        if not any(len(v) == p for v in groups.values()): return False
    return True
def active(A_, n):
    """the e' > 1 prime to 3 all of whose levels are live for A_ and at which a signing of A_ outside sum 0 is bad"""
    Asg = lib18.signs(len(A_)); nzA = Asg.sum(axis=1, dtype=np.int64) != 0; out = []
    for d in lib18.divisors(n):
        if d % 3 and d > 1 and all_live(A_, d) and (lib18.bad_at(A_, d, Asg) & nzA).any(): out.append(d)
    return out
def m0part(n):
    m = 1
    for p in (5, 7, 11, 13):
        while n % (m * p) == 0: m *= p
    return m
def check(C, P, Q, n, label=''):
    assert len(C) == 14 and len(P) == 2 and len(Q) == 2
    assert all(b % 3 == 0 for b in C) and all(b % 3 == 1 for b in P) and all(b % 3 == 2 for b in Q)
    B = list(C) + list(P) + list(Q)
    A, N, II, III = flags3(B, n, 1)
    s = A.sum(axis=1, dtype=np.int64); nz = s != 0
    sC = A[:, :14].sum(axis=1, dtype=np.int64); sP = A[:, 14:16].sum(axis=1, dtype=np.int64); sQ = A[:, 16:18].sum(axis=1, dtype=np.int64)
    bad = (N | II | III) & nz
    E = (sC == sP) & (sP == sQ) & nz
    assert not np.any(E & ~II), 'E lies in II (F1)'
    assert int(E.sum()) * 2 == 6006
    R = bad & ~E
    OO = (sP == 0) & (sQ == 0); SS = (sP != 0) & (sP == sQ); SA = (sP != 0) & (sP == -sQ); SO = ~(OO | SS | SA)
    Np = N & nz
    # the cover by types (Lemma D)
    assert not np.any(R & (SA | SO) & ~Np), 'types SA, SO lie in N\'(B)'
    S2 = II & nz & ~E & SS; S0 = II & nz & ~E & OO
    assert not np.any(II & nz & ~E & ~(SS | OO)), 'II outside F_0 and E has equal pair sums'
    assert not np.any(R & SS & ~(S2 | Np)), 'type SS lies in S_2 u N\''
    assert not np.any(III & nz & ~OO), 'III outside F_0 has both pairs opposite'
    # the class C
    jC, splitC = split_level(C, n)
    AC, NC, IIC, IIIC = flags3(list(C), n, jC)
    sCc = AC.sum(axis=1, dtype=np.int64); nzC = sCc != 0
    OC = (NC | IIC | IIIC) & nzC; NpC = NC & nzC; VC = (IIC | IIIC) & nzC; UC = OC & ~NpC
    nU = 2 * int(UC.sum()); nV = 2 * int(VC.sum()); nNC = 2 * int(NpC.sum()); nO = 2 * int(OC.sum())
    assert nO <= 614 and nNC <= 34
    assert nU <= UB[splitC], ('U bound of T14 table', splitC, nU)
    assert nV <= VB[splitC], ('V bound', splitC, nV)
    assert nU <= 580 and nV <= 604
    nSC = 0
    if splitC == (10, 2, 2):
        cl = {}
        for i, b in enumerate(C): cl.setdefault(b % 3 ** jC, []).append(i)
        parts = sorted(cl.values(), key=lambda c: -len(c))
        sums = [AC[:, c].sum(axis=1, dtype=np.int64) for c in parts]
        TC = (sums[0] == sums[1]) & (sums[1] == sums[2]) & nzC
        assert 2 * int(TC.sum()) == 420 and not np.any(TC & ~IIC)
        SC = IIC & nzC & ~TC & ~NpC; nSC = 2 * int(SC.sum())
        assert nSC <= 8
        assert nU <= 572 + nSC
        if nSC:
            # N'(C_10 u P_1) and N'(C_10 u P_2) are not empty
            for t in (1, 2):
                sub = [C[i] for i in parts[0]] + [C[i] for i in parts[t]]
                A12 = lib18.signs(12); N12 = N_all(sub, n, A12) & (A12.sum(axis=1, dtype=np.int64) != 0)
                assert N12.any(), 'S(C) not empty needs N\'(C_10 u P_t) not empty'
                assert 5 in [len(set(b % 5 ** i for b in sub if b % 5 ** (i - 1) == r)) for i in range(1, 5) if n % 5 ** i == 0 for r in set(b % 5 ** (i - 1) for b in sub)], 'a live level of 5'
    if not (splitC == (10, 2, 2) and nSC): assert nU <= 572, ('Lemma U', splitC, nU)
    # index maps: a signing of B with first sign + restricts to signings of C, C u P, C u Q with first sign +
    idx = np.arange(len(A), dtype=np.int64)
    iC = idx & 8191
    # III outside F_0 and N'(B): eta in V(C)
    IIIs = III & nz & ~Np
    assert not np.any(IIIs & ~VC[iC]), 'III* has eta in V(C)'
    XN = IIIs & NpC[iC]
    ROO = R & OO
    assert not np.any(ROO & ~Np & ~UC[iC] & ~XN & ~S0), 'type OO outside N\'(B): eta in U(C), or X_N, or S_0'
    nXN = 2 * int(XN.sum()); nS0 = 2 * int((S0 & ~Np).sum()); nS2 = 2 * int((S2 & ~Np).sum()); nN = 2 * int(Np.sum()); nR = 2 * int(R.sum())
    nS = 2 * int((II & nz & ~E).sum()); nIII = 2 * int((III & nz).sum())
    assert nR <= 4 * nU + nXN + nS0 + nS2 + nN, 'Theorem 1'
    assert 2 * int(IIIs.sum()) <= 4 * nV
    assert nR <= 4 * nV + 2 * int((II & nz & ~E & ~Np).sum()) + nN
    # S_2 injects into N'(C u P) and N'(C u Q) with equal signs on the pair
    A16 = lib18.signs(16); s16 = A16.sum(axis=1, dtype=np.int64)
    NCP = N_all(list(C) + list(P), n, A16) & (s16 != 0); NCQ = N_all(list(C) + list(Q), n, A16) & (s16 != 0)
    nNCP = 2 * int(NCP.sum()); nNCQ = 2 * int(NCQ.sum())
    assert nNCP <= 136 and nNCQ <= 136
    iCP = (idx & 32767) ^ (3 << 13); iCQ = ((idx & 8191) | ((idx >> 15) << 13)) ^ (3 << 13)
    S2all = II & nz & ~E & SS
    assert not np.any(S2all & ~NCP[iCP]) and not np.any(S2all & ~NCQ[iCQ]), 'S_2 into N\'(C u P), N\'(C u Q)'
    eqP = A16[:, 14] == A16[:, 15]
    assert nS2 <= 2 * int((NCP & eqP).sum()) and nS2 <= 2 * int((NCQ & eqP).sum())
    nS2all = 2 * int(S2all.sum())
    assert nN <= 544 and nS2all <= 136 and nS2 + nN <= 680, 'Lemma V (1)'
    if nN > 512:
        # Lemma V (2): B is one full group (4,4,4,4,2) at a level i of 5; if C meets its five classes, |S'_2| <= 102
        lev = [i for i in range(1, 6) if n % 5 ** i == 0 and len(set(x % 5 ** (i - 1) for x in B)) == 1 and lib18.classes(B, 5 ** i) == (4, 4, 4, 4, 2)]
        assert len(lev) == 1, 'Lemma V (2): heavy structure'
        mx('multisets with N\'(B) > 512 (count)', MAXV.get('multisets with N\'(B) > 512 (count)', 0) + 1)
        if len(set(x % 5 ** lev[0] for x in C)) == 5:
            assert nS2all <= 102, ('Lemma V (2): 102', nS2all)
            mx('|S\'_2| when N\'(B) > 512 and C meets the five classes', nS2all)
            mx('multisets with N\'(B) > 512 and C meeting the five classes (count)', MAXV.get('multisets with N\'(B) > 512 and C meeting the five classes (count)', 0) + 1)
    if nSC:
        assert nS2all + nN <= 648, ('Lemma V (3)', nS2all, nN)
        mx('|S\'_2| + N\'(B) when S*(C) not empty', nS2all + nN)
    m0 = m0part(n); K = (P[0] - P[1]) % m0 == 0 and (Q[0] - Q[1]) % m0 == 0
    tot = 2 * int(bad.sum())
    actC = active(list(C), n); actP = active(list(C) + list(P), n); actQ = active(list(C) + list(Q), n); act = sorted(set(actC) | set(actP) | set(actQ))
    assert all(m0 % d == 0 for d in act), 'the active divisors divide m_0 (F2, F3)'
    # (K0): both pairs congruent modulo the active divisors of C, and P congruent modulo those of C u P or Q modulo those of C u Q
    Kc1 = all((P[0] - P[1]) % d == 0 and (Q[0] - Q[1]) % d == 0 for d in actC)
    Kc2 = all((P[0] - P[1]) % d == 0 for d in actP) or all((Q[0] - Q[1]) % d == 0 for d in actQ)
    Kc = Kc1 and Kc2
    if Kc1: assert nXN == 0, '(K0)(i): X_N empty'
    if Kc2: assert nS0 == 0, '(K0)(ii): S_0 in N\'(B)'
    assert Kc or not K
    KP = (P[0] - P[1]) % m0 == 0; KQ = (Q[0] - Q[1]) % m0 == 0
    if KP or KQ: assert nS0 == 0, "Remark 2': half of (K) puts S_0 into N'(B)"
    if (KP or KQ) and not np.any(VC & NpC): assert nXN == 0 and tot <= 8974, "Remark 2'"
    if Kc:
        assert nXN == 0 and nS0 == 0, 'under (K0): X_N empty, S_0 in N\'(B)'
        assert tot <= 8974, ('Theorem 2 with (K0)', tot)
    if K:
        assert nXN == 0 and nS0 == 0, 'under (K): X_N empty, S_0 in N\'(B)'
        assert not np.any(ROO & ~Np & ~UC[iC]) and 2 * int((ROO & ~Np).sum()) <= 4 * nU
        assert nR <= 4 * nU + nS2 + nN
        assert tot <= 8974, ('Theorem 2', tot)
    if nN <= 288: assert tot <= 6006 + 2976, ('Theorem 3', tot)
    assert nS <= 272, 'T18 (R4): |S\'| <= 272'
    if splitC not in ((10, 2, 2), (9, 5)):
        assert nV <= 570
        if Kc2: assert tot <= 8966, ("Addendum 2'", tot)
        if nN <= 426: assert tot <= 8984, ('Theorem 3 (3)', tot)
        if Kc2: mx('bad outside F_0 under (K0)(ii), 3-split of C neither (10,2,2) nor (9,5)', tot)
    assert tot <= 9238
    key = 'K' if K else ('K0 only' if Kc else 'neither')
    if tot > BESTM.get(key, (0,))[0]: BESTM[key] = (tot, n, sorted(B), dict(U=nU, V=nV, NC=nNC, SC=nSC, XN=nXN, S0=nS0, S2=nS2, N=nN, splitC=splitC, III=nIII))
    if nXN + nS0 > BESTM.get(key + ' extras', (-1,))[0]: BESTM[key + ' extras'] = (nXN + nS0, n, sorted(B), dict(tot=tot, U=nU, V=nV, NC=nNC, SC=nSC, XN=nXN, S0=nS0, S2=nS2, N=nN, splitC=splitC, III=nIII))
    mx(key + ' bad outside F_0', tot); mx(key + ' U(C)', nU); mx(key + ' V(C)', nV); mx(key + ' S_2 outside N\'', nS2); mx(key + ' N\'(B)', nN)
    mx(key + ' S_2 + N\'', nS2 + nN); mx(key + ' X_N', nXN); mx(key + ' S_0 outside N\'', nS0); mx(key + ' X_N + S_0', nXN + nS0)
    mx(key + ' X_N + S_0 + S_2 + N\'', nXN + nS0 + nS2 + nN); mx(key + ' |S(C)|', nSC); mx(key + ' N\'(C)', nNC)
    if nSC: mx(key + ' S_2 + N\' when S(C) not empty', nS2 + nN); mx(key + ' bad outside F_0 when S(C) not empty', tot)
    if nN <= 288: mx(key + ' bad outside F_0 when N\'(B) <= 288', tot)
    mx(key + ' III outside F_0', nIII); mx(key + ' S\' (all of II outside F_0 and E)', nS)
    mx(key + ' V(C) meets N\'(C)', 2 * int((VC & NpC).sum()))
    return dict(Kc=Kc, act=act, tot=tot, R=nR, U=nU, V=nV, NC=nNC, SC=nSC, XN=nXN, S0=nS0, S2=nS2, N=nN, splitC=splitC, K=K, III=nIII, S=nS)
def crt_maker(qs):
    n = 1
    for q in qs: n *= q
    us = [(n // q) * pow(n // q, -1, q) for q in qs]
    return n, (lambda comp: sum(u * r for u, r in zip(us, comp)) % n)
FORCE_OPEN = False
def gen_open(rng):
    """kind 'open': the structures of the best multisets (T14's tree for the class of fourteen at level 2 or 3; modulo 5 and 7 the
    placements 'best', 'heavyC' or random pair by pair), and then ALWAYS one element of P or of Q (sometimes of both) redrawn modulo 5 or 7"""
    q3 = rng.choice([81, 243]); qs = [q3, 5, 7]; n, crt = crt_maker(qs)
    base = [3, 6, 9, 18, 0, 27, 54]
    if q3 == 243 and rng.random() < 0.5: base = [3 * x for x in base]
    comps = [[x] for x in base for _ in (0, 1)] + [[1 + 3 * rng.randrange(q3 // 3)]] * 2 + [[2 + 3 * rng.randrange(q3 // 3)]] * 2
    comps = [list(c) for c in comps]
    for p in (5, 7):
        mode = rng.choice(['best', 'heavyC', 'randslots'])
        if p == 5 and mode == 'best': c = [0, 0, 1, 1, 2, 2, 3]; rng.shuffle(c); slots = c + [4, 4]
        elif p == 5 and mode == 'heavyC': c = [1, 1, 2, 3, 4]; rng.shuffle(c); slots = [0, 0] + c + [rng.randrange(5), rng.randrange(5)]
        elif p == 7 and mode == 'best': c = [0, 0, 1, 2, 3, 4, 5]; rng.shuffle(c); slots = c + [6, 6]
        elif p == 7 and mode == 'heavyC': c = [0, 1, 2, 3, 4, 5, 6]; rng.shuffle(c); slots = c + [rng.randrange(7), rng.randrange(7)]
        else: slots = [rng.randrange(p) for _ in range(9)]
        for i in range(18): comps[i].append(slots[i // 2])
    i = rng.choice([15, 17]); j = rng.choice([1, 2]); comps[i][j] = (comps[i][j] + 1 + rng.randrange(qs[j] - 1)) % qs[j]
    if rng.random() < 0.4:
        j2 = rng.choice([1, 2]); comps[32 - i][j2] = (comps[32 - i][j2] + 1 + rng.randrange(qs[j2] - 1)) % qs[j2]
    L = [crt(c) for c in comps]
    return L[:14], L[14:16], L[16:18], n
def gen(rng):
    if FORCE_OPEN: return gen_open(rng)
    """a multiset (C, P, Q, n) of one of the families described in part 3 of the text"""
    q3 = rng.choice([27, 81, 81, 243]); others = rng.choice([[5, 7], [5, 7], [5, 7], [5], [25, 7], [5, 49], [5, 7, 11], [5, 11], [5, 13], [7, 11], [25], [5, 7, 13]])
    qs = [q3] + others; n, crt = crt_maker(qs)
    # the 3-parts of the seven "slots" of C (each slot two elements, or a random tree)
    kind3 = rng.choice(['T14', 'T14', 'T14deep', 'rand', 'randpairs', 'split'])
    if kind3 in ('T14', 'T14deep') and q3 >= 81:
        base = [3, 6, 9, 18, 0, 27, 54]
        if kind3 == 'T14deep' and q3 == 243: base = [3 * x for x in base]
        r3 = [x for x in base for _ in (0, 1)]
    elif kind3 == 'randpairs':
        r3 = [3 * rng.randrange(q3 // 3) for _ in range(7)]; r3 = [x for x in r3 for _ in (0, 1)]
    elif kind3 == 'split':
        sizes = rng.choice([(9, 5), (6, 6, 2), (6, 4, 4), (8, 4, 2), (10, 2, 2), (7, 7), (11, 3), (12, 2), (10, 4), (8, 6)])
        lev = rng.choice([3, 9]) if q3 >= 81 else 3
        r3 = []
        for t, sz in enumerate(sizes):
            for k in range(sz):
                top = 3 * lev * rng.randrange(max(1, q3 // (3 * lev)))
                if rng.random() < 0.6 and k % 2 == 1: r3.append(r3[-1])
                else: r3.append((lev * t + top) % q3)
        r3 = [x - x % 3 for x in r3]
        r3 = [(lev * t) % q3 + 3 * lev * 0 for t, sz in enumerate(sizes) for k in range(sz)] if rng.random() < 0.3 else r3
    else:
        r3 = [3 * rng.randrange(q3 // 3) for _ in range(14)]
    # the residues at the other prime powers, slot by slot (a slot = two consecutive elements of C; slots 7, 8 = P, Q)
    comps = [[r3[i]] for i in range(14)] + [[1 + 3 * rng.randrange(q3 // 3)] * 1 for _ in range(2)] + [[2 + 3 * rng.randrange(q3 // 3)] for _ in range(2)]
    if rng.random() < 0.8: comps[15] = list(comps[14])
    if rng.random() < 0.8: comps[17] = list(comps[16])
    for q in others:
        p = 5 if q % 5 == 0 else 7 if q % 7 == 0 else q
        mode = rng.choice(['best', 'heavyC', 'heavyC', 'rand', 'randslots', 'struct'])
        if p == 5 and mode == 'best':
            c = [0, 0, 1, 1, 2, 2, 3]; rng.shuffle(c); slots = c + [4, 4]
        elif p == 5 and mode == 'heavyC':
            # C one full group (4,4,2,2,2) with the two small 3-classes of the T14 tree (slots 0, 1) one class of four
            c = [1, 1, 2, 3, 4]; rng.shuffle(c); slots = [0, 0] + c + [rng.randrange(5), rng.randrange(5)]
        elif p == 7 and mode in ('best', 'heavyC'):
            c = [0, 0, 1, 2, 3, 4, 5] if mode == 'best' else [0, 1, 2, 3, 4, 5, 6]; rng.shuffle(c)
            slots = c + ([6, 6] if mode == 'best' else [rng.randrange(7), rng.randrange(7)])
        elif mode == 'struct':
            k = rng.choice([2, 3, 4, 5]) if p == 5 else rng.choice([3, 5, 7]); slots = [rng.randrange(k) for _ in range(9)]
        elif mode == 'randslots':
            slots = [rng.randrange(p) for _ in range(9)]
        else: slots = None
        for i in range(18):
            if slots is None: r = rng.randrange(q)
            else:
                r = slots[i // 2]
                if q > p: r = r + p * (rng.choice([0, 0, 1, 2]) if rng.random() < 0.3 else (i // 2) % (q // p))
            comps[i].append(r % q)
    # perturbations: a pair that is not congruent at some component
    u = rng.random()
    if u < 0.35:
        i = rng.choice([15, 17]); j = rng.randrange(1, len(qs)); comps[i][j] = rng.randrange(qs[j])
        if rng.random() < 0.4:
            j2 = rng.randrange(1, len(qs)); comps[32 - i][j2] = rng.randrange(qs[j2])
    elif u < 0.5:
        i = rng.randrange(14); j = rng.randrange(1, len(qs)); comps[i][j] = rng.randrange(qs[j])
    elif u < 0.6:
        i = rng.choice([15, 17]); comps[i][0] = comps[i][0] % 3 + 3 * rng.randrange(q3 // 3)
    L = [crt(c) for c in comps]
    return L[:14], L[14:16], L[16:18], n
if __name__ == '__main__':
    seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); t0 = time.time(); k = 0; nK = 0; nKc = 0; by_split = {}; mods = {}; nSCpos = 0
    if kind == 'open': FORCE_OPEN = True; kind = 'fam'
    if kind == 'fam':
        while time.time() - t0 < secs:
            C, P, Q, n = gen(rng)
            try: o = check(C, P, Q, n)
            except AssertionError as e:
                print('FAILURE', e, 'on Z_%d' % n, C, P, Q, flush=True); raise
            k += 1; nK += o['K']; nKc += o['Kc']; by_split[o['splitC']] = by_split.get(o['splitC'], 0) + 1; mods[n] = mods.get(n, 0) + 1; nSCpos += (o['SC'] > 0)
    else:
        for line in open(kind):
            if line.startswith('#') or not line.strip(): continue
            n, L = line.split(':'); n = int(n); L = [int(x) for x in L.split(',')]
            cl = {r: [b for b in L if b % 3 == r] for r in (0, 1, 2)}
            sizes = sorted(len(v) for v in cl.values())
            if sizes != [2, 2, 14]: continue
            big = [r for r in cl if len(cl[r]) == 14][0]
            L = [(b - big) % n for b in L]          # a translation: the class of fourteen becomes 0 mod 3
            C = [b for b in L if b % 3 == 0]; P = [b for b in L if b % 3 == 1]; Q = [b for b in L if b % 3 == 2]
            o = check(C, P, Q, n); k += 1; nK += o['K']; nKc += o['Kc']; by_split[o['splitC']] = by_split.get(o['splitC'], 0) + 1; mods[n] = mods.get(n, 0) + 1; nSCpos += (o['SC'] > 0)
            print('Z_%d %s: %s' % (n, sorted(L), o), flush=True)
    if FORCE_OPEN: kind = 'open (both pairs of T14-tree multisets, one or two elements of P, Q redrawn modulo 5 or 7)'
    print('seed %d kind %s: %d multisets with first split (14,2,2), %.0f seconds; every assertion passed' % (seed, kind, k, time.time() - t0))
    print('of them with (K): %d; with (K0): %d; with S(C) not empty: %d' % (nK, nKc, nSCpos))
    print('3-splits of the class of fourteen:', sorted(by_split.items(), key=lambda kv: -kv[1]))
    print('moduli:', sorted(mods.items()))
    for key in sorted(MAXV): print('largest met: %s = %d' % (key, MAXV[key]))
    for key in sorted(BESTM): print('the multiset with the largest [%s]: %s' % (key, BESTM[key]))
