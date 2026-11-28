"""Test of Proposition 6 on random systems with shared singles (exact; EN from sys2.py):
 (*)  N(V) <= N(V - q) + N(V - nb(q)) - N(V - nb(q) - q)  for every prime q of the system (nb(q): the primes that share an
      element with q); equality is expected when q has no neighbour;
 and the supermodularity (I) of the family along chains: K(R u q) - K(R) >= K(R0 u q) - K(R0) for R0 inside R, q outside.
usage: sys3.py p1,p2,... seconds seed"""
import sys, time, random, itertools
from fractions import Fraction as Fr
from sys2 import EN, family
V = [int(x) for x in sys.argv[1].split(",")]; secs = float(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
def sub(A, keep): return {p: A[p] for p in keep}
def N(A, keep):
    keep = [p for p in V if p in keep]
    return EN(keep, sub(A, keep)) if keep else Fr(0)
t0 = time.time(); n = 0; cases = 0; fails = 0; eq_iso = 0; strict = 0; slack_min = None
while time.time() - t0 < secs:
    th = rng.choice([0.05, 0.2, 0.5, 0.9]); pool = []; A = {}; order = V[:]; rng.shuffle(order); c = 0
    for p in order:
        mine = []
        for _ in range(p - 1):
            cand = [x for x in pool if x not in mine]
            if cand and rng.random() < th: mine.append(rng.choice(cand))
            else: mine.append(c); pool.append(c); c += 1
        A[p] = mine
    n += 1; full = N(A, V)
    for q in V:
        nb = [p for p in V if p != q and set(A[p]) & set(A[q])]
        R = [p for p in V if p != q]; R0 = [p for p in R if p not in nb]
        rhs = N(A, R) + N(A, R0 + [q]) - N(A, R0); cases += 1
        if full > rhs: fails += 1; print("FAILURE of (*)", A, q, full, rhs, flush=True)
        if not nb:
            if full == rhs: eq_iso += 1
            else: fails += 1; print("FAILURE: no neighbour but no equality", A, q, flush=True)
        elif full < rhs: strict += 1
print("primes", V, "systems", n, "cases (system, q)", cases, "failures", fails, "; q without neighbour (equality held):", eq_iso,
      "; q with neighbours and strict inequality:", strict)
# (I): the family
Kc = {}
def K(S):
    S = tuple(sorted(S))
    if S not in Kc: Kc[S] = family(list(S)) if S else Fr(0)
    return Kc[S]
bad = 0; tot = 0; least = None
for q in V:
    rest = [p for p in V if p != q]
    for k in range(len(rest) + 1):
        for R in itertools.combinations(rest, k):
            for k0 in range(k):
                for R0 in itertools.combinations(R, k0):
                    d = (K(R + (q,)) - K(R)) - (K(R0 + (q,)) - K(R0)); tot += 1
                    if d < 0: bad += 1; print("(I) FAILS", q, R, R0, d)
                    if least is None or d < least[0]: least = (d, q, R, R0)
print("(I) on the subsets of", V, ":", tot, "triples (q, R, R0 strictly inside R); failures", bad, "; least difference", least)
