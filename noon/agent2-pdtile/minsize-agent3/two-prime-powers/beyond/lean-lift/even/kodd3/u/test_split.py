# test_split.py -- the split used in the proof of U8 (b), signing by signing, on decorations of shape (S11):
#   #(values of the other parity of D met at no divisor of L_0)
#      <=  sum_{p > P} [ #(other-parity values of D° met at powers of p) + [e1=e2] * sum_i [v_(p^i)(D*) new, parity r-1] ]
#        + sum over composite e not dividing L_0' of ( [v_e(D°) new, other parity] + [e1=e2] * [v_e(D*) new, parity r-1] ),
# and  K_other(D) = K_other(D mod L_0) + E[left side].   L_0 = the part of L with primes <= P.  All from the definitions (ulib.py).
# usage: test_split.py seed seconds
import sys, time, random
from fractions import Fraction
import numpy as np
from ulib import Scan, prime_factors, divisors, distinct_count

def make_scan(L, D, i1=None, i2=None, star=False):
    sc = Scan(L, D)
    if star:   # D*: drop b_2, flip the sign of b_1
        sc.h[i2] = 0; sc.c[i2] = 0; sc.h[i1] *= -1; sc.c[i1] *= -1
        for d in sc.divs:
            sc.M[d] = sc.M[d].copy(); sc.M[d][i2] = 0; sc.M[d][i1] *= -1
    return sc

def gen(rng):
    L3, Lp = rng.choice([(3, 35), (3, 35), (9, 35), (3, 385), (3, 385), (3, 175), (3, 245), (3, 55), (3, 77)])
    L = L3 * Lp; primes = prime_factors(Lp)
    def el(res3, mult_of=1):
        while True:
            x = rng.randrange(L)
            if x % 3 == res3 and x % mult_of == 0 and (res3 or x % L3 == 0 or rng.random() < 0.3): return x
    kind = rng.randrange(4)
    D0 = []
    if kind <= 1:      # singles of some primes among the multiples of 3, with extras
        for p in primes:
            if rng.random() < 0.8:
                cof = Lp
                while cof % p == 0: cof //= p
                m = 3 * cof if rng.random() < 0.7 else 3 * rng.choice([q for q in primes if q != p] + [1])
                for t in range(1, p): D0.append((m * t) % L)
        for _ in range(rng.choice([0, 0, 1, 2])): D0.append(el(0))
    else:
        for _ in range(rng.randint(2, 9)): D0.append(el(0))
    D0 = [x - x % 3 if x % 3 else x for x in D0]
    D0 = [x for x in D0 if x % 3 == 0][:13]
    b1 = el(1)
    if rng.random() < 0.75:   # b_2 = b_1 modulo L' (so that D* has the divisors of L')
        b2 = next(x for x in range(b1 % Lp, 10 * L, Lp) if x % 3 == 2) % L
        if b2 % 3 != 2: b2 = el(2)
    else: b2 = el(2)
    if rng.random() < 0.5:    # b_1, b_2 = 0 modulo L'
        c = next((x for x in range(0, L, Lp) if x % 3 == 1), None); d = next((x for x in range(0, L, Lp) if x % 3 == 2), None)
        if c is not None and d is not None: b1, b2 = c, d
    if not D0: D0 = [0]
    D = [D0[0], b1, b2] + D0[1:]
    return L, L3, Lp, D

def run_one(L, L3, Lp, D, P):
    r = len(D); i1, i2 = 1, 2; b1, b2 = D[1], D[2]
    a3 = L3; Lq = Lp; Lpp = np.gcd(Lq, (b1 - b2) % L if (b1 - b2) % L else Lq)
    Lpp = int(np.gcd(Lq, abs(b1 - b2))) if b1 != b2 else Lq
    L0p = 1
    for p in prime_factors(Lq):
        if p <= P:
            while (Lq // L0p) % p == 0 and Lq % (L0p * p) == 0: L0p *= p
    L0 = a3 * L0p
    scD = make_scan(L, D); scO = make_scan(Lq, [x % Lq for x in D])
    scS = make_scan(Lpp, [x % Lpp for x in D], i1, i2, star=True) if Lpp > 1 else None
    assert scD.nlo == scO.nlo
    dD = scD.divs; dO = scO.divs; dS = scS.divs if scS else []
    othD = scD.par_other
    in0 = np.array([L0 % d == 0 for d in dD])
    bigp = [p for p in prime_factors(Lq) if p > P]
    tot = {"K": 0, "K0": 0, "T": 0, "R": 0}; viol = 0
    gO = scO.chunks(); gS = scS.chunks() if scS else None
    for k, has, val, v1 in scD.chunks():
        _, hasO, valO, v1O = next(gO)
        n = has.shape[0]
        s = scD.signs_for(k, np.arange(n)).astype(np.int64)
        eq = s[:, i1] == s[:, i2]
        if scS:
            _, hasS, valS, _ = next(gS)
            v1S = v1 + s[:, i2] + 2 * s[:, i1]
        # left side
        ho = has & othD[None, :]
        cntK = distinct_count(val, ho); cntK0 = distinct_count(val, ho & in0[None, :])
        T = cntK - cntK0
        # right side
        R = np.zeros(n, dtype=np.int64)
        odd = lambda V: ((V - r) % 2) == 1
        def new_at(divs, hasX, valX, v1X, e):
            j = divs.index(e); ok = hasX[:, j] & odd(valX[:, j])
            for q in prime_factors(e):
                f_ = e // q
                if f_ == 1: ok &= valX[:, j] != v1X
                else:
                    jj = divs.index(f_); ok &= ~(hasX[:, jj] & (valX[:, jj] == valX[:, j]))
            return ok
        for p in bigp:
            cols = np.array([len(prime_factors(e)) == 1 and e % p == 0 for e in dO])
            R += distinct_count(valO, hasO & cols[None, :] & odd(valO))
            if scS:
                for e in dS:
                    if len(prime_factors(e)) == 1 and e % p == 0: R += (eq & new_at(dS, hasS, valS, v1S, e))
        for e in dO:
            if len(prime_factors(e)) >= 2 and L0p % e != 0: R += new_at(dO, hasO, valO, v1O, e)
        for e in dS:
            if len(prime_factors(e)) >= 2 and L0p % e != 0: R += (eq & new_at(dS, hasS, valS, v1S, e))
        viol += int((T > R).sum())
        tot["K"] += int(cntK.sum()); tot["K0"] += int(cntK0.sum()); tot["T"] += int(T.sum()); tot["R"] += int(R.sum())
    return tot, viol

if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    n = 0; npos = 0; neq = 0; nstrict = 0; sizes = set(); mods = {}
    while time.time() - t0 < secs:
        L, L3, Lp, D = gen(rng)
        if len(D) > 16: continue
        ps = prime_factors(Lp)
        P = rng.choice([3] + ps[:-1])
        tot, viol = run_one(L, L3, Lp, D, P)
        assert viol == 0, ("the split fails for some signing", L, D, P)
        assert tot["K"] == tot["K0"] + tot["T"] and tot["T"] <= tot["R"]
        n += 1; npos += tot["T"] > 0; neq += (tot["T"] == tot["R"] and tot["T"] > 0); nstrict += tot["T"] < tot["R"]; sizes.add(len(D)); mods[L] = mods.get(L, 0) + 1
    print("seed", seed, ": decorations of shape (S11):", n, "; sizes", min(sizes), "to", max(sizes), "; moduli", dict(sorted(mods.items())),
          "; with values met at no divisor of L_0:", npos, "(equality of the two sides in", neq, "; strict in", nstrict, "of all) ; NO FAILURE (the inequality holds for every signing with the first sign +)")
