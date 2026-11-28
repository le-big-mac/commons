"""Referee's test on REAL decorations of shape (S11), all signings, from the definition (rlib.py):
 [32]  (3.2) for every set S of single primes >= 5:  K_other(D) <= E#{other-parity values met at the divisors made of 3 and S}
        + SQ(P) - SQ(S) - (1/4) sum of f_p over the p in P - S without the single structure     (P = the primes >= 5 of L)
 [33]  (3.3) when the primes of {3} u S are pairwise compatible: K_other(D) <= K_fam(3 u S) + SQ(P) - SQ(S); and the first term of
        [32] equals K_fam(3 u S) then (Corollary 2 (a)); in general it equals my own N of the system (Corollary 2 (b), Theorem 1 (c)).
 [R]   the case rule of 2.4 with S_k = P:  K_other(D) <= SQ(P) - max over S' of [SQ(S') - U(H[S']) + deficits]  (types ns, 3, good).
usage: rt6.py seconds seed [gen2]   (gen2: the generator aimed at compatible single primes)"""
import sys, time, random, itertools
import numpy as np
from fractions import Fraction as Fr
from rlib import *
from rnum import Lister, SQset, kfam, f

def count_other(D, L, divs, S_all):
    r = len(D); vals = []
    for d in divs:
        ex, v = values_at(D, d, S_all)
        vals.append(np.where(ex & (((v - r) % 2) != 0), v, 10 ** 6))
    A = np.sort(np.stack(vals, axis=1), axis=1)
    cnt = (A[:, 0] != 10 ** 6).astype(np.int64) + ((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != 10 ** 6)).sum(axis=1)
    return Fr(int(cnt.sum()), 1 << r)

def single_structure(D, L, p):
    """(j, list of the indices of the singles in the order t = 1..p-1) or None"""
    a = factor(L)[p]; j = 0
    while j < a and all(b % p ** (j + 1) == 0 for b in D): j += 1
    if j >= a: return None
    cls = {}
    for i, b in enumerate(D):
        t = (b % p ** (j + 1)) // p ** j
        if t: cls.setdefault(t, []).append(i)
    if all(len(cls.get(t, [])) == 1 for t in range(1, p)): return j, [cls[t][0] for t in range(1, p)]
    return None

def n_system(Aset, primes_):
    """E[number of different sums over the odd sets T of flat pairwise compatible primes], by listing the signs of the ground set."""
    ground = sorted(set(x for p in primes_ for x in Aset[p])); idx = {x: i for i, x in enumerate(ground)}
    n = len(ground); tot = 0
    compat = {(p, q): not (set(Aset[p]) & set(Aset[q])) for p in primes_ for q in primes_}
    Ts = [T for k in range(1, len(primes_) + 1, 2) for T in itertools.combinations(primes_, k) if all(compat[(p, q)] for p, q in itertools.combinations(T, 2))]
    S = signings(n) if n else np.ones((1, 0), dtype=np.float32)
    flat = {}; sg = {}
    for p in primes_:
        s = S[:, [idx[x] for x in Aset[p]]].sum(axis=1); flat[p] = np.abs(s) == p - 1; sg[p] = np.sign(s).astype(np.int64)
    vals = []
    for T in Ts:
        ok = np.ones(len(S), dtype=bool); v = np.zeros(len(S), dtype=np.int64)
        for p in T: ok &= flat[p]; v += p * sg[p]
        vals.append(np.where(ok, v, 10 ** 6))
    A = np.sort(np.stack(vals, axis=1), axis=1)
    cnt = (A[:, 0] != 10 ** 6).astype(np.int64) + ((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != 10 ** 6)).sum(axis=1)
    return Fr(int(cnt.sum()), 1 << n)

def make(rng):
    M = rng.choice([5, 7, 25, 35, 35, 35, 55, 65, 175, 245, 385, 125, 77, 275])
    a3 = rng.choice([1, 1, 2]); L = 3 ** a3 * M; fac = factor(L)
    r = rng.randrange(4, 16)
    res = {p: [0] * r for p in fac}
    res[3][0] = 1 + 3 * rng.randrange(3 ** (a3 - 1)); res[3][1] = 2 + 3 * rng.randrange(3 ** (a3 - 1))
    for i in range(2, r): res[3][i] = 3 * rng.randrange(3 ** (a3 - 1))
    for p, a in fac.items():
        if p == 3: continue
        kind = rng.choice(["single", "single", "single", "broken", "few", "random", "zero"])
        if kind in ("single", "broken"):
            if r < p - 1: kind = "few"
            else:
                j = rng.randrange(a)
                w3 = rng.random()
                pool = list(range(r))
                # weight towards sharing with b_1/b_2 or with earlier singles sometimes
                A = rng.sample(pool, p - 1)
                if w3 < 0.3: A = rng.sample(pool[2:], p - 1) if r - 2 >= p - 1 else A
                for i in range(r):
                    t = (A.index(i) + 1) if i in A else 0
                    res[p][i] = (t * p ** j + p ** (j + 1) * rng.randrange(p ** (a - j - 1))) % p ** a
                if kind == "broken":
                    i = rng.randrange(r); res[p][i] = rng.randrange(p ** a)
        if kind == "few":
            vals = [rng.randrange(p ** a) for _ in range(rng.randrange(1, 4))] + [0]
            for i in range(r): res[p][i] = rng.choice(vals)
        elif kind == "random":
            for i in range(r): res[p][i] = rng.randrange(p ** a)
    mods = [p ** a for p, a in fac.items()]
    D = [crt([res[p][i] for p in fac], mods) for i in range(r)]
    return D, L

def make2(rng):
    """generator aimed at COMPATIBLE single primes (positive composite terms): the singles of each prime are taken, with probability 0.75,
    among the elements that are not b_1, b_2 and not singles of an earlier prime."""
    M = rng.choice([35, 35, 35, 35, 55, 55, 65, 175, 245, 77, 385])
    a3 = rng.choice([1, 1, 1, 2]); L = 3 ** a3 * M; fac = factor(L)
    ps = [p for p in fac if p != 3]
    need = 2 + sum(p - 1 for p in ps)
    r = rng.randrange(min(need, 16), min(need, 16) + 2) if need <= 17 else rng.randrange(12, 17)
    if M == 65: r = rng.choice([16, 17, 18])
    res = {p: [0] * r for p in fac}
    res[3][0] = 1 + 3 * rng.randrange(3 ** (a3 - 1)); res[3][1] = 2 + 3 * rng.randrange(3 ** (a3 - 1))
    for i in range(2, r): res[3][i] = 3 * rng.randrange(3 ** (a3 - 1))
    used = {0, 1}
    for p in ps:
        a = fac[p]; kind = rng.choice(["single"] * 5 + ["broken", "few", "zero"])
        if kind in ("single", "broken"):
            free = [x for x in range(r) if x not in used]
            if len(free) >= p - 1 and rng.random() < 0.75: A = rng.sample(free, p - 1)
            elif r >= p - 1: A = rng.sample(range(r), p - 1)
            else: kind = "few"; A = None
            if A is not None:
                used |= set(A); j = rng.randrange(a)
                for i in range(r):
                    t = (A.index(i) + 1) if i in A else 0
                    res[p][i] = (t * p ** j + p ** (j + 1) * rng.randrange(p ** (a - j - 1))) % p ** a
                if kind == "broken":
                    i = rng.randrange(r); res[p][i] = rng.randrange(p ** a)
        if kind == "few":
            vals = [rng.randrange(p ** a) for _ in range(rng.randrange(1, 4))] + [0]
            for i in range(r): res[p][i] = rng.choice(vals)
    mods = [p ** a for p, a in fac.items()]
    D = [crt([res[p][i] for p in fac], mods) for i in range(r)]
    return D, L

if __name__ == "__main__":
    secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    if len(sys.argv) > 3 and sys.argv[3] == "gen2": make = make2
    n = 0; fails = 0; kinds = {}; eq32 = 0; eqR = 0; n32 = 0; ncor2 = 0; nsys = 0
    while time.time() - t0 < secs:
        D, L = make(rng); r = len(D); fac = factor(L); P = sorted(p for p in fac if p >= 5)
        n1 = [b % 3 for b in D]
        assert n1.count(1) == 1 and n1.count(2) == 1
        S_all = signings(r)
        Ktrue = count_other(D, L, divisors(L), S_all)
        ss = {p: single_structure(D, L, p) for p in P}
        b12 = {n1.index(1), n1.index(2)}
        types = {}
        for p in P:
            if ss[p] is None: types[p] = "ns"
            elif set(ss[p][1]) & b12: types[p] = "3"
            else: types[p] = "good"
        good = [p for p in P if types[p] == "good"]; singles = [p for p in P if ss[p] is not None]
        edges = frozenset(frozenset((p, q)) for p, q in itertools.combinations(good, 2) if set(ss[p][1]) & set(ss[q][1]))
        Aset = {p: ss[p][1] for p in singles}; Aset[3] = sorted(b12)
        # [32], [33] for every S of single primes
        for k in range(len(singles) + 1):
            for S in itertools.combinations(singles, k):
                VV = (3,) + S
                divs = [d for d in divisors(L) if all(q in VV for q in factor(d))]
                first = count_other(D, L, divs, S_all)
                rhs = first + SQset(P) - SQset(S) - Fr(1, 4) * sum(f(p) for p in P if p not in S and ss[p] is None)
                n32 += 1
                if Ktrue > rhs: fails += 1; print("FAILURE [32]", D, L, S, Ktrue, rhs, flush=True)
                if Ktrue == rhs: eq32 += 1
                Nsys = n_system(Aset, VV); nsys += 1
                if Nsys != first: fails += 1; print("FAILURE [Cor 2 (b): N of the system]", D, L, S, first, Nsys, flush=True)
                if all(not (set(Aset[p]) & set(Aset[q])) for p, q in itertools.combinations(VV, 2)):
                    ncor2 += 1
                    if first != kfam(VV): fails += 1; print("FAILURE [Cor 2 (a)]", D, L, S, first, kfam(VV), flush=True)
        # [R]
        Lst = Lister(P); best, Sp = Lst.bound(types, edges)
        bound = SQset(P) - best
        if Ktrue > bound: fails += 1; print("FAILURE [R]", D, L, types, sorted(map(sorted, edges)), Ktrue, bound, flush=True)
        if Ktrue == bound: eqR += 1
        key = (len(P), sum(t == "ns" for t in types.values()), sum(t == "3" for t in types.values()), len(good), len(edges))
        kinds[key] = kinds.get(key, 0) + 1; n += 1
    print("seed", seed, ": decorations", n, "; failures", fails, "; %.0f s" % (time.time() - t0))
    print("[32] cases (decoration, S):", n32, "with equality:", eq32, "; [Cor 2 (a)] cases:", ncor2, "; N of the system compared:", nsys, "; [R] equality in", eqR)
    print("by kind (primes >= 5 of L, #ns, #type 3, #good, #edges): count")
    for k in sorted(kinds): print("   ", k, kinds[k])
