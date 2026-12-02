# Referee h24b: classification of a multiset by the lowest level of 5 with a pure signing, from the text's definitions.
from math import comb
import numpy as np
import mycount as mc

OTHERS = 13006 + 1202 + 330 + 26 + 8
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}

def Z(r):
    return comb(r, r // 2)

def tool1(fulls, outside):
    total = 0
    def rec(j, ssum, prod):
        nonlocal total
        if j == len(fulls):
            if ssum != 0:
                total += prod
            return
        g = fulls[j]
        par = g[0] % 2
        mn = min(g)
        for s in range(-mn, mn + 1):
            if (s - par) % 2:
                continue
            pr = 1
            for r in g:
                pr *= comb(r, (r + s) // 2)
            rec(j + 1, ssum + s, prod * pr)
    rec(0, 0, 1)
    z = 1
    for u in outside:
        z *= Z(u)
    return total * z

def pure_number(S):
    fulls, outside, g = S
    if not fulls:
        return 0
    if any(u % 2 for u in outside):
        return 0
    if any(len({x % 2 for x in f}) != 1 for f in fulls):
        return 0
    return tool1(fulls, outside)

def e24_bound(s, R):
    p = tool1((s,), (R,))
    prodZ = 1
    prodZn = 1
    for r in s:
        prodZ *= Z(r)
        prodZn *= Z(r) + NP[r]
    t = (prodZn - prodZ) * Z(R)
    s1, s5 = s[0], s[4]
    if s1 + s5 <= 12:
        t2 = 0
    elif s1 + s5 == 14:
        pr = 1
        for r in s[1:4]:
            pr *= comb(r, r // 2 + 1)
        t2 = 2 * pr * Z(R)
    else:
        pr = 1
        for r in s[1:4]:
            pr *= Z(r)
        t2 = (8 if s1 + s5 == 16 else 32) * pr * Z(R)
    return p + t + t2

def case_and_bound(S, amax=2056):
    # by the hypotheses of the lemmas; returns (case, bound for |N'|)
    fulls, outside, g = S
    P = tool1(fulls, outside)
    R = sum(outside)
    nfull = len(fulls)
    ng = nfull + g
    single = any(1 in f for f in fulls)
    allc = [r for f in fulls for r in f] + list(outside)
    if nfull == 1 and R == 0:
        return "heavy", None
    if nfull == 1 and R <= 6:
        return "E24", e24_bound(fulls[0], R) + amax
    if nfull == 1:
        big = [u for u in allc if u >= 10]
        tp = 0
        if big:
            n = {10: 2, 12: 8, 14: 34}[big[0]]
            pr = 1
            sk = False
            for u in allc:
                if u == big[0] and not sk:
                    sk = True
                    continue
                pr *= Z(u)
            tp = n * pr
        t2 = 68 if (fulls[0] == (2, 2, 2, 2, 2) and outside == (14,)) else 0
        return "E+", P + tp + t2 + amax
    fs = tuple(sorted(fulls, reverse=True))
    if fs == ((15, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and R == 0:
        return "O24", 12870 + 16 + amax
    if single and ng <= 4:
        x = 0
        if fs == ((13, 3, 1, 1, 1), (1, 1, 1, 1, 1)) and R == 0:
            x = 12
        elif fs == ((13, 1, 1, 1, 1), (3, 1, 1, 1, 1)) and R == 0:
            x = 12
        elif fs == ((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and outside == (2,):
            x = 8
        elif fs == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and outside == (14,):
            x = 8
        return "M", P + x + amax
    if not single:
        return "V", P + amax
    if fs == ((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and outside == (2, 2, 2) and g == 3:
        return "C5", 2016 + 1202 + amax
    if fs == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and outside == (10, 2, 2) and g == 3:
        return "C5", 2016 + 420 + amax
    return "C", P + OTHERS

def analyse(B, n):
    # exact count and the clauses of my part; returns a dict
    N, per, allp = mc.count(B, n, detail=True)
    a5 = mc.v5(n)
    out = {"N": N}
    # Tool 1 exact at every level of 5
    lowest = None
    for k in range(1, a5 + 1):
        S = mc.level_structure(B, n, k)
        P = pure_number(S)
        assert len(per[5 ** k]) == P, ("Tool 1 not exact", B, n, k, S, P, len(per[5 ** k]))
        if P > 0 and lowest is None:
            lowest = (k, S)
    A = mc.union(per, [d for d in per if d % 5 != 0])
    out["A"] = len(A)
    assert len(A) <= 2056
    heavy = mc.is_heavy(B, n)
    out["heavy"] = heavy
    if lowest is None:
        out["case"] = "no5"
        assert N <= 14572
        out["bound"] = 14572
        return out
    i, S = lowest
    out["i"] = i
    out["S"] = S
    out["P"] = pure_number(S)
    c, b = case_and_bound(S)
    out["case"] = c
    out["bound"] = b
    assert (c == "heavy") == heavy, (B, n, S)
    if not heavy:
        assert N <= b, ("bound of the case fails", c, b, N, B, n, S)
        assert N <= 17440, ("THEOREM FAILS", N, B, n)
        if N > 16252:
            assert S in (((( 6, 4, 4, 4, 4),), (2,), 1), (((6, 6, 4, 4, 2),), (2,), 1), (((8, 4, 4, 4, 2),), (2,), 1)), (N, S, B)
        if N > 16456:
            assert S == (((6, 4, 4, 4, 4),), (2,), 1)
            # Statement 6 (c): N' = Pure_i u A, |Pure_i| = 15384
            assert len(per[5 ** i]) == 15384
            assert N == len(np.union1d(per[5 ** i], A))
        # Statement 6 (d), both directions, on every multiset that is not heavy
        top = (S == (((6, 4, 4, 4, 4),), (2,), 1))
        def one_full_group(p, sizes):
            a = 0
            m = n
            while m % p == 0:
                m //= p
                a += 1
            for k in range(1, a + 1):
                if len({b % p ** (k - 1) for b in B}) == 1:
                    cl = {}
                    for b in B:
                        cl[b % p ** k] = cl.get(b % p ** k, 0) + 1
                    if len(cl) == p and sorted(cl.values(), reverse=True) == sizes:
                        return True
            return False
        cond = top and one_full_group(7, [4, 4, 4, 4, 4, 2, 2]) and one_full_group(11, [4] + [2] * 10)
        assert (N == 17440) == cond, ("Statement 6 (d): exactly if", N, cond, B, n)
        if N == 17438:
            assert top and len(A) == 2054
        if N > 17432:
            assert N in (17438, 17440)
        if n % 11:
            assert N <= 17432
        if n % 7:
            assert N <= 15392
        if c in ("C", "C5", "M", "O24"):
            # a class of one element at level i: no signing at all outside F_0 with a higher exponent of 5,
            # and the pure signings of all levels are those of level i
            for d in per:
                if d % 5 ** (i + 1) == 0:
                    assert len(per[d]) == 0, ("higher exponent of 5", d, B)
            for k in range(1, a5 + 1):
                if k != i:
                    assert len(per[5 ** k]) == 0
            out["rest"] = N - out["P"]
        if c in ("C", "C5"):
            # my own consequence (report, point F): in cases C and C5 T''(B, i) is empty, so
            # N' = Pure_i u A u X with X = bad at 5^k e'' for a live level k < i and e'' > 1 prime to 15;
            # if no level below i is live, N' = Pure_i u A.
            PA = np.union1d(per[5 ** i], A)
            X = N - len(PA)
            out["X"] = X
            lowlive = False
            for k in range(1, i):
                fulls_k, outside_k, g_k = mc.level_structure(B, n, k)
                if fulls_k:
                    lowlive = True
            out["lowlive"] = lowlive
            if not lowlive:
                assert X == 0, ("case C without a live level below: N' is not Pure_i u A", B, n, S, X)
            # every signing outside Pure_i u A is bad at a divisor 5^k e'' with k < i (and at no divisor with 5^i exactly but those of Pure_i)
            low = mc.union(per, [d for d in per if d % 5 == 0 and d % 5 ** i != 0])
            assert N == len(np.union1d(PA, low)), ("case C: a signing outside Pure_i, A and the lower levels", B, n, S)
    return out
