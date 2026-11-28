"""eqcount.py -- every system on a small set of primes: in how many is the first inequality of Theorem 1 an equality
(K_fam - N = W_non - X(G)), and in how many is Lemma 1 with the lex order an equality (N = W_ind - LB) ?
usage: eqcount.py primes"""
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
ns = 0; eqT = 0; gtT = 0; ltT = 0; eqL = 0; graphs = {}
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
    if key not in graphs: graphs[key] = analyze(V, edges, cfgs, z)
    ELHS, ERHS, X, Wnon, ok = graphs[key]
    lhs = fam - N; rhs = Wnon - X
    if lhs == rhs: eqT += 1
    elif lhs > rhs: gtT += 1
    else: ltT += 1
    if N == Wall - Wnon - (Loss - ELHS): eqL += 1
print("primes", V, "; systems with a shared element:", ns, "; K_fam - N = W_non - X(G) in", eqT, "; K_fam - N > W_non - X(G) in", gtT, "; K_fam - N < W_non - X(G) (a failure) in", ltT, "; N = W_ind - LB_lex in", eqL)
