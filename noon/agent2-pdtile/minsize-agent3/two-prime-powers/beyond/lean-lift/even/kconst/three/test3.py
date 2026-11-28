"""Tests of result.md for p = 3, by exact counts over all signings of each decoration (integers, fractions).

For a decoration D on Z_(3^a) the program checks
 L0   Lemma 0: the tree description of the levels (top classes equal; earlier top classes flat; rho_i) against the
      direct criterion on class sums, and K_same, K_other computed from the set R(D) against kmult.analyse
      (division by the cyclotomic polynomial, from the definition);
 REC  the recursion step with the true constants of the inner decoration D0' (multiples of 3, divided by 3):
        K_same(D) - 1 <= P(A_e) + (K_same(D0') - 1) P(Z) + K_same(D0') P(Y_e) + K_other(D0') P(Y_o)
        K_other(D)    <= P(A_o) + K_other(D0') (P(Z) + P(Y_e)) + K_same(D0') P(Y_o);
 TH   K_same(D) <= 7/6 and K_other(D) <= 1/2 (Theorem 1), and the two right sides above with 1/6, 1/2 in place of
      the constants of D0' are <= 1/6 and <= 1/2;
 EE   when both top classes of the first layer have even sizes: X_t <= xi(n_t) (the quoted Theorem B),
      for i <= delta_t: flat_i(T_t) iff s_t = 0, h_t <= min(1/4, c_n) (Lemma 3), P(Z) <= c1 c2 + X1 X2,
      P(Y) <= h_1 X_2 + X_1 z_2 + X_1 X_2 (delta_1 <= delta_2; Lemma 4), and Phi(n1, n2) >= the left side.
usage: test3.py mode seed count      modes: z9 (exhaustive on Z_9, sizes <= count), z27 (exhaustive on Z_27),
       rnd (random on Z_27, Z_81), shaped (first layers with spread top classes on Z_81 over chains)
"""
import sys, itertools, random
from fractions import Fraction as F
from math import comb
import numpy as np
from kmult import analyse
from ineq3 import c as cc, xi, Phi

_E = {}


def signs(r):
    if r not in _E:
        idx = np.arange(1 << r, dtype=np.int64)
        _E[r] = (1 - 2 * ((idx[:, None] >> np.arange(r)) & 1)).astype(np.int64)
    return _E[r]


def class_sums(E, res, idxs, mod):
    M = np.zeros((len(idxs), mod), dtype=np.int64)
    for j, k in enumerate(idxs):
        M[j, res[k] % mod] = 1
    return E[:, idxs] @ M


def flat(E, res, idxs, i):
    """the sub-multiset idxs is bad at 3^i: every class mod 3^(i-1) has three equal subclass sums mod 3^i"""
    n = E.shape[0]
    if not idxs:
        return np.ones(n, dtype=bool)
    S = class_sums(E, res, idxs, 3 ** i).reshape(n, 3, 3 ** (i - 1))     # residue x = t*3^(i-1) + c  ->  [t, c]
    return np.all((S[:, 0, :] == S[:, 1, :]) & (S[:, 1, :] == S[:, 2, :]), axis=1)


def val3(b, a):
    """3-adic valuation of the residue b mod 3^a, capped at a"""
    b %= 3 ** a
    if b == 0:
        return a
    v = 0
    while b % 3 == 0:
        b //= 3; v += 1
    return v


def Rset(res, a):
    """for every signing: list of (exists_i, rho_i), i = 1..a, by the direct criterion on the class sums of D"""
    r = len(res); E = signs(r); n = E.shape[0]
    allidx = list(range(r))
    tot = E.sum(axis=1)
    out = []
    for i in range(1, a + 1):
        S = class_sums(E, res, allidx, 3 ** i).reshape(n, 3, 3 ** (i - 1))
        ok = S[:, 1, 0] == S[:, 2, 0]
        if i > 1:
            ok &= np.all((S[:, 0, 1:] == S[:, 1, 1:]) & (S[:, 1, 1:] == S[:, 2, 1:]), axis=1)
        w = S[:, 1, 0]
        v = w - S[:, 0, 0]              # v_(3^i);  v_1 = -tot
        d = v + tot
        assert np.all(d[ok] % 3 == 0)
        out.append((ok, d // 3))
    return out


def Rset_tree(res, a):
    """the same by Lemma 0: top classes T_(j,t) = {b : v_3(b) = j-1, b/3^(j-1) = t mod 3}"""
    r = len(res); E = signs(r); n = E.shape[0]
    top = {}
    for k, b in enumerate(res):
        v = val3(b, a)
        if v < a:
            t = ((b % 3 ** a) // 3 ** v) % 3
            top.setdefault((v + 1, t), []).append(k)
    s = {key: E[:, idxs].sum(axis=1) for key, idxs in top.items()}
    zero = np.zeros(n, dtype=np.int64)
    out = []
    for i in range(1, a + 1):
        s1 = s.get((i, 1), zero); s2 = s.get((i, 2), zero)
        ok = s1 == s2
        acc = zero.copy()
        for (j, t), idxs in top.items():
            if j < i:
                ok = ok & flat(E, res, idxs, i)
                acc = acc + s[(j, t)]
        assert np.all(acc[ok] % 3 == 0)
        out.append((ok, s1 + acc // 3))
    return out


def K_from_R(R, n):
    """(K_same, K_other) = expected number of distinct even / odd values in {0} u {rho_i : E_i}"""
    same = n; other = 0
    seen = [np.zeros(n, dtype=np.int64)]
    seen_ok = [np.ones(n, dtype=bool)]
    for ok, rho in R:
        new = ok.copy()
        for o2, r2 in zip(seen_ok, seen):
            new &= ~(o2 & (r2 == rho))
        same += int((new & (rho % 2 == 0)).sum()); other += int((new & (rho % 2 != 0)).sum())
        seen.append(rho); seen_ok.append(ok)
    return F(same, n), F(other, n)


counts = {}


def cnt(k, x=1):
    counts[k] = counts.get(k, 0) + x


A6 = F(1, 6); B2 = F(1, 2)


def test(res, a):
    L = 3 ** a
    res = [b % L for b in res]
    r = len(res); E = signs(r); n = E.shape[0]
    R = Rset(res, a)
    Rt = Rset_tree(res, a)
    for (ok, rho), (ok2, rho2) in zip(R, Rt):
        assert np.array_equal(ok, ok2), ("L0 events", res, a)
        assert np.array_equal(rho[ok], rho2[ok]), ("L0 rho", res, a)
    ks, ko = K_from_R(R, n)
    ks0, ko0, _ = analyse(L, [(b, 1) for b in res])
    assert (ks, ko) == (ks0, ko0), ("L0 K", res, a, ks, ko, ks0, ko0)
    cnt('L0')
    assert ks <= 1 + A6 and ko <= B2, ("TH", res, a, ks, ko)
    cnt('TH')
    if ks == 1 + A6:
        cnt('TH equality K_same = 7/6')
    if ko == B2:
        cnt('TH equality K_other = 1/2')
    if a < 1:
        return ks, ko
    # first layer
    T = {t: [k for k, b in enumerate(res) if b % 3 == t] for t in (0, 1, 2)}
    s1 = E[:, T[1]].sum(axis=1); s2 = E[:, T[2]].sum(axis=1)
    fl = {t: {i: flat(E, res, T[t], i) for i in range(2, a + 1)} for t in (1, 2)}
    Jany = np.zeros(n, dtype=bool)
    for i in range(2, a + 1):
        Jany |= fl[1][i] & fl[2][i]
    assert np.all((s1 + s2)[Jany] % 3 == 0)
    g = (s1 + s2) // 3
    Ae = (s1 == s2) & (s1 % 2 == 0) & (s1 != 0)
    Ao = (s1 == s2) & (s1 % 2 != 0)
    Z = Jany & (s1 + s2 == 0)
    Ye = Jany & (g % 2 == 0) & (s1 + s2 != 0)
    Yo = Jany & (g % 2 != 0)
    pr = lambda ev: F(int(ev.sum()), n)
    res0 = [(b // 3) for b in res if b % 3 == 0]
    if res0:
        R0 = Rset(res0, a - 1)
        k0s, k0o = K_from_R(R0, 1 << len(res0))
    else:
        k0s, k0o = F(1), F(0)
    lhsI = pr(Ae) + (k0s - 1) * pr(Z) + k0s * pr(Ye) + k0o * pr(Yo)
    lhsII = pr(Ao) + k0o * (pr(Z) + pr(Ye)) + k0s * pr(Yo)
    assert ks - 1 <= lhsI and ko <= lhsII, ("REC", res, a, ks, ko, lhsI, lhsII)
    cnt('REC')
    if ks - 1 == lhsI and ko == lhsII:
        cnt('REC with equality in both')
    capI = pr(Ae) + A6 * pr(Z) + (1 + A6) * pr(Ye) + B2 * pr(Yo)
    capII = pr(Ao) + B2 * (pr(Z) + pr(Ye)) + (1 + A6) * pr(Yo)
    assert capI <= A6 and capII <= B2, ("TH step", res, a, capI, capII)
    n1, n2 = len(T[1]), len(T[2])
    kind = 'EE' if n1 % 2 == 0 and n2 % 2 == 0 else ('OO' if n1 % 2 and n2 % 2 else 'EO')
    cnt('first layer of type ' + kind)
    if capI == A6:
        cnt('TH step (I) with equality, type ' + kind + (' (first layer empty)' if n1 + n2 == 0 else ''))
    if kind != 'EE':
        return ks, ko
    X = {}; z = {}; h = {}; delta = {}
    for t, st in ((1, s1), (2, s2)):
        any_t = np.zeros(n, dtype=bool)
        for i in range(2, a + 1):
            any_t |= fl[t][i]
        X[t] = pr(any_t & (st != 0)); z[t] = pr(any_t & (st == 0))
        if T[t]:
            d = 1
            while d < a and len({res[k] % 3 ** (d + 1) for k in T[t]}) == 1:
                d += 1
            delta[t] = d
            for i in range(2, d + 1):
                assert np.array_equal(fl[t][i], st == 0), ("delta", res, a, t, i)
            H = np.zeros(n, dtype=bool)
            for i in range(d + 1, a + 1):
                H |= fl[t][i]
            h[t] = pr(H & (st == 0))
            assert pr(H & (st != 0)) == X[t]
            assert h[t] <= min(F(1, 4), cc(len(T[t]))), ("Lemma 3", res, a, t, h[t])
        else:
            delta[t] = 10 ** 6; h[t] = F(0)
        assert X[t] <= xi(len(T[t])), ("Theorem B", res, a, t, X[t])
        if X[t] > 0:
            cnt('EE top classes with X > 0')
    c1, c2 = cc(n1), cc(n2)
    assert z[1] <= c1 and z[2] <= c2
    assert pr(Z) <= c1 * c2 + X[1] * X[2], ("Z", res, a)
    Y = Jany & (s1 + s2 != 0)
    if delta[1] <= delta[2]:
        bound = h[1] * X[2] + X[1] * z[2] + X[1] * X[2]
    else:
        bound = z[1] * X[2] + X[1] * h[2] + X[1] * X[2]
    assert pr(Y) <= bound, ("Lemma 4", res, a, pr(Y), bound)
    if n1 + n2 > 0:
        assert pr(Ae) + A6 * pr(Z) + (1 + A6) * pr(Y) <= Phi(min(n1, n2), max(n1, n2), A6) <= A6, ("Phi", res, a)
    cnt('EE')
    if X[1] > 0 and X[2] > 0:
        cnt('EE with X > 0 in both top classes')
    if pr(Y) > 0:
        cnt('EE with P(Y) > 0')
    return ks, ko


def multisets(L, r, lo=0):
    return itertools.combinations_with_replacement(range(lo, L), r)


if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3])
    rng = random.Random(seed)
    best = (F(0), None); besto = (F(0), None)

    def run(res, a):
        global best, besto
        ks, ko = test(list(res), a)
        if ks > best[0]:
            best = (ks, (a, list(res)))
        if ko > besto[0]:
            besto = (ko, (a, list(res)))

    if mode == 'z9':
        for r in range(0, count + 1):
            for D in multisets(9, r):
                run(D, 2)
    elif mode == 'z27':
        for r in range(1, count + 1):
            for D in multisets(27, r):
                run(D, 3)
    elif mode == 'rnd':
        for _ in range(count):
            a = rng.choice((3, 3, 4))
            L = 3 ** a
            r = rng.randint(2, 13)
            style = rng.random()
            if style < 0.4:
                D = [rng.randrange(L) for _ in range(r)]
            elif style < 0.7:                      # few residues, with repetition
                pool = [rng.randrange(L) for _ in range(rng.randint(2, 6))]
                D = [rng.choice(pool) for _ in range(r)]
            else:                                  # pairs
                pool = [rng.randrange(L) for _ in range(rng.randint(2, 8))]
                D = []
                while len(D) < r - 1:
                    b = rng.choice(pool); D += [b, b]
            run(D, a)
    elif mode == 'shaped':
        a = 4; L = 81

        def topclass(t, n):
            """n elements = t mod 3 in one of several shapes"""
            k = rng.randrange(7)
            if k == 0 or n < 3:
                return [t] * n                                                     # one residue
            if k == 1:                                                             # spread over the 3 classes mod 9
                return [t + 3 * (j % 3) for j in range(n)] if n % 3 == 0 else [t + 3 * rng.randrange(3) for _ in range(n)]
            if k == 2:                                                             # one class mod 9, spread mod 27
                return [t + 9 * (j % 3) for j in range(n)]
            if k == 3:                                                             # one class mod 27, spread mod 81
                return [t + 27 * (j % 3) for j in range(n)]
            if k == 4 and n >= 6:                                                  # two cells of odd classes
                h = n // 2
                return [t + 9 * (j % 3) for j in range(h)] + [t + 3 + 9 * (j % 3) for j in range(n - h)]
            if k == 5:                                                             # pairs at random residues of the class
                out = []
                while len(out) < n - 1:
                    b = t + 3 * rng.randrange(27); out += [b, b]
                return out + [t] * (n - len(out))
            return [t + 3 * rng.randrange(27) for _ in range(n)]

        inner = [[], [3, 3, 6, 6], [3, 6], [3, 3, 6, 6, 9, 9, 18, 18], [9, 9, 18, 18], [0, 0, 3, 3, 6, 6], [3, 3, 3, 3, 6, 6, 6, 6],
                 [27, 27, 54, 54], [3, 12, 21, 6, 15, 24], [0], [3, 3, 6, 6, 0]]
        for _ in range(count):
            n1 = rng.choice((0, 2, 4, 6, 6, 6, 8, 3, 5)); n2 = rng.choice((2, 4, 6, 6, 6, 8, 3, 1))
            D = topclass(1, n1) + topclass(2, n2)
            D0 = rng.choice(inner)
            if len(D) + len(D0) > 17:
                D0 = D0[:max(0, 17 - len(D))]
            run(D + D0, a)
    print(f"mode {mode} seed {seed} count {count}: no failure")
    for k in sorted(counts):
        print(f"  {k}: {counts[k]}")
    print(f"  largest K_same met: {best[0]} = {float(best[0]):.6f} at (a, D) = {best[1]}")
    print(f"  largest K_other met: {besto[0]} = {float(besto[0]):.6f} at (a, D) = {besto[1]}")
