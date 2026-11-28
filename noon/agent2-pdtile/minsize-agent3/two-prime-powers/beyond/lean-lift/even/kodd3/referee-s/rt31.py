"""Referee's test of (3.1) with the TRUE terms, on real decorations of shape (S11), all signings, from the definitions:
 K_other(D) <= E#{other-parity values of D met at the divisors made of 3 and S}
              + sum over the primes p >= 5 of L' outside S of [O_p + (1/2) sum_i B_(p^i)]
              + sum over the composite e | L' that are not S-divisors of (A_e + B_e/2),
 D° = D mod L' (r elements), D* = D without b_2, mod L'' = gcd(L', b_1 - b_2) (r - 1 elements),
 O_p = E#{values v !== r of D° met at the powers p^i, i >= 1},  A_e = P(v_e(D°) new at e, v_e !== r),  B_e = P(v_e(D*) new at e, v_e = r - 1 mod 2), 0 if e does not divide L'';
 'new at e': v_e exists and, for every prime p | e, v_(e/p) does not exist or differs from v_e.
 Also Lemma 4 (b) and my stronger form of Lemma 4 (a) are checked on the true terms.      usage: rt31.py seconds seed [gen2]"""
import sys, time, random, itertools
import numpy as np
from math import gcd
from fractions import Fraction as Fr
from rlib import *
from rt6 import make, make2, single_structure, count_other
if len(sys.argv) > 3 and sys.argv[3] == 'gen2': make = make2
from rnum import f

def new_prob(D, L, e, r_par, S_all, cache):
    """number of signings with v_e new at e and v_e = r_par (mod 2)"""
    def val(d):
        if d not in cache: cache[d] = values_at(D, d, S_all)
        return cache[d]
    ex, v = val(e); ok = ex & (((v - r_par) % 2) == 0)
    for p in factor(e):
        ex2, v2 = val(e // p); ok &= ~(ex2 & (v2 == v))
    return int(ok.sum())

secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
n = 0; cases = 0; fails = 0; eq = 0; pos_comp = 0; l4b = 0; l4a = 0; l4a_y = 0
while time.time() - t0 < secs:
    D, L = make(rng); r = len(D); fac = factor(L); P = sorted(p for p in fac if p >= 5)
    res3 = [b % 3 for b in D]; i1, i2 = res3.index(1), res3.index(2)
    Lp = L // 3 ** fac[3]; Lpp = gcd(Lp, D[i1] - D[i2])
    Do = [b % Lp for b in D]; Ds = [D[i] % Lpp for i in range(r) if i != i2]
    S_all = signings(r); S_star = signings(r - 1)
    Ktrue = count_other(D, L, divisors(L), S_all)
    co, cs = {}, {}
    A = {}; B = {}
    for e in divisors(Lp):
        if e == 1: continue
        A[e] = Fr(new_prob(Do, Lp, e, (r + 1) % 2, S_all, co), 1 << r)
        B[e] = Fr(new_prob(Ds, Lpp, e, (r - 1) % 2, S_star, cs), 1 << (r - 1)) if Lpp % e == 0 else Fr(0)
    O = {p: count_other(Do, Lp, [p ** i for i in range(1, fac[p] + 1)], S_all) for p in P}
    ss = {p: single_structure(D, L, p) for p in P}
    singles = [p for p in P if ss[p] is not None]
    b12 = {i1, i2}
    # Lemma 4 on the true terms
    for e in A:
        fe = factor(e)
        if len(fe) < 2: continue
        sp = [p for p in fe if ss[p] is not None and fe[p] == ss[p][0] + 1]
        for q, x in itertools.combinations(sp, 2):
            if set(ss[q][1]) & set(ss[x][1]):
                l4b += 1
                if A[e] or B[e]: fails += 1; print("FAILURE Lemma 4 (b)", D, L, e, flush=True)
        if len(fe) == 2:
            q, y = sorted(fe)
            for a, b in ((q, y), (y, q)):
                if ss[a] is not None and (set(ss[a][1]) & b12):
                    l4a += 1
                    if A[e] + B[e] / 2 > f(q) * f(y) / 4: fails += 1; print("FAILURE Lemma 4 (a)", D, L, e, flush=True)
                    if ss[b] is not None:
                        l4a_y += 1
                        if A[e] or B[e]: fails += 1; print("FAILURE of the stronger form of Lemma 4 (a) (term 0)", D, L, e, A[e], B[e], flush=True)
    for k in range(len(singles) + 1):
        for S in itertools.combinations(singles, k):
            VV = (3,) + S
            first = count_other(D, L, [d for d in divisors(L) if all(q in VV for q in factor(d))], S_all)
            rhs = first
            for p in P:
                if p not in S: rhs += O[p] + Fr(1, 2) * sum(B[p ** i] for i in range(1, fac[p] + 1))
            for e in A:
                fe = factor(e)
                if len(fe) >= 2 and not all(q in S for q in fe):
                    rhs += A[e] + B[e] / 2
                    if k == 0 and (A[e] or B[e]): pos_comp += 1
            cases += 1
            if Ktrue > rhs: fails += 1; print("FAILURE (3.1)", D, L, S, Ktrue, rhs, flush=True)
            if Ktrue == rhs: eq += 1
    n += 1
print("seed", seed, ": decorations", n, "; cases (decoration, S) of (3.1):", cases, "; failures:", fails, "; equality in", eq, "; positive composite terms (counted once per decoration):", pos_comp)
print("Lemma 4 (b) cases (e, incompatible pair at first live levels):", l4b, "; Lemma 4 (a) cases (e with two primes, one of type 3):", l4a, "of which the other prime has the single structure (term 0 claimed by the referee):", l4a_y)
