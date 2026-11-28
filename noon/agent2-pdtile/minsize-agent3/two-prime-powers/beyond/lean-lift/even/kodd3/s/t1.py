"""Test of Theorem 1 (structure) signing by signing, from the definitions (slib.py).
usage: t1.py seed seconds mode     mode: sq (squarefree), deep (levels j>0 and higher powers), out (primes outside V)
For a random decoration D on Z_L with the single structure at each prime of a set V (levels j_p), and EVERY divisor d of L:
 direct:   exists/value of v_d for every signing (remainder modulo Phi_d);
 predicted (Theorem 1): i_p = v_p(d).  If some p in V has i_p >= j_p+2: no value.  Else T = {p in V: i_p = j_p+1},
   e0 = d / prod_{p in V} p^(i_p); a value exists iff (a) every p in T is flat (its p-1 singles have equal signs, e_p),
   (b) the singles of different primes of T are disjoint, (c) for p in T the p-singles are pairwise congruent mod e0,
   (d) the remainder of sum_b eps_b X^(b mod e0) - sum_{p in T} p e_p X^(a_p mod e0) modulo Phi_e0 is a constant -v.
Also, when every prime of L is in V: K_other(D) counted from the direct values is compared with the family's value
K_fam(V) (formula by subset sums) -- equal when the singles are pairwise disjoint, and reported otherwise."""
import sys, time, random, itertools
import numpy as np
from fractions import Fraction as Fr
from slib import divisors, factor, redmat, signings, reduce_all, values, crt

def kfam(primes):
    """K_other of the family on these primes: (1/2) E[sigma(F); F nonempty] (Road C, C1 (a)); recomputed here"""
    tot = Fr(0)
    for k in range(1, len(primes) + 1):
        for F in itertools.combinations(primes, k):
            sums = {0}
            for p in F: sums |= {s + p for s in sums}
            pr = Fr(1)
            for p in primes: pr *= Fr(1, 2**(p - 2)) if p in F else 1 - Fr(1, 2**(p - 2))
            tot += pr * len(sums)
    return tot / 2

def gen(rng, mode):
    if mode == "sq":
        Ls = [15, 21, 105, 105, 165, 195, 1155, 35, 385, 1155, 455]
    elif mode == "deep":
        Ls = [45, 75, 225, 135, 315, 525, 175, 245, 147, 375, 735, 1575]
    else:
        Ls = [105, 165, 195, 315, 525, 1155, 385, 735, 255, 1365]
    L = rng.choice(Ls); fac = factor(L); ps = sorted(fac)
    if mode == "out":
        k = rng.randint(1, len(ps) - 1); V = sorted(rng.sample(ps, k))
    else:
        V = ps if rng.random() < 0.7 else sorted(rng.sample(ps, rng.randint(1, len(ps))))
    need = max(p - 1 for p in V)
    if need > 14: return None
    tot = sum(p - 1 for p in V)
    style = rng.choice(["disjoint", "overlap", "overlap", "nested"])
    rmax = 15 if L > 600 else 16
    if style == "disjoint" and tot <= rmax: r = rng.randint(tot, min(rmax, tot + 3))
    else:
        style = "overlap" if style == "disjoint" else style
        r = rng.randint(need, min(rmax, max(need, tot) + 2))
    j = {p: rng.randint(0, fac[p] - 1) for p in V}
    # which elements are the singles of p
    A = {}
    free = list(range(r)); rng.shuffle(free); pos = 0
    for p in V:
        if style == "disjoint": A[p] = free[pos:pos + p - 1]; pos += p - 1
        elif style == "nested": A[p] = list(range(p - 1)) if rng.random() < 0.8 else rng.sample(range(r), p - 1)
        else: A[p] = rng.sample(range(r), p - 1)
        rng.shuffle(A[p])
    outs = {q: [rng.randrange(q**fac[q]) for _ in range(rng.choice([1, 1, 2, 2, 3]))] for q in ps if q not in V}
    outstyle = {q: rng.choice(["few", "few", "zero", "singles"]) for q in outs}
    D = []
    for x in range(r):
        rm = []
        for p in ps:
            m = p**fac[p]
            if p in V:
                if x in A[p]: t = A[p].index(x) + 1; res = t * p**j[p] + p**(j[p] + 1) * rng.randrange(max(1, m // p**(j[p] + 1)))
                else: res = p**(j[p] + 1) * rng.randrange(max(1, m // p**(j[p] + 1)))
            else:
                st = outstyle[p]
                if st == "zero": res = 0 if rng.random() < 0.8 else rng.choice(outs[p])
                elif st == "singles": res = (x % p) * (m // p) if rng.random() < 0.85 else 0
                else: res = rng.choice(outs[p])
            rm.append((res % m, m))
        D.append(crt(rm))
    return L, fac, V, j, A, D, style

def check(L, fac, V, j, A, D, stats):
    r = len(D); S = signings(r)
    # sanity: the single structure really holds
    for p in V:
        assert all(b % p**j[p] == 0 for b in D)
        cls = [(b // p**j[p]) % p for b in D]
        assert all(cls.count(t) == 1 for t in range(1, p)), "generator"
        assert sorted(A[p]) == sorted(x for x in range(r) if cls[x] != 0)
    flat = {}; sign = {}
    for p in V:
        cols = S[:, A[p]]; flat[p] = np.all(cols == cols[:, :1], axis=1); sign[p] = cols[:, 0]
    direct = {}
    for d in divisors(L):
        ex, v = values(D, d); direct[d] = (ex, v)
        ip = {p: 0 for p in V}; e0 = d
        for p in V:
            while e0 % p == 0: e0 //= p; ip[p] += 1
        key_T = None
        if any(ip[p] >= j[p] + 2 for p in V):
            pex = np.zeros(1 << r, dtype=bool); pv = None; kind = "deeper(none)"
        else:
            T = [p for p in V if ip[p] == j[p] + 1]
            red = any(0 < ip[p] <= j[p] for p in V)
            compat = all(not (set(A[p]) & set(A[q])) for p in T for q in T if p < q)
            cong = all(len({D[x] % e0 for x in A[p]}) == 1 for p in T)
            kind = "T%d,e0%s%s" % (len(T), "=1" if e0 == 1 else ">1", ",lower" if red else "")
            if not compat: pex = np.zeros(1 << r, dtype=bool); pv = None; kind += ",incompatible(none)"
            elif not cong: pex = np.zeros(1 << r, dtype=bool); pv = None; kind += ",notcongruent(none)"
            else:
                M = reduce_all(D, e0).copy(); R0 = redmat(e0); ok = np.ones(1 << r, dtype=bool)
                for p in T:
                    ok &= flat[p]
                    M -= (p * sign[p])[:, None] * R0[D[A[p][0]] % e0][None, :]
                nz = np.any(M[:, 1:] != 0, axis=1) if M.shape[1] > 1 else np.zeros(1 << r, dtype=bool)
                pex = ok & ~nz; pv = np.rint(-M[:, 0]).astype(np.int64)
        st = stats.setdefault(kind, [0, 0, 0])
        st[0] += 1
        if pex.any(): st[1] += 1
        bad = (pex != ex).any() or (pv is not None and (pv[pex] != v[pex]).any())
        if bad:
            st[2] += 1
            print("FAILURE", L, V, j, A, D, d, kind, flush=True)
    return direct

def kother_direct(direct, r):
    V = np.stack([np.where(ex, v, 10**9) for ex, v in direct.values()], axis=1); V.sort(axis=1)
    first = np.ones_like(V, dtype=bool); first[:, 1:] = V[:, 1:] != V[:, :-1]
    ok = first & (V < 10**9) & (((V - r) % 2) != 0)
    return Fr(int(ok.sum()), 1 << r)

if __name__ == "__main__":
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); t0 = time.time(); stats = {}; n = 0; sizes = {}
    fam_eq = fam_lt = fam_gt = 0; worst = None; ncompl = 0; bystyle = {}
    while time.time() - t0 < secs:
        g = gen(rng, mode)
        if g is None: continue
        L, fac, V, j, A, D, style = g
        direct = check(L, fac, V, j, A, D, stats); n += 1
        sizes[L] = max(sizes.get(L, 0), len(D)); bystyle[style] = bystyle.get(style, 0) + 1
        if V == sorted(fac) and 3 in V:
            ko = kother_direct(direct, len(D)); kf = kfam(V)
            disj = all(not (set(A[p]) & set(A[q])) for p in V for q in V if p < q)
            ncompl += 1
            if disj:
                if ko == kf: fam_eq += 1
                else: print("FAILURE: disjoint singles, K_other", ko, "family", kf, L, V, j, D, flush=True); fam_gt += 1
            else:
                if ko > kf:
                    fam_gt += 1; print("ABOVE THE FAMILY (overlapping singles):", ko, kf, L, V, j, A, D, flush=True)
                elif ko == kf: fam_eq += 1
                else: fam_lt += 1
                if worst is None or ko - kf > worst[0]: worst = (ko - kf, ko, kf, L, V, D)
    print("mode", mode, "seed", seed, "decorations", n, "by style", bystyle)
    print("largest size by modulus", dict(sorted(sizes.items())))
    print("kind of (decoration, divisor): pairs, with a predicted value at some signing, failures")
    for k in sorted(stats): print("  %-40s %8d %8d %4d" % (k, *stats[k]))
    print("total pairs", sum(s[0] for s in stats.values()), "failures", sum(s[2] for s in stats.values()))
    print("decorations with every prime of L in V (3 among them):", ncompl, "; K_other equal to the family's:", fam_eq,
          "below:", fam_lt, "above:", fam_gt)
    if worst: print("overlapping singles, the nearest to the family: K_other - K_fam =", worst[0], "=", float(worst[0]), worst[1:])
