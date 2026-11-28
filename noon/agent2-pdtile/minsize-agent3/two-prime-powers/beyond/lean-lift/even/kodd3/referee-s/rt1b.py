"""Referee's test of Theorem 1 (b) aimed at (b3), (b4) with e_0 > 1: at the primes outside VV the singles of each p in VV get one
common residue (so that they are congruent modulo e_0 often), the other elements few residues.   usage: rt1b.py seconds seed"""
import sys, time, random
from rlib import *
from rt1 import check
def build(rng, L, VV, lev, r, share):
    fac = factor(L); A = {}
    for p in VV:
        if share == "disjoint":
            used = set(x for q in A for x in A[q]); free = [x for x in range(r) if x not in used]
            if len(free) < p - 1: return None
            A[p] = rng.sample(free, p - 1)
        else: A[p] = rng.sample(range(r), p - 1)
    D = []
    common = {(p, q): rng.randrange(q ** a) for p in VV for q, a in fac.items() if q not in VV}
    few = {q: [0, rng.randrange(q ** a), rng.randrange(q ** a)] for q, a in fac.items() if q not in VV}
    for x in range(r):
        res, mods = [], []
        owner = [p for p in VV if x in A[p]]
        for p, a in fac.items():
            if p in VV:
                j = lev[p]; t = (A[p].index(x) + 1) if x in A[p] else 0
                val = t * p ** j + p ** (j + 1) * rng.randrange(p ** (a - j - 1))
            else:
                val = common[(owner[0], p)] if owner and rng.random() < 0.97 else rng.choice(few[p])
            res.append(val % p ** a); mods.append(p ** a)
        D.append(crt(res, mods))
    return D, A
secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); stats = {}; ndec = 0; fails = 0
menu = [(105, (3, 5)), (105, (3, 7)), (105, (5, 7)), (165, (3, 5)), (165, (3, 11)), (1155, (3, 5)), (1155, (5, 7)), (1155, (3, 5, 7)), (385, (5, 7)), (385, (5,)), (315, (3, 5)), (525, (3, 7)), (525, (3, 5)), (195, (3, 5)), (1365, (3, 5, 7)), (1365, (3, 5)), (2145, (3, 5)), (735, (3, 5)), (225, (3,)), (75, (3,)), (175, (5,))]
while time.time() - t0 < secs:
    L, VV = rng.choice(menu); fac = factor(L); lev = {p: rng.randrange(fac[p]) for p in VV}
    need = sum(p - 1 for p in VV); share = rng.choice(["disjoint", "disjoint", "disjoint", "random"])
    r = rng.randrange(need if share == "disjoint" else max(p - 1 for p in VV), 15)
    if r > 14 or (share == "disjoint" and need > 14): continue
    got = build(rng, L, VV, lev, r, share)
    if got is None: continue
    D, A = got; fails += check(D, L, VV, lev, A, stats); ndec += 1
print("aimed at e_0 > 1; seed", seed, ": decorations", ndec, "; failing triples:", fails, "; %.0f s" % (time.time() - t0))
print("pairs (decoration, divisor) by kind: kind: pairs / signings with a value / failures")
for k in sorted(stats): print("   %-28s %8d %12d %4d" % (k, *stats[k]))
