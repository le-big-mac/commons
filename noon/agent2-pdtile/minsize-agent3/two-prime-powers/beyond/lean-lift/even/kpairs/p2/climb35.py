"""An attack on Lemma J / J' on Z_35 (p = 5, q = 7, one cell): hill climbing for a large share of N_35
(v_35 new at 35 with the parity of r) among the decorations whose four nonzero classes modulo 5 are even (NS(5, 1)),
at most rmax elements.  Bound of Lemma J: 1/2048; of Lemma J': 4097/16777216.  Also records the largest K_same met."""
import sys, time, random
from fractions import Fraction as Fr
from eng import *
from test_J import NS
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rmax = int(sys.argv[3]); rng = random.Random(seed); t0 = time.time(); L = 35
def crt(i, x):
    for y in range(35):
        if y % 5 == i and y % 7 == x: return y
def score(D):
    r = len(D); vals = values(D, L); return Fr(int(new_event(vals, 35, r).sum()), 1 << r), k_same(D, L, vals)[0]
starts = [
 [crt(1, x) for x in range(1, 7) for _ in range(2)] + [crt(j, 0) for j in (2, 3, 4) for _ in range(2)],
 [crt(0, x) for x in range(1, 7) for _ in range(2)] + [crt(j, 0) for j in (1, 2, 3, 4) for _ in range(2)],
 [crt(i, 1) for i in (1, 2, 3, 4) for _ in range(2)] + [crt(0, x) for x in range(2, 7) for _ in range(2)],
 [crt(i, x) for i in (1, 2, 3, 4) for x in (1, 2)] + [crt(0, x) for x in (1, 2)],
]
evals = 0; best_all = (Fr(0), None); bestK = (Fr(0), None); B1 = Fr(1, 2048); B2 = Fr(4097, 16777216); fails = 0
si = 0
while time.time() - t0 < secs:
    D = sorted(starts[si % len(starts)]); si += 1
    if si > len(starts):   # random restart: random even rows
        D = []
        for i in (1, 2, 3, 4):
            for _ in range(rng.choice([1, 1, 2, 3])): D += [crt(i, rng.randrange(7))] * 2 if rng.random() < .7 else [crt(i, rng.randrange(7)), crt(i, rng.randrange(7))]
        for _ in range(rng.randint(0, 6)): D.append(crt(0, rng.randrange(1, 7)))
        D = sorted(D)[:rmax]
        if not NS(D, L, 5, 1): continue
    cur, K = score(D); evals += 1
    stall = 0
    while stall < 60 and time.time() - t0 < secs:
        E = list(D); m = rng.random()
        if m < .3 and len(E) >= 2:
            a = rng.choice(E); E.remove(a); E.append((a + 5 * rng.randrange(1, 7)) % 35)          # move inside its class modulo 5
        elif m < .5 and len(E) + 2 <= rmax: E += [rng.randrange(35)] * 2
        elif m < .65 and len(E) >= 3:
            a = rng.choice(E)
            if E.count(a) >= 2: E.remove(a); E.remove(a)
        elif m < .85 and len(E) >= 2:
            a = rng.choice(E)
            if E.count(a) >= 2: E.remove(a); E.remove(a); b = rng.randrange(35); E += [b, b]
        else:
            if len(E) + 1 <= rmax: E.append(crt(0, rng.randrange(7)))
        E = sorted(E)
        if not E or len(E) > rmax or not NS(E, L, 5, 1): continue
        s, K = score(E); evals += 1
        if s > B2: fails += 1; print("ABOVE the bound of Lemma J':", E, s, flush=True)
        if K > bestK[0]: bestK = (K, E)
        if s > cur or (s == cur and rng.random() < .3): 
            if s > cur: stall = 0
            D, cur = E, s
        else: stall += 1
        if cur > best_all[0]: best_all = (cur, D); print(f"t = {time.time() - t0:.0f} s: share {cur} = {float(cur):.3e} at {D} ({len(D)} elements)", flush=True)
print("evaluations (decorations with NS(5, 1) on Z_35, all signings each):", evals, " above the bound of Lemma J':", fails)
print("largest share of N_35 met:", best_all[0], float(best_all[0]), " against 4097/16777216 =", float(B2), " and 1/2048; decoration:", best_all[1])
print("largest K_same met:", bestK[0], float(bestK[0]), bestK[1])
