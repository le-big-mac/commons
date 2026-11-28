"""Test of Theorem 3 on whole decorations of shape (S11), from the definitions (all signings; slib.py).
usage: t3.py seed seconds
D on Z_L, L = 3M: b_1 = 1, b_2 = 2 (mod 3), the others = 0 (mod 3).  S: primes >= 5 of M at which D has the single structure
(level j_p), the singles of 3 and of the primes of S pairwise disjoint.  The other primes of M: anything.
Checked for every decoration:
 [W]   E #(other-parity values of D met at divisors of L composed of 3 and the primes of S) = K_fam({3} u S)  (exactly);
 [ACC] K_other(D) <= E|W_odd| + sum_{p not in S} (O_p + (1/2) sum_i B_(p^i)) + sum over the composite e | L' with a prime
       outside S of (A_e + B_e/2), with the true terms from D° and D*;
 [T3]  K_other(D) <= K_fam({3} u S) + SQ(P) - SQ(S), P the primes of L' (the statement of Theorem 3)."""
import sys, time, random, itertools, math
import numpy as np
from fractions import Fraction as Fr
from slib import divisors, factor, signings, values, crt
def f(p): return Fr(1, 2**(p - 2))
def kfam_sigma(V):
    tot = Fr(0)
    for k in range(1, len(V) + 1):
        for F in itertools.combinations(V, k):
            sums = {0}
            for p in F: sums |= {s + p for s in sums}
            pr = Fr(1)
            for p in V: pr *= f(p) if p in F else 1 - f(p)
            tot += pr * len(sums)
    return tot / 2
def SQ(S):
    pr = Fr(1); e2 = Fr(0)
    for p in S: pr *= 1 + f(p)
    for p, q in itertools.combinations(S, 2): e2 += f(p) * f(q)
    return Fr(1, 2) + pr - 1 - e2 / 2

def newmask(vals, e):
    ex, v = vals[e]; new = ex.copy()
    for p in factor(e):
        ex2, v2 = vals[e // p]; new &= ~(ex2 & (v2 == v))
    return new, v
def distinct_count(cols, r, want_other, par_r):
    V = np.stack([np.where(ex, v, 10**9) for ex, v in cols], axis=1); V.sort(axis=1)
    first = np.ones_like(V, dtype=bool); first[:, 1:] = V[:, 1:] != V[:, :-1]
    par = ((V - par_r) % 2) != 0
    ok = first & (V < 10**9) & (par if want_other else ~par)
    return ok.sum(axis=1)
def gen(rng):
    M = rng.choice([35, 55, 35, 175, 245, 385, 65, 25, 125, 275])
    fac = factor(M); ps = sorted(fac)
    S = [p for p in ps if rng.random() < 0.75 and p <= 11]
    j = {p: rng.randint(0, fac[p] - 1) for p in S}
    need = sum(p - 1 for p in S) + 2
    if need > 15: return None
    r = rng.randint(need, min(15, need + 4))
    idx = list(range(2, r)); rng.shuffle(idx); A = {}; pos = 0
    for p in S: A[p] = idx[pos:pos + p - 1]; pos += p - 1
    few = {q: [rng.randrange(q**fac[q]) for _ in range(rng.choice([1, 2, 2, 3]))] for q in ps if q not in S}
    st = {q: rng.choice(["few", "zero", "singles", "pairs"]) for q in few}
    D = []
    for x in range(r):
        rm = [((1 if x == 0 else 2 if x == 1 else 0), 3)]
        for p in ps:
            m = p**fac[p]
            if p in S:
                top = max(1, m // p**(j[p] + 1))
                res = (A[p].index(x) + 1) * p**j[p] + p**(j[p] + 1) * rng.randrange(top) if x in A[p] else p**(j[p] + 1) * rng.randrange(top)
            elif st[p] == "zero": res = 0 if rng.random() < 0.8 else rng.choice(few[p])
            elif st[p] == "singles": res = (x % p) * (m // p) if rng.random() < 0.9 else 0
            elif st[p] == "pairs": res = ((x // 2) % p) * (m // p)
            else: res = rng.choice(few[p])
            rm.append((res % m, m))
        D.append(crt(rm))
    if rng.random() < 0.5:                      # b_1 = b_2 modulo M, so that D* lives on Z_M
        D[1] = crt([(2, 3), (D[0] % M, M)])
        for p in S:
            if (D[0] // p**j[p]) % p != 0: return None
    return 3 * M, M, fac, S, j, D
if __name__ == "__main__":
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    n = fails = 0; eqT3 = 0; nS = {}; maxr = 0; posout = 0; nearest = None
    while time.time() - t0 < secs:
        g = gen(rng)
        if g is None: continue
        L, M, fac, S, j, D = g; r = len(D)
        if S and rng.random() < 0.5: S = sorted(rng.sample(S, len(S) - 1))   # a smaller S: the theorem holds for it too
        n += 1; maxr = max(maxr, r); nS[len(S)] = nS.get(len(S), 0) + 1
        vals = {d: values(D, d) for d in divisors(L)}
        ko = Fr(int(distinct_count(list(vals.values()), r, True, r).sum()), 1 << r)
        Vt = [d for d in divisors(L) if all(p == 3 or p in S for p in factor(d))]
        w = Fr(int(distinct_count([vals[d] for d in Vt], r, True, r).sum()), 1 << r)
        kf = kfam_sigma(tuple([3] + S))
        ok = (w == kf)
        # D° and D*
        Do = [b % M for b in D]; M2 = math.gcd(M, D[0] - D[1]); Ds = [D[0] % M2] + [b % M2 for b in D[2:]]
        vo = {e: values(Do, e) for e in divisors(M)}; vs = {e: values(Ds, e) for e in divisors(M2)}
        acc = w
        for p in fac:
            if p in S: continue
            pw = [p**i for i in range(0, fac[p] + 1)]
            Op = Fr(int(distinct_count([vo[e] for e in pw], r, True, r).sum()), 1 << r)
            Bp = Fr(0)
            for e in pw[1:]:
                if M2 % e == 0:
                    nw, v = newmask(vs, e); Bp += Fr(int((nw & (((v - (r - 1)) % 2) == 0)).sum()), 1 << (r - 1))
            acc += Op + Bp / 2
        for e in divisors(M):
            fe = factor(e)
            if len(fe) < 2 or all(p in S for p in fe): continue
            nw, v = newmask(vo, e); Ae = Fr(int((nw & (((v - r) % 2) != 0)).sum()), 1 << r); Be = Fr(0)
            if M2 % e == 0:
                nw, v = newmask(vs, e); Be = Fr(int((nw & (((v - (r - 1)) % 2) == 0)).sum()), 1 << (r - 1))
            if Ae + Be > 0: posout += 1
            acc += Ae + Be / 2
        bound = kf + SQ(tuple(sorted(fac))) - SQ(tuple(S))
        if not ok or ko > acc or ko > bound:
            fails += 1; print("FAILURE", L, S, j, D, "K_other", ko, "W", w, "K_fam", kf, "acc", acc, "bound", bound, flush=True)
        if ko == bound: eqT3 += 1
        if nearest is None or bound - ko < nearest[0]: nearest = (bound - ko, L, S, D)
    print("seed", seed, "decorations", n, "largest size", maxr, "by #S", dict(sorted(nS.items())), "failures", fails)
    print("K_other equal to the bound of Theorem 3:", eqT3, "; composite terms with a prime outside S that were positive:", posout)
    print("nearest to the bound:", nearest)
