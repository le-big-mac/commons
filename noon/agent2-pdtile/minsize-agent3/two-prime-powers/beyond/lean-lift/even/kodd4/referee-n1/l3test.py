"""l3test.py -- Lemma 3 signing by signing (referee's program, from the definitions), Lemma 4's formula, X <= 0.5351 W_3.
usage: l3test.py KIND SECONDS SEED w1,w2,...  KIND: all (every graph) | rand (random graphs) ; weights need not be primes
(Lemma 3 uses no arithmetic); with primes the family's expectations are compared too."""
import sys, random, time
from fractions import Fraction as Fr
from core import *
kind, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
wts = [int(x) for x in sys.argv[4].split(",")]; n = len(wts)
def isp(m): return m > 2 and all(m % d for d in range(2, int(m ** 0.5) + 1))
prime = all(isp(w) for w in wts) and len(set(wts)) == n and wts == sorted(wts)
fw = [f(p) for p in wts] if prime else None
C = Fr(5351, 10000)
t0 = time.time(); ng = nfailg = nfails = ncoin = nsign = needB2 = l4 = l5 = 0; maxr = Fr(0); maxlhs = 0; maxq = Fr(0)
def graph_from_bits(g):
    adj = [0] * n; k = 0
    for a in range(n):
        for b in range(a + 1, n):
            if (g >> k) & 1: adj[a] |= 1 << b; adj[b] |= 1 << a
            k += 1
    return adj
def gen():
    if kind == "all":
        for g in range(1, 1 << (n * (n - 1) // 2)): yield graph_from_bits(g)
    else:
        while True:
            pr = rng.choice([0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9])
            adj = [0] * n
            for a in range(n):
                for b in range(a + 1, n):
                    if rng.random() < pr: adj[a] |= 1 << b; adj[b] |= 1 << a
            if any(adj): yield adj
complete = True
for adj in gen():
    if time.time() - t0 > secs: complete = False; break
    r = analyse(n, wts, adj, fw)
    ng += 1; nsign += r['nsign']; ncoin += r['ncoin']; nfails += r['fail']; needB2 += 1 if r['needB2'] else 0
    maxlhs = max(maxlhs, r['maxlhs'])
    if r['fail']: nfailg += 1; print("LEMMA 3 FAILS", wts, adj, r['worst'])
    if prime:
        ind = r['ind']; Wall, Wind, W3 = weights(n, fw, adj, ind)
        X, X1, X2 = X_formula(n, wts, fw, adj, ind)
        if X != r['EX']: l4 += 1; print("LEMMA 4 DIFFERS", wts, adj)
        if X > C * W3: l5 += 1; print("LEMMA 5 FAILS", wts, adj)
        if r['Loss'] - r['LB'] > X: print("EXPECTATION FAILS", wts, adj)
        if W3 > 0: maxr = max(maxr, X / W3)
        if Wall - Wind > 0: maxq = max(maxq, (r['Loss'] - r['LB']) / (Wall - Wind))
print("weights", wts, "(primes)" if prime else "(NOT primes: Lemma 3 only)", "; graphs with an edge:", ng, "(every one)" if (kind == "all" and complete) else "(random, repetitions possible)" if kind == "rand" else "(enumeration stopped by the clock)",
      "; signings examined:", nsign, "; of them with a coincidence:", ncoin, "; signings where Lemma 3 fails:", nfails, "; graphs where (B1) alone is not enough:", needB2,
      "; largest left side:", maxlhs, ("; Lemma 4 differs: %d ; X > 0.5351 W_3: %d ; largest X/W_3 %.6f ; largest (Loss-LB)/W_non %.6f" % (l4, l5, float(maxr), float(maxq))) if prime else "", "; %.0f s" % (time.time() - t0))
