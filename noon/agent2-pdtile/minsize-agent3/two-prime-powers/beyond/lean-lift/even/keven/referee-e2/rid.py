# Referee's test of Lemmas 1, 2 (identities, signing by signing) and Lemma 3 (E N <= 1/2 + sigma_0), exact.
import sys, time, random
import numpy as np
from fractions import Fraction as F
from collections import Counter
from rk import divisors, popcount
from rtest import ex_const, bit, crt, mutate, SBAR
def lemma12(D, L, st):
    r = len(D); n = 1 << (r-1)
    c0 = [1 if b % 3 == 0 else 0 for b in D]; c1 = [1 if b % 3 == 1 else 0 for b in D]; c2 = [1 if b % 3 == 2 else 0 for b in D]
    for d in divisors(L):
        if d % 3: continue
        ex, const = ex_const(D, d)
        if d % 9 == 0:
            e1, k1 = ex_const(D, d, c1); e2, k2 = ex_const(D, d, c2); e0, k0 = ex_const(D, d, c0)
            rhs = e1 & (k1 == 0) & e2 & (k2 == 0) & e0
            # v_(d/3)(D_0/3) on Z_(L/3)
            D3 = [(b // 3) if b % 3 == 0 else 0 for b in D]
            e3, k3 = ex_const(D3, d // 3, c0)
            ok = np.array_equal(ex, rhs) and np.array_equal(const[ex], k0[ex]) and np.array_equal(e0, e3) and np.array_equal(k0[e0], k3[e0])
            st["pairs 9|d"] += 1
            if ex.any(): st["pairs 9|d with a value"] += 1
            if not ok: st["FAIL"].append(("Lemma1", D, L, d))
        else:
            m = d // 3
            cA = [a - b for a, b in zip(c1, c2)]; cB = [a - b for a, b in zip(c0, c1)]
            eA, kA = ex_const(D, m, cA); eB, kB = ex_const(D, m, cB)
            rhs = eA & (kA == 0) & eB
            ok = np.array_equal(ex, rhs) and np.array_equal(const[ex], kB[ex])
            st["pairs 3||d"] += 1
            if ex.any(): st["pairs 3||d with a value"] += 1
            if not any(c1) or not any(c2):
                em, km = ex_const(D, m)
                st["pairs 3||d, one class empty"] += 1
                if not (np.all(em[ex]) and np.array_equal(const[ex], km[ex])): st["FAIL"].append(("Lemma2-last", D, L, d))
            if not ok: st["FAIL"].append(("Lemma2", D, L, d))
def lemma3(C, L, st, want=False):
    r = len(C); n = 1 << (r-1)
    M = L
    while M % 3 == 0: M //= 3
    other = np.uint64(0)
    for v in range(-r, r+1):
        if (v - r) % 2: other |= np.uint64(1) << np.uint64(v + r)
    best = F(0); i = 1
    while L % (3**i) == 0:
        msk = np.zeros(n, dtype=np.uint64)
        for m in divisors(M):
            ex, const = ex_const(C, 3**i * m)
            if ex.any(): msk[ex] |= bit(-const[ex], r)
        EN = F(int(popcount(msk & other).sum()), n)
        st["pairs (decoration, level)"] += 1
        if EN > 0: st["pairs with E N > 0"] += 1
        if EN > st["maxEN"][0]: st["maxEN"] = (EN, sorted(C), L, i)
        if EN >= F(1, 2): st["pairs with E N >= 1/2"] += 1
        if EN > SBAR: st["FAIL"].append(("Lemma3", C, L, i, str(EN)))
        best = max(best, EN); i += 1
    return best
if __name__ == "__main__":
    seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed)
    st = Counter(); st = {"FAIL": [], "maxEN": (F(0), None, None, None), **{k: 0 for k in ["pairs 9|d", "pairs 9|d with a value", "pairs 3||d", "pairs 3||d with a value", "pairs 3||d, one class empty", "pairs (decoration, level)", "pairs with E N > 0", "pairs with E N >= 1/2", "decorations for Lemmas 1, 2", "decorations for Lemma 3 (random)", "decorations for Lemma 3 (climb)"]}}
    t0 = time.time()
    mods = [9, 27, 45, 63, 81, 135, 189, 225, 315, 405, 675, 945, 15, 21, 105]
    def gen():
        L = rng.choice(mods); r = rng.randint(2, 11); k = rng.random()
        if k < 0.35: D = [rng.randrange(L) for _ in range(r)]
        elif k < 0.7:
            D = []
            for _ in range(r):
                p = rng.choice([q for q in (3, 5, 7, 9, 27) if L % q == 0])
                D.append((rng.randrange(0, p) * (L // p) + (rng.random() < 0.25) * rng.randrange(L)) % L)
        else:
            D = [rng.choice([1, 4, 7, 2, 5, 8, 10, 19, 11, 20]) % L for _ in range(rng.randint(1, 6))] + [3*rng.randrange(L//3) for _ in range(rng.randint(0, 6))]
        return D, L
    while time.time() - t0 < budget * 0.35:
        D, L = gen(); lemma12(D, L, st); st["decorations for Lemmas 1, 2"] += 1
    while time.time() - t0 < budget * 0.6:
        D, L = gen(); lemma3(D, L, st); st["decorations for Lemma 3 (random)"] += 1
    # climb E N from aimed seeds: single elements in the classes 1, 2 (congruent modulo the primes >= 5), multiples of 3 besides
    C12 = [crt((1,0,0),(3,5,7)), crt((2,0,0),(3,5,7))] + [crt((0,a,0),(3,5,7)) for a in range(1,5)] + [crt((0,0,a),(3,5,7)) for a in range(1,7)]
    seeds = [([1, 2], 3), (C12, 105), ([35, 70, 21, 42, 63, 84], 105), ([5, 10, 3, 6, 9, 12], 15), ([3*x for x in C12] + [1], 315)[:1] and ([3, 6], 9), ([3*x for x in C12], 315), ([7, 14, 3, 6, 9, 12, 15, 18], 21), ([35, 70, 0, 21, 21, 42, 42], 105), ([5, 10, 3, 3, 6, 6, 9, 12], 15)]
    while time.time() - t0 < budget:
        C, L = rng.choice(seeds); cur = list(C); b = lemma3(cur, L, st); st["decorations for Lemma 3 (climb)"] += 1
        t1 = min(t0 + budget, time.time() + budget/60)
        while time.time() < t1:
            new = mutate(cur, L, rng, 14)
            if not new: continue
            b2 = lemma3(new, L, st); st["decorations for Lemma 3 (climb)"] += 1
            if b2 >= b: cur, b = new, b2
    for k, v in st.items():
        if k != "FAIL": print(k, ":", v if k != "maxEN" else (str(v[0]), float(v[0]), v[1:]))
    print("FAILURES:", len(st["FAIL"]))
    for f in st["FAIL"][:20]: print("  ", f)
