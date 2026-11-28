"""sysall.py -- EVERY system on a small set of primes (up to renaming elements: the numbers n_M of elements belonging to
exactly the primes of M, for the sets M of two or more primes; the rest of each A_p is private), exact N by sysn.exactN,
against Lemma 1 with the lex order (N <= W_ind - LB) and the Theorem (N <= K_fam - W_non + 0.5351 W_3).
usage: sysall.py primes"""
import sys, itertools
from fractions import Fraction as Fr
from chk import f, prep, zrel, analyze
from sysn import exactN
V = [int(x) for x in sys.argv[1].split(",")]; n = len(V)
types = [M for k in range(n, 1, -1) for M in itertools.combinations(range(n), k)]
def rec(i, left):
    if i == len(types): yield []; return
    M = types[i]
    for c in range(min(left[j] for j in M), -1, -1):
        l2 = list(left)
        for j in M: l2[j] -= c
        for rest in rec(i + 1, l2): yield [(M, c)] + rest
cfgs = prep(V); z = zrel(V)
fam, _ = exactN(V, [frozenset((i, t) for t in range(V[i] - 1)) for i in range(n)])
def wt(T):
    w = Fr(1)
    for i in T: w *= f(V[i])
    return w
Wall = sum(wt(T) for k in range(1, n + 1, 2) for T in itertools.combinations(range(n), k))
Loss = sum(w0 * (len(subs) - len(set(sums.values()))) for w0, subs, sums, pairs in cfgs)
assert fam == Wall - Loss
ns = 0; fail1 = 0; fail2 = 0; eq1 = 0; eqfam = 0; graphs = {}; closest = None
for cfg in rec(0, [p - 1 for p in V]):
    if all(c == 0 for M, c in cfg): continue
    A = [set() for _ in range(n)]; x = 0
    for M, c in cfg:
        for _ in range(c):
            for j in M: A[j].add(x)
            x += 1
    for i in range(n):
        while len(A[i]) < V[i] - 1: A[i].add(x); x += 1
    N, edges = exactN(V, [frozenset(a) for a in A]); ns += 1
    key = tuple(edges)
    if key not in graphs:
        ELHS, ERHS, X, Wnon, ok = analyze(V, edges, cfgs, z)
        adj = {(a, b) for a, b in edges}
        W3 = sum(wt(T) for T in itertools.combinations(range(n), 3) if any(p in adj for p in itertools.combinations(T, 2)))
        graphs[key] = (ELHS, Wnon, W3)
    ELHS, Wnon, W3 = graphs[key]
    if N > Wall - Wnon - (Loss - ELHS): fail1 += 1; print("LEMMA 1 FAILS", cfg)
    if N == Wall - Wnon - (Loss - ELHS): eq1 += 1
    if N > fam - Wnon + Fr(5351, 10000) * W3: fail2 += 1; print("THEOREM FAILS", cfg)
    if N == fam: eqfam += 1
    if N != fam and (closest is None or fam - N < closest[0]): closest = (fam - N, [(tuple(V[j] for j in M), c) for M, c in cfg if c])
print("primes", V, "; K_fam =", fam, "; systems with a shared element:", ns, "; different graphs:", len(graphs))
print("N > W_ind - LB_lex:", fail1, "(equal in %d)" % eq1, "; N > K_fam - W_non + 0.5351 W_3:", fail2, "; N = K_fam:", eqfam)
print("closest below the family:", closest)
