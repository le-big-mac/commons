"""Tests of Statement C2 (shape (S11) on a squarefree modulus) and of every step of its proof, by all signings
(half of them and the symmetry eps -> -eps), with bf.py.  usage: test_sq.py kind seed seconds
kinds: exh (every decoration of shape (S11) with few elements on Z_15, Z_21, Z_33, Z_39, Z_105),
       rand (random ones on squarefree moduli), shaped (family members changed)."""
import sys, time, random, itertools
from math import gcd
from fractions import Fraction as Fr
import numpy as np
from bf import values, counts, canon, divisors, prime_factors, family, BIG, signs

def f(p): return Fr(1, 2**(p - 2))
def bound_L(Lp):
    """1/2 + prod_{p | L'} (1 + f_p) - 1 - (1/2) sum_{p<q | L'} f_p f_q"""
    ps = prime_factors(Lp); X = Fr(1)
    for p in ps: X *= 1 + f(p)
    return Fr(1, 2) + X - 1 - sum(f(p) * f(q) for p, q in itertools.combinations(ps, 2)) / 2

stats = dict(n=0, T_strict=0, eq_bound=0, pairsAB=0, both_exist=0, Apos=0, Bpos=0, A_eq=0, B_eq=0, Y_cases=0, Y_eq=0,
             maxK=Fr(0), maxK_dec=None, max_ratio=Fr(0), max_ratio_dec=None, big3=0, acc_eq=0)
fails = []
def new_at(vals, e):
    v = vals[e]; ok = v != BIG
    for p in prime_factors(e): ok &= vals[e // p] != v
    return ok
def test(L, b1, b2, D0):
    assert L % 3 == 0 and L % 9 != 0 and b1 % 3 == 1 and b2 % 3 == 2 and all(x % 3 == 0 for x in D0)
    D = [b1, b2] + list(D0); r = len(D); S = signs(r); Lp = L // 3; Lpp = gcd(Lp, b1 - b2)
    vD = values(L, D, S); Ks, Ko = counts(vD, r)
    vO = values(Lp, D, S)                                   # D degree: D mod L'
    Sst = S[:, [0] + list(range(2, r))].copy(); Sst[:, 0] = -S[:, 0]
    vS = values(Lpp, [b1] + list(D0), Sst)                  # D star with the signing eps star
    same12 = S[:, 0] == S[:, 1]
    # Lemma T: the identity, signing by signing, as an equality of sets
    U = [vO[d] for d in vO] + [np.where(same12, vS[d], BIG) for d in vS]
    A1 = canon(np.array(list(vD.values()))); A2 = canon(np.array(U))
    m = max(A1.shape[0], A2.shape[0])
    def pad(A): return np.vstack([A, np.full((m - A.shape[0], A.shape[1]), BIG)])
    if not np.array_equal(pad(A1), pad(A2)): fails.append(("T identity", L, D))
    for d in vD:
        if d % 9 == 0 and np.any(vD[d] != BIG): fails.append(("9 | d", L, D))
    KoO = counts(vO, r)[1]; KsS = counts(vS, r - 1)[0]
    if Ko > KoO + KsS / 2: fails.append(("T inequality", L, D))
    if Ko < KoO + KsS / 2: stats["T_strict"] += 1
    N = S.shape[0]; tot = Fr(1, 2)
    for e in divisors(Lp):
        if e == 1: continue
        ps = prime_factors(e); Fe = Fr(1)
        for p in ps: Fe *= f(p)
        Ae = Fr(int((new_at(vO, e) & ((vO[e] - r) % 2 != 0)).sum()), N)
        Be = Fr(0); exO = Fr(int(((vO[e] != BIG) & ((vO[e] - r) % 2 != 0)).sum()), N); exS = Fr(0)
        if Lpp % e == 0:
            Be = Fr(int((new_at(vS, e) & ((vS[e] - (r - 1)) % 2 == 0)).sum()), N)
            exS = Fr(int(((vS[e] != BIG) & ((vS[e] - (r - 1)) % 2 == 0)).sum()), N)
            stats["pairsAB"] += 1
            anyO = bool(np.any(vO[e] != BIG)); anyS = bool(np.any(vS[e] != BIG))
            if anyO and anyS:
                stats["both_exist"] += 1
                if b1 % e != 0: fails.append(("X: e | b1", L, D, e))
                # the types agree: v_e(D deg) - r and v_e(D star) - (r-1) have one parity, over all signings
                tO = set(((vO[e][vO[e] != BIG] - r) % 2).tolist()); tS = set(((vS[e][vS[e] != BIG] - (r - 1)) % 2).tolist())
                if len(tO) != 1 or tO != tS: fails.append(("X: types", L, D, e))
        if exO * exS != 0 or Ae * Be != 0: fails.append(("alpha", L, D, e))
        if Ae > Fe or Be > Fe: fails.append(("Lemma C", L, D, e))
        if len(ps) == 2:
            stats["Y_cases"] += 1
            if Ae > Fe / 2: fails.append(("Cor Y", L, D, e))
            if Ae == Fe / 2: stats["Y_eq"] += 1
        if len(ps) >= 3: stats["big3"] += (Ae > 0) + (Be > 0)
        stats["Apos"] += Ae > 0; stats["Bpos"] += Be > 0; stats["A_eq"] += Ae == Fe; stats["B_eq"] += Be == Fe
        tot += Ae + Be / 2
    if Ko > tot: fails.append(("accounting", L, D))
    if Ko == tot: stats["acc_eq"] += 1
    bd = bound_L(Lp)
    if Ko > bd: fails.append(("C2 bound", L, D))
    if Ko == bd: stats["eq_bound"] += 1
    stats["n"] += 1
    if Ko > stats["maxK"]: stats["maxK"] = Ko; stats["maxK_dec"] = (L, D)
    if Ko / bd > stats["max_ratio"]: stats["max_ratio"] = Ko / bd; stats["max_ratio_dec"] = (L, D)

def run(kind, seed, secs):
    rng = random.Random(seed); t0 = time.time(); per = {}
    def go(L, b1, b2, D0):
        test(L, b1, b2, D0); per[L] = per.get(L, 0) + 1
    if kind == "exh":
        for L, kmax in ((15, 8), (21, 5), (33, 3), (39, 2), (105, 1)):
            m3 = [x for x in range(L) if x % 3 == 0]
            for b1 in range(1, L, 3):
                for b2 in range(2, L, 3):
                    for k in range(kmax + 1):
                        for D0 in itertools.combinations_with_replacement(m3, k): go(L, b1, b2, D0)
            print(f"  exh Z_{L}: every (S11) decoration with up to {kmax} multiples of 3: {per[L]} decorations, {time.time()-t0:.0f} s", flush=True)
    elif kind == "rand":
        mods = [15, 21, 33, 39, 105, 165, 195, 231, 273, 1155]
        while time.time() - t0 < secs:
            L = rng.choice(mods); Lp = L // 3
            rmax = 13 if L < 300 else 11
            r = rng.randint(2, rmax); m3 = [x for x in range(L) if x % 3 == 0]
            mode = rng.randrange(4)
            if mode == 0: pool = m3
            elif mode == 1: pool = [x for x in m3 if x % L != 0]
            elif mode == 2: pool = rng.sample(m3, min(len(m3), rng.randint(1, 4)))
            else: pool = [x for x in m3 if any(x % p == 0 for p in prime_factors(Lp))]
            D0 = [rng.choice(pool) for _ in range(r - 2)]
            b1 = rng.choice(range(1, L, 3))
            if rng.random() < 0.6:      # b2 = b1 modulo L'
                b2 = next(x for x in range(2, L, 3) if (x - b1) % Lp == 0)
            else: b2 = rng.choice(range(2, L, 3))
            go(L, b1, b2, D0)
    elif kind == "shaped":
        sets = [[3, 5], [3, 7], [3, 11], [3, 13], [3, 5, 7], [3, 5, 11], [3, 5, 13], [3, 7, 11], [3, 5, 7, 11], [3, 5, 7, 13]]
        while time.time() - t0 < secs:
            ps = rng.choice(sets); L, fam = family(ps); Lp = L // 3
            sub = [p for p in ps[1:] if rng.random() < 0.8]
            D0 = [(L // p) * t for p in sub for t in range(1, p)]
            while len(D0) > 12: D0.pop(rng.randrange(len(D0)))
            mode = rng.randrange(6)
            c = 0
            if mode == 1 and D0: c = rng.choice(D0)                     # b1 = b2 = an element of D0 modulo L'
            if mode == 2: c = rng.randrange(Lp) * 3
            if mode == 3 and D0:                                        # move, double or drop elements
                for _ in range(rng.randint(1, 3)):
                    i = rng.randrange(len(D0)); w = rng.randrange(3)
                    if w == 0: D0[i] = 3 * rng.randrange(Lp)
                    elif w == 1 and len(D0) < 12: D0.append(D0[i])
                    elif len(D0) > 1: D0.pop(i)
            if mode == 4 and len(D0) >= 2:                              # merge two singles into one element (nonzero mod two primes)
                i, j = rng.sample(range(len(D0)), 2); D0[i] = (D0[i] + D0[j]) % L; D0.pop(j)
            if mode == 5:                                               # extras: zeros and random multiples of 3
                for _ in range(rng.randint(1, 3)):
                    if len(D0) < 12: D0.append(rng.choice([0, 3 * rng.randrange(Lp)]))
            b1 = next(x for x in range(1, L, 3) if (x - c) % Lp == 0)
            if rng.random() < 0.8: b2 = next(x for x in range(2, L, 3) if (x - c) % Lp == 0)
            else: b2 = rng.choice(range(2, L, 3))
            go(L, b1, b2, D0)
    print(f"kind {kind}, seed {seed}: {stats['n']} decorations of shape (S11) on squarefree moduli; by modulus: {dict(sorted(per.items()))}")
    for k, v in stats.items(): print(f"  {k}: {v}" + (f" = {float(v):.9f}" if isinstance(v, Fr) else ""))
    print(f"  FAILURES: {len(fails)}"); [print("   ", x) for x in fails[:20]]
    print(f"  time {time.time()-t0:.0f} s")
if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
