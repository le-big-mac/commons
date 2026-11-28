"""Tests, signing by signing and in integers, of
  (S) the slicing lemma at a prime power p^i || d,
  (C) its corollary for p^2 | d (cells modulo p),
  (Par) the parity fact (the parity of v_d is fixed by D),
  (P) the product statement V(D) = V(D1) + V(D2), divisor by divisor, and the inequalities for (K_same, K_other).
usage: test_lemmas.py seed"""
import sys, itertools, random
from fractions import Fraction
from math import gcd
import numpy as np
from kval import values, K, redmat, signs, divisors, newmasks

def primes_of(n):
    return [p for p in range(3, n + 1, 2) if n % p == 0 and all(p % q for q in range(3, p, 2))]

cnt = dict(dec=0, slice_cases=0, slice_exist=0, cell_cases=0, cell_exist=0, par_cases=0, par_exist=0, par_never=0,
           prod=0, prod_div=0, prod_coinc=0, prod_eq=0)

def test_slice_parity(L, D):
    D = [x % L for x in D]; r = len(D); E = signs(r); ds, ok, val = values(L, D); n2 = E.shape[1] if r else 1
    cnt['dec'] += 1
    # parity fact
    for i, d in enumerate(ds):
        w = redmat(L, d)[:, D].sum(axis=1) if r else np.zeros(redmat(L, d).shape[0], dtype=np.int64)
        same = (w[0] - r) % 2 == 0 and not np.any(w[1:] % 2)
        other = (w[0] - r - 1) % 2 == 0 and not np.any(w[1:] % 2)
        cnt['par_cases'] += 1
        if ok[i].any():
            cnt['par_exist'] += 1
            pars = set(((val[i][ok[i]] - r) % 2).tolist())
            assert len(pars) == 1, ("parity not constant", L, D, d)
            assert (pars == {0}) == same and (pars == {1}) == other, ("parity criterion", L, D, d)
        else:
            cnt['par_never'] += 1
        if not (same or other): assert not ok[i].any(), ("exists against the criterion", L, D, d)
    # slicing
    for p in primes_of(L):
        a = 0
        while L % p ** (a + 1) == 0: a += 1
        Lp = L // p ** a
        for i_d, d in enumerate(ds):
            if d % p: continue
            i = 0
            while d % p ** (i + 1) == 0: i += 1
            dp = d // p ** i; q = p ** i; q1 = p ** (i - 1)
            R = redmat(Lp, dp); k = R.shape[0]
            # slice values Q_x(eta) for x modulo p^i
            Qx = np.zeros((q, k, n2), dtype=np.int64)
            for j, b in enumerate(D):
                Qx[b % q] += np.outer(R[:, b % Lp], E[j])
            good = np.ones(n2, dtype=bool)
            for c in range(1, q1):                      # classes other than the class of 0: all p slices equal
                for t in range(1, p):
                    good &= ~np.any(Qx[c + t * q1] != Qx[c], axis=0)
            u = Qx[q1]
            for t in range(2, p): good &= ~np.any(Qx[t * q1] != u, axis=0)
            diff = u - Qx[0]                            # must be the integer v
            if k > 1: good &= ~np.any(diff[1:] != 0, axis=0)
            v = diff[0]
            cnt['slice_cases'] += 1; cnt['slice_exist'] += int(good.any())
            assert np.array_equal(good, ok[i_d]), ("slicing: existence", L, D, d, p)
            assert np.array_equal(v[good], val[i_d][good]), ("slicing: value", L, D, d, p)
            if i >= 2:
                # corollary: cells modulo p; the cells other than that of 0 vanish at zeta_d, the cell of 0 gives -v
                Rd = redmat(L, d); kd = Rd.shape[0]
                cellv = np.zeros((p, kd, n2), dtype=np.int64)
                for j, b in enumerate(D): cellv[b % p] += np.outer(Rd[:, b], E[j])
                g2 = np.ones(n2, dtype=bool)
                for x in range(1, p): g2 &= ~np.any(cellv[x] != 0, axis=0)
                if kd > 1: g2 &= ~np.any(cellv[0][1:] != 0, axis=0)
                cnt['cell_cases'] += 1; cnt['cell_exist'] += int(g2.any())
                assert np.array_equal(g2, ok[i_d]), ("cells: existence", L, D, d, p)
                assert np.array_equal(-cellv[0][0][g2], val[i_d][g2]), ("cells: value", L, D, d, p)

def test_product(L1, D1, L2, D2):
    assert gcd(L1, L2) == 1
    L = L1 * L2; D = [(L2 * b) % L for b in D1] + [(L1 * b) % L for b in D2]
    r1, r2 = len(D1), len(D2); r = r1 + r2
    ds1, ok1, val1 = values(L1, D1); ds2, ok2, val2 = values(L2, D2); ds, ok, val = values(L, D)
    n1, n2 = ok1[0].shape[0], ok2[0].shape[0]
    cnt['prod'] += 1
    for i1, d1 in enumerate(ds1):
        for i2, d2 in enumerate(ds2):
            i = ds.index(d1 * d2)
            O = np.logical_and.outer(ok1[i1], ok2[i2]).reshape(-1)
            Vv = np.add.outer(val1[i1], val2[i2]).reshape(-1)
            cnt['prod_div'] += 1
            assert np.array_equal(O, ok[i]), ("product: existence", L1, D1, L2, D2, d1, d2)
            assert np.array_equal(Vv[O], val[i][O]), ("product: value", L1, D1, L2, D2, d1, d2)
    ks, ko, _ = K(L, D); a_s, a_o, _ = K(L1, D1); b_s, b_o, _ = K(L2, D2)
    assert ks <= a_s * b_s + a_o * b_o and ko <= a_s * b_o + a_o * b_s, ("product inequality", L1, D1, L2, D2)
    # coincidences: sum over the signings of #V1*#V2 - #(V1+V2), which must be the deficit
    new1 = newmasks(ds1, ok1, val1); new2 = newmasks(ds2, ok2, val2)
    c1 = sum(m.astype(np.int64) for m in new1); c2 = sum(m.astype(np.int64) for m in new2)
    new = newmasks(ds, ok, val); c = sum(m.astype(np.int64) for m in new)
    deficit = int((np.multiply.outer(c1, c2).reshape(-1) - c).sum())
    assert deficit >= 0
    lhs = (a_s + a_o) * (b_s + b_o) - (ks + ko)
    assert lhs == Fraction(deficit, n1 * n2), ("deficit", L1, D1, L2, D2)
    if deficit: cnt['prod_coinc'] += 1
    else:
        cnt['prod_eq'] += 1
        assert ks == a_s * b_s + a_o * b_o and ko == a_s * b_o + a_o * b_s

def multisets(L, r, zero=False):
    return itertools.combinations_with_replacement(range(0 if zero else 1, L), r)

if __name__ == '__main__':
    seed = int(sys.argv[1]); rnd = random.Random(seed)
    # (a) exhaustive small families
    for L, rmax in ((3, 8), (9, 5), (15, 5), (21, 4), (27, 4), (45, 3), (75, 3), (105, 3), (25, 4)):
        for r in range(0, rmax + 1):
            for D in multisets(L, r): test_slice_parity(L, list(D))
    print("exhaustive families done", cnt, flush=True)
    # (b) shaped decorations: types EE, OO, mixed at 3; overlays; chains of 3 of depth 2 and 3; elements 0 modulo a
    # divisor; r odd
    shaped = [
        (15, [1, 1, 2, 2, 4, 4, 8, 8]), (15, [3, 5, 6, 9, 10, 12]), (15, [2, 3, 6, 7, 9]), (15, [1, 4, 5, 7, 13]),
        (9, [1, 1, 2, 2, 3, 3, 6, 6]), (27, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18]), (27, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 9, 9, 18, 18, 18, 18]),
        (45, [5, 5, 10, 10, 15, 15, 30, 30, 9, 9, 18, 18, 27, 27, 36, 36]), (45, [1, 1, 2, 2, 3, 3, 6, 6, 9, 18, 27]),
        (105, [35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90]), (105, [1, 1, 2, 2, 4, 4, 8, 8, 16, 16, 32, 32]),
        (81, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18, 27, 27, 54, 54]), (63, [7, 14, 9, 18, 27, 36, 45, 54, 0, 0, 21]),
        (135, [5, 10, 15, 30, 45, 45, 90, 90, 27, 54, 81, 108]), (225, [1, 2, 4, 7, 8, 11, 13, 14, 45, 90, 135, 180, 75]),
        (15, [0, 0, 5, 5, 5, 10, 3]), (45, [15, 15, 30, 30, 5, 10, 20, 25, 40]), (9, [1, 4, 7, 2, 5, 8, 3, 6, 3]),
        (27, [1, 10, 19, 2, 11, 20, 9, 18, 3, 6, 12]), (75, [3, 6, 9, 12, 25, 50, 15, 30, 45, 60, 1]),
    ]
    for L, D in shaped: test_slice_parity(L, D)
    # (c) random decorations (zeros allowed), sizes 6 to 11
    for L in (15, 45, 63, 75, 105, 135, 225, 315, 81, 27, 21, 35):
        for _ in range(25):
            r = rnd.randint(6, 11)
            style = rnd.random()
            if style < 0.4: D = [rnd.randrange(L) for _ in range(r)]
            elif style < 0.7:                 # few residues with multiplicities
                pool = [rnd.randrange(L) for _ in range(rnd.randint(2, 4))]; D = [rnd.choice(pool) for _ in range(r)]
            else:                             # multiples of a prime of L and a few others
                p = rnd.choice(primes_of(L)); D = [p * rnd.randrange(L // p) for _ in range(r - 2)] + [rnd.randrange(L), rnd.randrange(L)]
            test_slice_parity(L, D)
    print("slicing, cells, parity done", cnt, flush=True)
    # (P) products
    pairs = [(3, 5), (5, 3), (9, 5), (3, 7), (5, 7), (3, 25), (9, 7), (15, 7), (27, 5), (3, 35), (9, 25)]
    fixed = [(3, [1, 1, 2, 2], 5, [1, 1, 2, 2, 3, 3, 4, 4]), (3, [1, 2], 5, [1, 2, 3, 4]), (9, [1, 1, 2, 2, 3, 3, 6, 6], 5, [1, 1, 2, 2, 3, 3, 4, 4]),
             (3, [1, 1, 1, 1, 2, 2, 2, 2], 5, [1, 1, 2, 2, 3, 3, 4, 4]), (3, [1, 2], 7, [1, 2, 3, 4, 5, 6]), (15, [3, 5, 6, 9, 10, 12], 7, [1, 2, 3, 4, 5, 6]),
             (9, [1, 1, 2, 2, 3, 6], 5, [1, 2, 3, 4]), (3, [1, 1, 2, 2, 0], 5, [1, 1, 2, 2, 3, 3, 4, 4, 0]), (3, [], 5, [1, 2, 3, 4]), (9, [3, 3, 6, 6, 1], 25, [5, 10, 15, 20, 1])]
    for L1, D1, L2, D2 in fixed: test_product(L1, D1, L2, D2)
    for L1, L2 in pairs:
        for _ in range(40):
            r1 = rnd.randint(1, 7); r2 = rnd.randint(1, 7)
            def draw(L, r):
                s = rnd.random()
                if s < 0.5: return [rnd.randrange(L) for _ in range(r)]
                pool = [rnd.randrange(1, L) for _ in range(rnd.randint(1, 3))]; return [rnd.choice(pool) for _ in range(r)]
            test_product(L1, draw(L1, r1), L2, draw(L2, r2))
    print("products done", cnt, flush=True)
    print("NO FAILURE")
