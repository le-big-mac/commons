"""From below on Z_35: the product of the chains of pairs for 5 and 7 (depth 1), and its neighbours
(one pair moved to another residue; one element moved; a pair added in place of another), exact K_same over all signings.
Also overlays built by hand.  Stops after the given number of seconds; prints what it covered."""
import sys, time, random
from fractions import Fraction as Fr
from eng import *
secs = float(sys.argv[1]); t0 = time.time()
L = 35
P5 = [7 * i for i in (1, 2, 3, 4) for _ in range(2)]; P7 = [5 * x for x in range(1, 7) for _ in range(2)]
prod = sorted(P5 + P7)
k0, o0 = k_same(prod, L); print("product of the chains of pairs for 5 and 7, depth 1, 20 elements on Z_35:", k0, float(k0), " (129/128)(2049/2048) =", Fr(129, 128) * Fr(2049, 2048), flush=True)
def crt(i, x):
    for y in range(35):
        if y % 5 == i and y % 7 == x: return y
hand = {
 "overlay A: pairs at (i,1), i=1..4, and at (0,x), x=2..6 (18 elements)": [crt(i, 1) for i in (1, 2, 3, 4) for _ in range(2)] + [crt(0, x) for x in range(2, 7) for _ in range(2)],
 "overlay B: pairs at (1,x), x=1..6, and at (j,0), j=2,3,4 (18 elements)": [crt(1, x) for x in range(1, 7) for _ in range(2)] + [crt(j, 0) for j in (2, 3, 4) for _ in range(2)],
 "overlay A plus a pair at (0,1) (20 elements)": [crt(i, 1) for i in (1, 2, 3, 4) for _ in range(2)] + [crt(0, x) for x in range(1, 7) for _ in range(2)],
 "fours for 5 (16 elements)": [7 * i for i in (1, 2, 3, 4) for _ in range(4)],
 "ten singles": [7, 14, 21, 28, 5, 10, 15, 20, 25, 30],
 "chain for 5 alone (8)": P5, "chain for 7 alone (12)": P7,
}
for name, D in hand.items():
    vals = values(D, L); ks, ko = k_same(D, L, vals); r = len(D)
    print(f"{name}: K_same = {ks} = {float(ks):.9f}; share new at 35 with the parity: {Fr(int(new_event(vals, 35, r).sum()), 1 << r)}; at 5: {Fr(int(new_event(vals, 5, r).sum()), 1 << r)}; at 7: {Fr(int(new_event(vals, 7, r).sum()), 1 << r)}", flush=True)
seen = {tuple(prod)}; best = (k0, tuple(prod)); done = {'pair moved': 0, 'element moved': 0}; above = 0
def trial(D, kind):
    global best, above
    D = tuple(sorted(D))
    if D in seen: return
    seen.add(D); ks, _ = k_same(list(D), L); done[kind] += 1
    if ks > k0: above += 1; print("ABOVE the product:", kind, D, ks, float(ks), flush=True)
    if ks > best[0]: best = (ks, D)
pairs = sorted(set(prod))
cand = [(a, b) for a in pairs for b in range(35) if b != a]
rng = random.Random(1); rng.shuffle(cand)
for a, b in cand:                      # one pair moved
    if time.time() - t0 > secs * 0.6: break
    D = list(prod); D.remove(a); D.remove(a); trial(D + [b, b], 'pair moved')
cand = [(a, b) for a in pairs for b in range(35) if b != a]; rng.shuffle(cand)
for a, b in cand:                      # one element moved
    if time.time() - t0 > secs: break
    D = list(prod); D.remove(a); trial(D + [b], 'element moved')
print("neighbours evaluated:", done, " of", 10 * 34, "pair moves and", 10 * 34, "element moves; above the product:", above)
print("largest K_same among the product and the neighbours evaluated:", best[0], float(best[0]), best[1])
