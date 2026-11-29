# Lemmas S, M, P state by state (= signing by signing), from their statements.
# usage: testlem.py S|M|P seed n
import sys, random, itertools, time
import numpy as np
from ev import *

def rand_dec(rng, L, gmin, gmax, mmax, pmul=0.5):
    ps = primes_of(L)
    groups = []
    for _ in range(rng.randint(gmin, gmax)):
        x = rng.randrange(L)
        if rng.random() < pmul: x = (x * rng.choice(ps)) % L
        if rng.random() < pmul / 2: x = (x * rng.choice(ps)) % L
        groups.append((x, rng.randint(1, mmax)))
    return groups

def test_S(rng, n):
    mods = [9, 27, 45, 63, 75, 81, 135, 147, 225, 441, 675]
    ndec = 0; ntr = 0; nval = 0; bad = 0
    for _ in range(n):
        L = rng.choice(mods); groups = rand_dec(rng, L, 2, 7, 3)
        S, W = states_of(groups); ds = divisors(L)
        ex, val = values(L, groups, S, ds)
        ndec += 1
        for j, d in enumerate(ds):
            for p in primes_of(d):
                if d % (p * p): continue
                m0 = np.array([x % p == 0 for x, _ in groups])
                e0, v0 = values(L, groups, S, [d], mask=m0)
                rhs = e0[:, 0].copy()
                for t in range(1, p):
                    mt = np.array([x % p == t for x, _ in groups])
                    et, vt = values(L, groups, S, [d], mask=mt)
                    rhs &= et[:, 0] & (vt[:, 0] == 0)
                b = (rhs != ex[:, j]) | (rhs & (v0[:, 0] != val[:, j]))
                ntr += S.shape[0]; nval += int(ex[:, j].sum()); nb = int(b.sum()); bad += nb
                if nb: print("FAILURE S", L, groups, d, p, flush=True)
    print(f"Lemma S: {ndec} decorations, {ntr} triples (state, d, p), {nval} with a value, failures {bad}")

def test_M(rng, n):
    mods = [15, 21, 33, 45, 63, 75, 105, 135, 165, 225, 315]
    ndec = 0; ntr = 0; nval = 0; bad = 0; nd1 = 0; ndg = 0
    for _ in range(n):
        L = rng.choice(mods); groups = rand_dec(rng, L, 2, 7, 3)
        S, W = states_of(groups); ds = divisors(L)
        ex, val = values(L, groups, S, ds)
        ndec += 1
        for j, d in enumerate(ds):
            exact = [p for p in primes_of(d) if d % (p * p)]
            for rr in range(1, len(exact) + 1):
                for Q in itertools.combinations(exact, rr):
                    dp = d
                    for q in Q: dp //= q
                    rhs = np.ones(S.shape[0], dtype=bool); vref = None
                    for c in itertools.product(*[range(1, q) for q in Q]):
                        mask = np.array([all((x % q) in (0, ci) for q, ci in zip(Q, c)) for x, _ in groups])
                        sign = [(-1) ** sum(1 for q in Q if x % q) for x, _ in groups]
                        e, v = values(L, groups, S, [dp], mask=mask, sign=sign)
                        rhs &= e[:, 0]
                        if vref is None: vref = v[:, 0].copy()
                        else: rhs &= (v[:, 0] == vref)
                    b = (rhs != ex[:, j]) | (rhs & (vref != val[:, j]))
                    ntr += S.shape[0]; nval += int(ex[:, j].sum()); nb = int(b.sum()); bad += nb
                    if dp == 1: nd1 += 1
                    else: ndg += 1
                    if nb: print("FAILURE M", L, groups, d, Q, flush=True)
    print(f"Lemma M: {ndec} decorations, {ntr} triples (state, d, set of primes), {nval} with a value, "
          f"(d, set) with d'=1: {nd1}, with d'>1: {ndg}, failures {bad}")

def test_P(rng, n):
    pairs = [(9, 5), (9, 25), (27, 5), (3, 25), (9, 7), (5, 7), (15, 7), (3, 35), (45, 7), (25, 7), (5, 49), (9, 35)]
    ndec = 0; npr = 0; nval = 0; bad = 0; setbad = 0
    for _ in range(n):
        La, Lb = rng.choice(pairs); L = La * Lb
        ga = [((Lb * x) % L, m) for x, m in rand_dec(rng, La, 1, 4, 3)]
        gb = [((La * x) % L, m) for x, m in rand_dec(rng, Lb, 1, 4, 3)]
        groups = ga + gb
        ma = np.array([True] * len(ga) + [False] * len(gb)); mb = ~ma
        S, W = states_of(groups); ds = divisors(L)
        ex, val = values(L, groups, S, ds)
        dsa = divisors(La); dsb = divisors(Lb)
        ea, va = values(L, groups, S, dsa, mask=ma); eb, vb = values(L, groups, S, dsb, mask=mb)
        ndec += 1
        for j, d in enumerate(ds):
            da = math.gcd(d, La); db = math.gcd(d, Lb)
            ia = dsa.index(da); ib = dsb.index(db)
            rhs = ea[:, ia] & eb[:, ib]; v = va[:, ia] + vb[:, ib]
            b = (rhs != ex[:, j]) | (rhs & (v != val[:, j]))
            npr += S.shape[0]; nval += int(ex[:, j].sum()); nb = int(b.sum()); bad += nb
            if nb: print("FAILURE P", L, groups, d, flush=True)
        # the sumset statement V(D) = V(D_a) + V(D_b)
        for i in range(0, S.shape[0], max(1, S.shape[0] // 50)):
            VA = set(int(t) for t, e in zip(va[i], ea[i]) if e); VB = set(int(t) for t, e in zip(vb[i], eb[i]) if e)
            VD = set(int(t) for t, e in zip(val[i], ex[i]) if e)
            if VD != {a + b_ for a in VA for b_ in VB}: setbad += 1
    print(f"Lemma P: {ndec} decorations, {npr} pairs (state, divisor), {nval} with a value, failures {bad}, sumset failures (sampled states) {setbad}")

if __name__ == "__main__":
    import math
    which = sys.argv[1]; rng = random.Random(int(sys.argv[2])); n = int(sys.argv[3])
    t0 = time.time()
    {"S": test_S, "M": test_M, "P": test_P}[which](rng, n)
    print(f"{time.time()-t0:.0f} s")
