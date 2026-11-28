# The two final statements: (1) the chain of the proof on paper of brief-5-final.md on small cases;
# (2) a search for the largest B^2 * m / 4^m (B = number of signings bad at some d | n).
# usage: final.py chain odd|even seconds seed      or      final.py search odd|all seconds seed
import sys, time, random, itertools
from fractions import Fraction
from math import comb
from core import *

mode = sys.argv[1]; par = sys.argv[2]; T = float(sys.argv[3]); seed = int(sys.argv[4])
rnd = random.Random(seed)
t0 = time.time()


def masks(e, n):
    return {d: bad_mask(e, d) for d in divisors(n)}


def Bcount(e, n):
    u = None
    for d in divisors(n):
        mk = bad_mask(e, d)
        u = mk if u is None else (u | mk)
    return int(u.sum())


if mode == "chain":
    ODD = [1, 3, 9, 27, 5, 25, 7, 15, 45, 75, 135, 21, 63, 35, 105]
    EVEN = [2, 4, 8, 16, 6, 12, 18, 24, 36, 10, 20, 30, 60, 90, 14, 42]
    NS = ODD if par == "odd" else EVEN
    cnt = {"cases": 0, "union fails": 0, "set-claim fails": 0, "b1 fails": 0, "weight fails": 0, "flat not injective": 0,
           "flat even or 1 (odd n)": 0, "sum of weights > 5 (odd n)": 0, "final 36 fails (odd n)": 0,
           "final 144 fails": 0, "twice fails": 0, "cases with Dstar nonempty": 0, "cases with B > 0": 0,
           "final 36 fails on EVEN n (not claimed)": 0}
    maxw = Fraction(0); maxw_case = None
    maxchain = Fraction(0)
    maxval = {}
    bykind = {}

    def check(kind, e, n):
        global maxw, maxw_case, maxchain
        e = list(e); m = len(e)
        mk = masks(e, n)
        u = None
        for d, x in mk.items():
            u = x if u is None else (u | x)
        B = int(u.sum())
        cnt["cases"] += 1
        bykind[kind] = bykind.get(kind, 0) + 1
        if B > 0:
            cnt["cases with B > 0"] += 1
        ds = Dstar(e, n)
        if ds:
            cnt["cases with Dstar nonempty"] += 1
        # step 1: a signing bad at some d | n is bad at 1 or at some d' in Dstar; so B <= b(1) + sum b(d')
        cover = mk[1].copy()
        for d in ds:
            cover |= mk[d]
        if (u & ~cover).any():
            cnt["set-claim fails"] += 1; print("FAIL set claim", e, n, flush=True)
        b1 = int(mk[1].sum())
        bd = {d: int(mk[d].sum()) for d in ds}
        if B > b1 + sum(bd.values()):
            cnt["union fails"] += 1; print("FAIL union", e, n, flush=True)
        # step 2: b(1) = C(m, m/2) for even m, 0 for odd m; b(1)^2 * m <= 4^m
        if b1 != (comb(m, m // 2) if m % 2 == 0 else 0) or b1 * b1 * m > 4 ** m:
            cnt["b1 fails"] += 1; print("FAIL b1", e, n, flush=True)
        # step 3: b(d)^2 * m <= (w_d * 2^m)^2, w_d = (M + 5) / 2^(M + 1)
        ws = {}
        for d in ds:
            M = mu(flat(e, d))
            ws[d] = Fraction(M + 5, 2 ** (M + 1))
            if bd[d] ** 2 * m > (ws[d] * 2 ** m) ** 2:
                cnt["weight fails"] += 1; print("FAIL weight", e, n, d, flush=True)
        # step 4: flat is one to one on Dstar; for odd n its values are odd and > 1; the sum of the weights <= 5
        fl = [flat(e, d) for d in ds]
        if len(set(fl)) != len(fl):
            cnt["flat not injective"] += 1; print("FAIL flat injective", e, n, flush=True)
        sw = sum(ws.values(), Fraction(0))
        if n % 2 == 1:
            if any(f % 2 == 0 or f <= 1 for f in fl):
                cnt["flat even or 1 (odd n)"] += 1
            if sw > 5:
                cnt["sum of weights > 5 (odd n)"] += 1
            if sw > maxw:
                maxw = sw; maxw_case = (e, n, sorted(fl))
            # step 5: B^2 * m <= ((1 + sum w) * 2^m)^2 <= 36 * 4^m
            assert B * B * m <= ((1 + sw) * 2 ** m) ** 2
            if m >= 1:
                maxchain = max(maxchain, Fraction(B * B * m, 1) / (((1 + sw) * 2 ** m) ** 2))
            if B * B * m > 36 * 4 ** m:
                cnt["final 36 fails (odd n)"] += 1; print("FAIL 36", e, n, flush=True)
        else:
            k = 0; n1 = n
            while n1 % 2 == 0:
                n1 //= 2; k += 1
            B1 = Bcount(e, n1)
            if B > 2 * B1:
                cnt["twice fails"] += 1; print("FAIL twice", e, n, flush=True)
            if B * B * m > 36 * 4 ** m:
                cnt["final 36 fails on EVEN n (not claimed)"] += 1
        if B * B * m > 144 * 4 ** m:
            cnt["final 144 fails"] += 1; print("FAIL 144", e, n, flush=True)
        v = Fraction(B * B * m, 4 ** m)
        if v > maxval.get(m, (Fraction(-1),))[0]:
            maxval[m] = (v, e, n)

    # the edges: no element, one element
    for n in NS:
        check("edge: no element", [], n)
        for x in (0, 1, n, 2 * n + 1):
            check("edge: one element", [x], n)
    for n in NS:
        if n > 16:
            continue
        for m in range(2, 11):
            if comb(n + m - 2, m - 1) > 20000 or time.time() - t0 > T * 0.45:
                break
            for rest in itertools.combinations_with_replacement(range(n), m - 1):
                check("all multisets with 0, n <= 16", (0,) + rest, n)
    while time.time() - t0 < T:
        n = rnd.choice(NS)
        m = rnd.randint(2, 13)
        kind = rnd.choice(["few values", "heavy", "all residues once and more"])
        if kind == "few values":
            vals = [rnd.randrange(rnd.choice([n, 3 * n])) for _ in range(rnd.randint(2, 6))]
            e = [rnd.choice(vals) for _ in range(m)]
        elif kind == "heavy":
            h = rnd.randint(1, m - 1)
            e = [0] * h + [rnd.randrange(n) for _ in range(m - h)]
        else:
            f = factorization(n) if n > 1 else {}
            if not f:
                continue
            p = rnd.choice(list(f))
            e = [t * (n // p) for t in range(p)] + [rnd.randrange(n) for _ in range(rnd.randint(0, 6))]
            if len(e) > 14:
                continue
        check("random: " + kind, e, n)
    print("chain,", par, "n in", NS, "seed", seed, "seconds", round(time.time() - t0, 1))
    for k, v in bykind.items():
        print("  cases of kind", k, ":", v)
    for k, v in cnt.items():
        print("  ", k, ":", v)
    if par == "odd":
        print("largest sum of the weights met:", maxw, "=", float(maxw), "at (e, n, flats)", maxw_case)
        print("largest B^2 m / ((1 + sum w) 2^m)^2 met (how tight the chain is):", float(maxchain))
    print("largest B^2 * m / 4^m by m:")
    for m, (v, e, n) in sorted(maxval.items()):
        print("   m", m, ":", v, "=", round(float(v), 5), "share*sqrt(m) =", round(float(v) ** 0.5, 5), "at", e, "n", n)

else:
    # search.  value(e, n) = B^2 * m / 4^m.  The count is invariant under translation, so 0 is kept in.
    ODD = [3, 9, 27, 15, 45, 135, 21, 63, 105, 5, 25, 75, 225, 315]
    ALL = ODD + [2, 4, 8, 6, 12, 18, 24, 36, 10, 30, 60, 90, 54, 42, 16, 20, 72, 180]
    NS = ODD if par == "odd" else ALL
    best = {}
    evals = 0

    def val(e, n):
        global evals
        evals += 1
        m = len(e)
        B = Bcount(e, n)
        v = Fraction(B * B * m, 4 ** m)
        if v > best.get(m, (Fraction(-1),))[0]:
            best[m] = (v, sorted(x % n for x in e), n, B)
        return v

    # (a) exhaustive: all multisets with 0, small n
    for n in sorted(NS):
        if n > 18:
            continue
        for m in range(1, 13):
            if comb(n + m - 2, m - 1) > 12000 or time.time() - t0 > T * 0.3:
                break
            for rest in itertools.combinations_with_replacement(range(n), m - 1):
                val((0,) + rest, n)
    na = evals
    # (b) one heavy element with a decoration; (c) hill climbing from random starts
    while time.time() - t0 < T:
        n = rnd.choice(NS)
        m = rnd.randint(2, 14)
        if rnd.random() < 0.5:
            h = rnd.randint(max(1, m - 7), m - 1)
            e = [0] * h + [rnd.randrange(1, n) for _ in range(m - h)]
        else:
            vals = [rnd.randrange(n) for _ in range(rnd.randint(1, 5))]
            e = [0] + [rnd.choice(vals) for _ in range(m - 1)]
        cur = val(e, n)
        stall = 0
        while stall < 25 and time.time() - t0 < T:
            f = list(e)
            j = rnd.randrange(1, m) if m > 1 else 0
            if m > 1:
                f[j] = rnd.choice(f) if rnd.random() < 0.5 else rnd.randrange(n)
            v = val(f, n)
            if v > cur:
                e, cur, stall = f, v, 0
            elif v == cur:
                e = f; stall += 1
            else:
                stall += 1
    print("search,", par, "n in", sorted(NS), "seed", seed, "seconds", round(time.time() - t0, 1),
          "evaluations", evals, "(of them exhaustive:", na, ")")
    print("largest B^2 * m / 4^m found, by m  (value; share*sqrt(m); multiset; n; B):")
    for m, (v, e, n, B) in sorted(best.items()):
        print("   m", m, ":", v, "=", round(float(v), 5), ";", round(float(v) ** 0.5, 5), ";", e, "; n", n, "; B", B)
    top = max(best.values())
    print("largest over all m:", top[0], "=", float(top[0]), "against", 36 if par == "odd" else 144)
