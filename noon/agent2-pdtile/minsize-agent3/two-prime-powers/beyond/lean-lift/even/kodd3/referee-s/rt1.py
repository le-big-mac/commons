"""Referee's test of Theorem 1 (b) [with (a)], signing by signing, from the definition (rlib.py).
A decoration is built from: L = prod p^(a_p); a set VV of primes with levels j_p (p^(j_p+1) | L); for p in VV a list A_p of p-1
elements (the singles: element A_p[t-1] is = t p^j mod p^(j+1)); every other element is = 0 mod p^(j+1); the higher digits and the
residues at the primes outside VV are free.
usage: rt1.py seconds seed mode     mode: small | big3 | four"""
import sys, time, random, itertools
import numpy as np
from rlib import *

def build(rng, L, VV, lev, r, share):
    fac = factor(L)
    # choose the singles
    A = {}
    for p in VV:
        if share == "disjoint":
            used = set(x for q in A for x in A[q]); free = [x for x in range(r) if x not in used]
            if len(free) < p - 1: return None
            A[p] = rng.sample(free, p - 1)
        elif share == "nested" and A:
            prev = list(A.values())[-1]
            if len(prev) >= p - 1: A[p] = rng.sample(prev, p - 1)
            else: A[p] = prev + rng.sample([x for x in range(r) if x not in prev], p - 1 - len(prev))
            rng.shuffle(A[p])
        else:
            A[p] = rng.sample(range(r), p - 1)
    D = []
    for x in range(r):
        res, mods = [], []
        for p, a in fac.items():
            if p in VV:
                j = lev[p]; t = (A[p].index(x) + 1) if x in A[p] else 0
                val = t * p ** j + p ** (j + 1) * rng.randrange(p ** (a - j - 1))
            else:
                kind = rng.random()
                val = rng.randrange(p ** a) if kind < 0.6 else (0 if kind < 0.8 else rng.choice([1, p % p ** a, 2]))
            res.append(val % p ** a); mods.append(p ** a)
        D.append(crt(res, mods))
    return D, A

def check(D, L, VV, lev, A, stats, chunk=1 << 16):
    r = len(D); fails = 0
    for lo in range(0, 1 << r, chunk):
        S = signings(r, lo, min(lo + chunk, 1 << r))
        flat = {}; sg = {}
        for p in VV:
            s = S[:, A[p]].sum(axis=1); flat[p] = (np.abs(s) == p - 1); sg[p] = np.sign(s).astype(np.int64)
        for d in divisors(L):
            ex, v = values_at(D, d, S)
            fd = factor(d); ip = {p: fd.get(p, 0) for p in VV}
            e0 = d
            for p in VV: e0 //= p ** ip[p]
            if any(ip[p] >= lev[p] + 2 for p in VV):
                pred_ex = np.zeros(len(S), dtype=bool); pred_v = np.zeros(len(S), dtype=np.int64); kind = "deep"
            else:
                T = [p for p in VV if ip[p] == lev[p] + 1]
                compat = all(not (set(A[p]) & set(A[q])) for p, q in itertools.combinations(T, 2))
                cong = all(len(set(D[x] % e0 for x in A[p])) == 1 for p in T)
                kind = "T%d %s%s%s" % (len(T), "compat" if compat else "incompat", "" if cong else " noncong", " e0>1" if e0 > 1 else "")
                if not (compat and cong):
                    pred_ex = np.zeros(len(S), dtype=bool); pred_v = np.zeros(len(S), dtype=np.int64)
                else:
                    ok = np.ones(len(S), dtype=bool)
                    for p in T: ok &= flat[p]
                    if e0 == 1:
                        val = -S.sum(axis=1).astype(np.int64)
                        for p in T: val = val + p * sg[p]
                        pred_ex = ok; pred_v = val
                    else:
                        Mfull = redmat(e0)
                        P = S @ Mfull[[b % e0 for b in D]].astype(np.float32)
                        for p in T:
                            P = P - (p * sg[p]).astype(np.float32)[:, None] * Mfull[D[A[p][0]] % e0].astype(np.float32)[None, :]
                        integral = ~(P[:, 1:] != 0).any(axis=1) if P.shape[1] > 1 else np.ones(len(S), dtype=bool)
                        pred_ex = ok & integral; pred_v = (-P[:, 0]).astype(np.int64)
            bad = (ex != pred_ex) | (ex & pred_ex & (v != pred_v))
            nb = int(bad.sum()); fails += nb
            key = kind
            st = stats.setdefault(key, [0, 0, 0]); 
            if lo == 0: st[0] += 1
            st[1] += int(ex.sum()); st[2] += nb
            if nb:
                print("FAILURE", D, L, VV, lev, A, "d =", d, kind, flush=True); return fails
    return fails

if __name__ == "__main__":
    secs, seed, mode = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); t0 = time.time(); stats = {}; ndec = 0; fails = 0; sizes = {}
    if mode == "small":
        menu = [(15, (3, 5)), (45, (3, 5)), (75, (3, 5)), (75, (5,)), (105, (3, 5, 7)), (105, (5, 7)), (105, (3, 7)), (315, (3, 5, 7)), (315, (3, 7)), (525, (3, 5, 7)), (525, (5, 7)),
                (735, (3, 5, 7)), (735, (3, 7)), (165, (3, 5, 11)), (165, (3, 5)), (165, (5, 11)), (225, (3, 5)), (385, (5, 7)), (385, (5, 7, 11)), (1155, (3, 5, 7)), (1155, (5, 7)), (195, (3, 5, 13)), (195, (3, 13)), (1575, (3, 5, 7)), (675, (3, 5)), (2205, (3, 5, 7))]
        rmax = 14
    elif mode == "big3":
        menu = [(105, (3, 5, 7)), (315, (3, 5, 7)), (525, (3, 5, 7)), (735, (3, 5, 7)), (1155, (3, 5, 7)), (1365, (3, 5, 7)), (1575, (3, 5, 7)), (165, (3, 5, 11)), (495, (3, 5, 11)), (2145, (3, 5, 11)), (231, (3, 7, 11)), (385, (5, 7, 11))]
        rmax = 20
    else:
        menu = [(1155, (3, 5, 7, 11)), (3465, (3, 5, 7, 11))]
        rmax = 22
    while time.time() - t0 < secs:
        L, VV = rng.choice(menu); fac = factor(L)
        lev = {p: rng.randrange(fac[p]) for p in VV}
        need = sum(p - 1 for p in VV)
        if mode == "small":
            share = rng.choice(["disjoint", "random", "random", "nested"])
            r = rng.randrange(max(p - 1 for p in VV), rmax + 1)
        elif mode == "big3":
            share = "disjoint"; r = rng.randrange(need, min(rmax, need + 3) + 1)
            if need > rmax: continue
        else:
            share = "disjoint"; r = 22
        got = build(rng, L, VV, lev, r, share)
        if got is None: continue
        D, A = got
        fl = check(D, L, VV, lev, A, stats, chunk=(1 << 16) if r <= 20 else (1 << 15))
        ndec += 1; fails += fl; sizes[(L, r)] = sizes.get((L, r), 0) + 1
        if mode == "four": print("done", L, lev, "elements", r, "%.0f s" % (time.time() - t0), flush=True)
    print("mode", mode, "seed", seed, ": decorations", ndec, "; failing (decoration, divisor, signing) triples:", fails, "; %.0f s" % (time.time() - t0))
    print("pairs (decoration, divisor) by kind: kind: pairs / signings with a value / failures")
    for k in sorted(stats): print("   %-28s %8d %12d %4d" % (k, *stats[k]))
    print("largest sizes:", sorted(sizes.items(), key=lambda kv: -kv[0][1])[:8])
