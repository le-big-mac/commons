# Referee's own test of Lemma J1 (i)-(iv), Theorem J (J2), (J4) and Remark R of the text J.
# Written from the definitions; nothing of the author's programs is imported or read by this program.
# Every signing, every divisor M of n (not only L and L*), every occupied class modulo M.
# Exact: polynomials reduced modulo Phi_d over the integers.
import sys, random, itertools
from fractions import Fraction as F
from math import comb, gcd
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def primes_of(n):
    ps, p, x = [], 2, n
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ps.append(x)
    return ps

def polydivmod_exact(num, den):
    # integer polynomial division (den monic), coefficient lists low->high
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        qc = num[i + len(den) - 1]
        q[i] = qc
        for j, dc in enumerate(den):
            num[i + j] -= qc * dc
    assert all(x == 0 for x in num[len(den) - 1:])
    return q, num[:len(den) - 1]

_phi = {}
def cyclo(d):
    if d in _phi:
        return _phi[d]
    # Phi_d = (X^d - 1) / prod_{e | d, e < d} Phi_e
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num, rem = polydivmod_exact(num, cyclo(e))
            assert all(x == 0 for x in rem)
    _phi[d] = num
    return num

_vec = {}
def vecs(d):
    # row k: X^k mod Phi_d, as integer vector of length phi(d), k = 0..d-1
    if d in _vec:
        return _vec[d]
    ph = cyclo(d)
    deg = len(ph) - 1
    rows = []
    for k in range(d):
        p = [0] * k + [1]
        if len(p) > deg:
            _, r = polydivmod_exact(p, ph)
        else:
            r = p + [0] * (deg - len(p))
        r = r + [0] * (deg - len(r))
        rows.append(r)
    _vec[d] = np.array(rows, dtype=np.int64)
    return _vec[d]

_signs = {}
def signs(m):
    # 2^m x m matrix of +-1; row index e, element i has sign +1 if bit i of e is 0, else -1
    if m not in _signs:
        e = np.arange(2 ** m, dtype=np.int64)[:, None]
        i = np.arange(m, dtype=np.int64)[None, :]
        _signs[m] = 1 - 2 * ((e >> i) & 1)
    return _signs[m]

def bad_at(B, d):
    # boolean array over the 2^m signings: bad at d
    V = vecs(d)[[b % d for b in B], :]          # m x phi(d)
    S = signs(len(B)) @ V                       # 2^m x phi(d)
    return ~S.any(axis=1)

def values_of_decoration(Dp, M):
    # for each signing eta of the decoration Dp on Z_M: the set V_eta
    r = len(Dp)
    out = [set() for _ in range(2 ** r)]
    for d in divisors(M):
        if r == 0:
            out[0].add(0)
            continue
        V = vecs(d)[[b % d for b in Dp], :]
        Q = signs(r) @ V                        # 2^r x phi(d): Q_eta(zeta_d) in the basis 1, X, ...
        isint = ~Q[:, 1:].any(axis=1) if Q.shape[1] > 1 else np.ones(2 ** r, dtype=bool)
        for e in np.nonzero(isint)[0]:
            out[int(e)].add(-int(Q[e, 0]))
    return out

def fully_live(B, d):
    # definition of quarter/two, part 1
    ps = primes_of(d)
    g = 1
    for p in ps:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        bb = b % d
        c = bb % d0
        cells.setdefault(c, []).append((bb - c) // d0 % g)
    for p in ps:
        if not any(len(set(k % p for k in ks)) == p for ks in cells.values()):
            return False
    return True

S_A = F(9271, 10 ** 6)
S_B = F(182174603146, 10 ** 12)
def c(h):
    return F(comb(h, h // 2), 2 ** h)

stats = dict(multisets=0, pairs_MX=0, pairs_MX_properM=0, pairs_class_not0=0, pairs_h1=0, pairs_hm=0,
             pairs_class_spread=0, pairs_rep_in_D=0, nonzero_N=0, nonzero_NM_properM=0, odd_m=0, even_m=0,
             J2_checks=0, J4_checks=0, R_checks=0, R_Lstar_smaller=0, eq_iv=0, max_ratio_J2=F(0), max_ratio_J4=F(0),
             max_Ksame_no3=F(0), max_Ksame_all=F(0), odd_bound_would_fail=0, odd_nonzero=0, sets_no_repeat=0)

def check(B, n):
    m = len(B)
    N = 2 ** m
    stats['multisets'] += 1
    stats['even_m' if m % 2 == 0 else 'odd_m'] += 1
    if len(set(B)) == m:
        stats['sets_no_repeat'] += 1
    sg = signs(m)
    tot = sg.sum(axis=1)
    F0 = (tot == 0)
    bad = {d: bad_at(B, d) for d in divisors(n)}
    assert np.array_equal(bad[1], F0)
    L = n
    while L % 3 == 0:
        L //= 3
    oddfail = [False]
    for M in divisors(n):
        BadM = np.zeros(N, dtype=bool)
        for d in divisors(M):
            BadM |= bad[d]
        NM = BadM & ~F0
        nNM = int(NM.sum())
        nBadM = int(BadM.sum())
        classes = {}
        for i, b in enumerate(B):
            classes.setdefault(b % M, []).append(i)
        for x, H in classes.items():
            h = len(H)
            Didx = [i for i in range(m) if i not in H]
            r = m - h
            Dp = [(B[i] - x) % M for i in Didx]
            Vs = values_of_decoration(Dp, M)
            # the part eta of every signing on D, and T
            eta = np.zeros(N, dtype=np.int64)
            for j, i in enumerate(Didx):
                eta |= ((np.arange(N) >> i) & 1) << j
            T = sg[:, H].sum(axis=1)
            v1 = -sg[:, Didx].sum(axis=1) if r else np.zeros(N, dtype=np.int64)
            # (i), (ii) signing by signing
            table = np.zeros((2 ** r, 2 * m + 1), dtype=bool)
            for q in range(2 ** r):
                for v in Vs[q]:
                    table[q, v + m] = True
            pred_bad = table[eta, T + m]
            assert np.array_equal(pred_bad, BadM), ("(i)", B, n, M, x)
            assert np.array_equal(T == v1, F0), ("(ii)", B, n, M, x)
            for e in range(0, N, max(1, N // 64)):
                assert int(v1[e]) in Vs[int(eta[e])]
            # (iii)
            s1 = s2 = 0
            cnt_same = 0
            for q in range(2 ** r):
                if r:
                    vv1 = -int(signs(r)[q].sum())
                else:
                    vv1 = 0
                assert vv1 in Vs[q]
                for v in Vs[q]:
                    assert abs(v) <= r
                    t = comb(h, (h + v) // 2) if (h + v) % 2 == 0 and abs(v) <= h else 0
                    s2 += t
                    if v != vv1:
                        s1 += t
                    if (v - r) % 2 == 0:
                        cnt_same += 1
            assert s1 == nNM and s2 == nBadM, ("(iii)", B, n, M, x)
            Ksame = F(cnt_same, 2 ** r)
            stats['pairs_MX'] += 1
            if M not in (1, n, L):
                stats['pairs_MX_properM'] += 1
                if nNM:
                    stats['nonzero_NM_properM'] += 1
            if x != 0:
                stats['pairs_class_not0'] += 1
            if h == 1:
                stats['pairs_h1'] += 1
            if h == m:
                stats['pairs_hm'] += 1
            if len(set(B[i] for i in H)) > 1:
                stats['pairs_class_spread'] += 1
            if len(set(Dp)) < len(Dp):
                stats['pairs_rep_in_D'] += 1
            stats['max_Ksame_all'] = max(stats['max_Ksame_all'], Ksame - 1)
            if M % 3 != 0:
                stats['max_Ksame_no3'] = max(stats['max_Ksame_no3'], Ksame - 1)
                assert Ksame - 1 < S_A, ("Theorem V (a) on a decoration met", Dp, M)
            assert Ksame - 1 <= S_B, ("Theorem V (b) on a decoration met", Dp, M)
            if m % 2 == 0:
                # (iv)
                lhs1, rhs1 = nNM, c(h) * (Ksame - 1) * N
                lhs2, rhs2 = nBadM, c(h) * Ksame * N
                assert lhs1 <= rhs1 and lhs2 <= rhs2, ("(iv)", B, n, M, x)
                if lhs1 == rhs1 and lhs1 > 0:
                    stats['eq_iv'] += 1
                if M % 3 != 0:
                    assert nNM < S_A * c(h) * N, ("(J2)", B, n, M, x)
                    stats['J2_checks'] += 1
                    stats['max_ratio_J2'] = max(stats['max_ratio_J2'], F(nNM) / (S_A * c(h) * N))
                if M == n:
                    assert nBadM < F(1182175, 10 ** 6) * c(h) * N, ("(J4)", B, n, x)
                    stats['J4_checks'] += 1
                    stats['max_ratio_J4'] = max(stats['max_ratio_J4'], F(nBadM) / (F(1182175, 10 ** 6) * c(h) * N))
            elif M == L:
                # odd m: would (J2) hold?
                if nNM >= S_A * c(h) * N:
                    oddfail[0] = True
        if M == L:
            if nNM:
                stats['nonzero_N'] += 1
                if m % 2 == 1:
                    stats['odd_nonzero'] += 1
    if oddfail[0]:
        stats['odd_bound_would_fail'] += 1
    elif m % 2 == 1:
        BL = np.zeros(N, dtype=bool)
        for d in divisors(L):
            BL |= bad[d]
        nn = int((BL & ~F0).sum())
        if nn and stats.get('printed', 0) < 6:
            stats['printed'] = stats.get('printed', 0) + 1
            cl = {}
            for b in B:
                cl[b % L] = cl.get(b % L, 0) + 1
            hmax = max(cl.values())
            print("  odd m, N' nonempty, bound of (J2) not exceeded: n=%d m=%d B=%s |N'|=%d largest class modulo L: %d, 0.009271*c_h*2^m = %.3f" % (
                n, m, sorted(B), nn, hmax, float(S_A * c(hmax) * N)))
    # Remark R
    live = [d for d in divisors(L) if d > 1 and fully_live(B, d)]
    Ls = 1
    for d in live:
        Ls = Ls * d // gcd(Ls, d)
    BadL = np.zeros(N, dtype=bool)
    for d in divisors(L):
        BadL |= bad[d]
    BadLs = np.zeros(N, dtype=bool)
    for d in divisors(Ls):
        BadLs |= bad[d]
    BadLive = np.zeros(N, dtype=bool)
    for d in live:
        BadLive |= bad[d]
    assert np.array_equal(BadL & ~F0, BadLs & ~F0), ("Remark R", B, n)
    assert np.array_equal(BadL & ~F0, BadLive & ~F0), ("Remark R, fully live", B, n)
    # the statement of quarter/two's Lemma 2 for every divisor e of n: bad at e => bad at 1 or at a fully live d | e
    for e in divisors(n):
        cov = F0.copy()
        for d in divisors(e):
            if d > 1 and fully_live(B, d):
                cov |= bad[d]
        assert not (bad[e] & ~cov).any(), ("descent inside e", B, n, e)
    stats['R_checks'] += 1
    if Ls < L:
        stats['R_Lstar_smaller'] += 1

def gen(rng, n, m, kind):
    L = n
    while L % 3 == 0:
        L //= 3
    if kind == 'random':
        return [rng.randrange(n) for _ in range(m)]
    if kind == 'set':
        return rng.sample(range(n), m) if m <= n else None
    if kind == 'heavyclass':
        # a heavy class modulo a divisor M > 1 of n at a residue x != 0, spread over lifts; first layer of a prime p of M around it
        Ms = [d for d in divisors(n) if d > 1]
        M = rng.choice(Ms)
        p = rng.choice(primes_of(M))
        x = rng.randrange(1, M)
        lifts = [x + M * t for t in range(n // M)]
        rest = []
        step = M // p
        reps = rng.choice([1, 2])
        for t in range(1, p):
            for _ in range(reps):
                rest.append((x + step * t + M * rng.randrange(n // M)) % n)
        if len(rest) >= m:
            return None
        B = [rng.choice(lifts) for _ in range(m - len(rest))] + rest
        return B
    if kind == 'heavyelement':
        x = rng.randrange(n)
        p = rng.choice(primes_of(n))
        rest = []
        reps = rng.choice([1, 2])
        for t in range(1, p):
            for _ in range(reps):
                rest.append((x + (n // p) * t) % n)
        if len(rest) >= m:
            return None
        return [x] * (m - len(rest)) + rest
    if kind == 'lists':
        p = rng.choice([q for q in primes_of(n) if q != 3] or primes_of(n))
        if m < p:
            return None
        # every class modulo p occupied, even numbers when possible, random lifts
        sizes = [1] * p
        for _ in range(m - p):
            sizes[rng.randrange(p)] += 1
        B = []
        for t, sz in enumerate(sizes):
            for _ in range(sz):
                B.append((t + p * rng.randrange(n // p)) % n)
        return B
    if kind == 'doubled':
        if m % 2:
            return None
        half = [rng.randrange(n) for _ in range(m // 2)]
        return half + half
    if kind == 'allequal':
        x = rng.randrange(n)
        return [x] * m
    raise ValueError(kind)

def main():
    seed = int(sys.argv[1])
    per = int(sys.argv[2])
    rng = random.Random(seed)
    # the example of Remark J6 (a)
    B = [0, 1, 2, 3, 4]
    N5 = bad_at(B, 5) & ~(signs(5).sum(axis=1) == 0)
    print("J6 (a): one element in each class modulo 5: |N'| =", int(N5.sum()),
          "; the signings:", [signs(5)[e].tolist() for e in np.nonzero(N5)[0]])
    assert int(N5.sum()) == 2
    moduli = [5, 7, 9, 15, 21, 25, 35, 45, 49, 55, 75, 105, 175, 225]
    kinds = ['random', 'set', 'heavyclass', 'heavyelement', 'lists', 'doubled', 'allequal']
    sizes = [int(t) for t in sys.argv[3].split(',')]
    if len(sys.argv) > 4:
        moduli = [int(t) for t in sys.argv[4].split(',')]
    print("seed", seed, "per", per, "sizes", sizes, "moduli", moduli)
    for n in moduli:
        for m in sizes:
            for kind in kinds:
                k = per if kind != 'allequal' else 1
                for _ in range(k):
                    B = gen(rng, n, m, kind)
                    if B is None:
                        continue
                    rng.shuffle(B)
                    check(B, n)
    for key in stats:
        v = stats[key]
        if isinstance(v, F):
            print("%s = %s = %.6f" % (key, v, float(v)))
        else:
            print("%s = %d" % (key, v))
    print("NO FAILURE of any assertion")

main()
