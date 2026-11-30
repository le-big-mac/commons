# rf_test.py SEED SECONDS : exact counts on multisets of twenty-one elements built against Lemma C21, Lemma D21,
# Lemma E21 and Theorem O; every clause named in the last line is asserted in every multiset of its kind.
import sys, time, random
import numpy as np
from rf_cnt import *
from rf_lib2 import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
C21 = Counter(21); C20 = Counter(20)
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]

def digits_structure(sizes, p, rng, order):
    """residues modulo p for the 21 positions in 'order': classes of the given sizes get different residues"""
    res = rng.sample(range(p), len(sizes)); out = {}; k = 0
    for s, r in zip(sizes, res):
        for _ in range(s): out[order[k]] = r; k += 1
    return [out[i] for i in range(21)]

def gen(kind):
    idx = list(range(21))
    # the primes and their exponents
    e3 = rng.choice([1, 1, 1, 2]); e5 = rng.choice([1, 1, 1, 2]); e7 = rng.choice([1, 1, 2])
    others = [q for q in (11, 13, 17, 19) if rng.random() < rng.choice([0.2, 0.6, 1.0])]
    if e3 + e5 + e7 > 4: others = others[:2]
    mods = []; res = []
    def put(p, e, sizes, order):
        # structure at level i (i <= e); below it all equal; above it random or equal digits
        i = rng.randint(1, e); col = [0] * 21
        low = rng.randrange(p ** (i - 1)) if i > 1 else 0
        dg = digits_structure(sizes, p, rng, order)
        for j in range(21): col[j] = low + dg[j] * p ** (i - 1)
        if i < e:
            style = rng.choice(['same', 'rand', 'two'])
            for j in range(21):
                top = 0 if style == 'same' else (rng.randrange(p) if style == 'rand' else rng.choice([0, 1]))
                col[j] += top * p ** i
        mods.append(p ** e); res.append(col)
    # orders: which elements are the single ones.  S_3, S_5 mostly inside the class of thirteen modulo 7.
    o7 = idx[:]; rng.shuffle(o7)            # first 13: T_7, next 3: V, last 5: single
    T7 = o7[:13]; rest7 = o7[13:]
    def order_with_singles(k, inside_prob):
        if rng.random() < inside_prob: S = rng.sample(T7, k)
        else: S = rng.sample(idx, k)
        return [j for j in idx if j not in S] + S
    if kind == 'c133':
        put(3, e3, [19, 1, 1], order_with_singles(2, 0.7)); put(5, e5, [17, 1, 1, 1, 1], order_with_singles(4, 0.8)); put(7, e7, [13, 3, 1, 1, 1, 1, 1], o7)
    elif kind == 'c133no3':
        sz = rng.choice([[17, 3, 1], [15, 3, 3], [21], [18, 2, 1], [19, 2], [9, 7, 5]])
        o = idx[:]; rng.shuffle(o)
        if len(sz) > 1: put(3, e3, sz, o)
        put(5, e5, [17, 1, 1, 1, 1], order_with_singles(4, 0.8)); put(7, e7, [13, 3, 1, 1, 1, 1, 1], o7)
    elif kind == 'o3other':
        sz = rng.choice([[11, 5, 1, 1, 1, 1, 1], [11, 5, 1, 1, 1, 1, 1], [9, 7, 1, 1, 1, 1, 1], [11, 3, 3, 1, 1, 1, 1], [12, 4, 1, 1, 1, 1, 1], [14, 2, 1, 1, 1, 1, 1], [9, 5, 3, 1, 1, 1, 1], [13, 2, 2, 1, 1, 1, 1], [5, 4, 4, 2, 2, 2, 2], [3] * 7, [13, 4, 1, 1, 1, 1], [16, 1, 1, 1, 1, 1], [21]])
        put(3, e3, [19, 1, 1], order_with_singles(2, 0.7)); put(5, e5, [17, 1, 1, 1, 1], order_with_singles(4, 0.8))
        if len(sz) > 1: put(7, e7, sz, o7)
    elif kind == 'o2':
        sz5 = rng.choice([[15, 3, 1, 1, 1], [15, 3, 1, 1, 1], [13, 5, 1, 1, 1], [16, 2, 1, 1, 1], [5, 4, 4, 4, 4], [7, 4, 4, 4, 2], [13, 2, 2, 2, 2], [18, 1, 1, 1], [21]])
        sz7 = rng.choice([[15, 1, 1, 1, 1, 1, 1], [15, 1, 1, 1, 1, 1, 1], [13, 3, 1, 1, 1, 1, 1], [5, 4, 4, 2, 2, 2, 2]])
        o = idx[:]; rng.shuffle(o)
        put(3, e3, [19, 1, 1], order_with_singles(2, 0.7))
        if len(sz5) > 1: put(5, e5, sz5, o)
        put(7, e7, sz7, o7)
    for q in others:
        style = rng.choice(['single', 'single', 'near', 'rand', 'few'])
        if style == 'single':
            S = rng.sample(idx, q - 1) if rng.random() < 0.5 else (rng.sample(T7, min(q - 1, 13)) + rng.sample(rest7, max(0, q - 1 - 13)))
            S = S[:q - 1]; o = [j for j in idx if j not in S] + S
            col = digits_structure([22 - q] + [1] * (q - 1), q, rng, o)
        elif style == 'near':
            k = rng.randint(2, min(q - 1, 12)); o = idx[:]; rng.shuffle(o)
            col = digits_structure([21 - k] + [1] * k, q, rng, o)
        elif style == 'rand': col = [rng.randrange(q) for _ in idx]
        else:
            vals = rng.sample(range(q), rng.randint(1, 3)); col = [rng.choice(vals) for _ in idx]
        mods.append(q); res.append(col)
    n = 1
    for m in mods: n *= m
    B = [crt([col[j] for col in res], mods) for j in idx]
    return B, n

def pic_changed():
    n = 4849845; B = PIC[:]
    for _ in range(rng.randint(1, 3)):
        j = rng.randrange(21); p = rng.choice([3, 5, 7, 7, 7, 11, 13, 17, 19]); k = rng.randrange(21)
        mods = [3, 5, 7, 11, 13, 17, 19]; r = [B[j] % q for q in mods]; r[mods.index(p)] = B[k] % p if rng.random() < 0.7 else rng.randrange(p)
        B[j] = crt(r, mods)
    return B, n

def eta_into(S, SD, Y, u1, u2):
    """Lemma D21, signing by signing: eta(eps) = (eps on C, -eps(u_1) at u_1) lies in N'(D) for every eps of Y"""
    ND = SD.Nprime(); ids = np.flatnonzero(Y); m = 21
    if ids.size == 0: return True
    eps = np.ones((ids.size, m), dtype=np.int8)
    for j in range(m - 1): eps[:, j] = 1 - 2 * ((ids >> j) & 1)
    assert (eps[:, u1] == eps[:, u2]).all()
    keep = [j for j in range(m) if j != u2]
    eta = eps[:, keep].copy(); eta[:, keep.index(u1)] *= -1
    eta *= eta[:, -1:]                                   # last sign +
    di = np.zeros(ids.size, dtype=np.int64)
    for j in range(19): di |= ((eta[:, j] == -1).astype(np.int64) << j)
    return bool(ND[di].all()) and len(set(di.tolist())) == ids.size

stat = {}; big = {}
def mx(k, v): big[k] = max(big.get(k, v), v)
kinds = ['c133', 'c133', 'c133', 'c133no3', 'o3other', 'o3other', 'o2', 'pic']
nall = 0
while time.time() - t0 < secs:
    kind = rng.choice(kinds)
    B, n = pic_changed() if kind == 'pic' else gen(kind)
    S = Sets(B, n, C21); cnt = S.total; nall += 1
    case, s3, s5, s7 = classify(B, n)
    stat[(kind, case)] = stat.get((kind, case), 0) + 1
    assert cnt <= 248462, ("ABOVE 248462", cnt, n, B)
    if case != 'M': assert cnt <= 245760, ("OUTSIDE M ABOVE 245760", cnt, n, B)
    mx('count ' + case, cnt)
    if case == 'O1': assert cnt <= 215998, (cnt, n, B)
    if case == 'O2': assert cnt <= 239762, (cnt, n, B)
    N = S.N(); N7 = S.Nq(7); N5 = S.Nq(5)
    assert 2 * int(N.sum()) <= 62838
    if s5 is not None: assert 2 * int(N5.sum()) == 48620
    else: assert 2 * int(N5.sum()) <= 38610
    l, cl7 = struct7(B, n)
    is133 = cl7 is not None and [len(v) for v in cl7] == [13, 3, 1, 1, 1, 1, 1]
    if s5 is not None and is133:
        # Lemma C21 (a), whatever the 3-split
        pure = S.sets.get(7 ** l)
        assert pure is not None and bool((N7 == pure).all()) and 2 * int(N7.sum()) == 10296, ("C21 (a)", n, B)
        stat['C21 (a) asserted'] = stat.get('C21 (a) asserted', 0) + 1
        T7 = set(cl7[0]); T5 = set(s5[1]); S5 = set(s5[2])
        bs = list(range(21)) if rng.random() < 0.4 else ([s3[2][1]] if s3 is not None else [rng.randrange(21)])
        if len(bs) == 21: stat['C21 (b) for every b'] = stat.get('C21 (b) for every b', 0) + 1
        for b in bs:
            D = B[:b] + B[b + 1:]; SD = Sets(D, n, C20)
            d5 = 2 * int(SD.Nq(5).sum()); d7 = 2 * int(SD.Nq(7).sum()); dn = 2 * int(SD.Nprime().sum())
            assert d5 == 0, ("N_5(D)", n, B, b)
            assert d7 <= 756, ("N_7(D)", d7, n, B, b)
            if b not in T7: assert d7 == 0, ("N_7(D) with b outside the class of thirteen", d7, n, B, b)
            if not (b in T7 and b in T5 and S5 <= T7): assert d7 == 0, ("sharper", d7, n, B, b)
            assert dn <= 876, ("N'(D)", dn, n, B, b)
            mx('N_7(D) C21', d7); mx("N'(D) C21", dn)
            stat['D counted under C21'] = stat.get('D counted under C21', 0) + 1
    if s3 is not None:
        j0, Cc, (u1, u2) = s3
        X = S.sets.get(3 ** j0); assert X is not None and 2 * int(X.sum()) == 184756
        bad = S.bad(); Y = bad & ~X & ~N
        D = B[:u2] + B[u2 + 1:]; SD = Sets(D, n, C20); nd = 2 * int(SD.Nprime().sum())
        assert 2 * int(Y.sum()) <= nd and cnt <= 184756 + 2 * int(N.sum()) + nd
        # Y as the text defines it: bad at 3^j0 * e, e > 1 prime to 3, outside X
        Ydef = S.union(lambda d, fac: d % 3 ** j0 == 0 and d % 3 ** (j0 + 1) != 0 and d > 3 ** j0) & ~X
        assert bool((bad == (X | N | Ydef)).all())
        assert eta_into(S, SD, Ydef, u1, u2), ("eta not into N'(D)", n, B)
        assert nd <= 2178; mx("N'(D) any", nd)
        stat['D21 asserted'] = stat.get('D21 asserted', 0) + 1
        if s5 is not None:
            assert 2 * int(SD.Nq(5).sum()) == 0 and nd <= 1052; mx("N'(D) B heavy at 5", nd)
            if n % 7 != 0: assert nd <= 120
        if n % 5 != 0: assert nd <= 128
        if case == 'O3o':
            assert 2 * int(N7.sum()) <= 9320 and cnt <= 244960, (cnt, n, B)
            mx('N_7 in O3 other', 2 * int(N7.sum()))
            if 2 * int(N7.sum()) > 9240 or cnt > 244880: stat['LEAD FAILS (9240 / 244880)'] = stat.get('LEAD FAILS (9240 / 244880)', 0) + 1
        if case == 'O3c': assert cnt <= 245760
print("seed %d, %d s: multisets of twenty-one elements counted exactly: %d" % (seed, int(time.time() - t0), nall))
print("  by (family, case):", sorted(stat.items(), key=str))
print("  the largest met:", sorted(big.items()))
print("  ASSERTED: count <= 248462; outside M <= 245760; O1 <= 215998; O2 <= 239762; O3 other <= 244960 with |N_7| <= 9320; |N| <= 62838; |N_5| = 48620 if heavy at 5, <= 38610 if not; Lemma C21 (a): N_7(B) = the set bad at 7^l, 10296 signings, whatever the 3-split; (b): N_5(D) empty, |N_7(D)| <= 756, empty unless b in T_7 (and unless b in T_7 and T_5 with S_5 inside T_7), |N'(D)| <= 876; Lemma D21: |X| = 184756, Bad = X u N u Y, eta maps Y one-to-one into N'(D) signing by signing, |N'(D)| <= 2178; Lemma E21 for D = B less u_2: N_5(D) empty, |N'(D)| <= 1052; <= 128 on moduli prime to 5, <= 120 on moduli prime to 7 if heavy at 5")
