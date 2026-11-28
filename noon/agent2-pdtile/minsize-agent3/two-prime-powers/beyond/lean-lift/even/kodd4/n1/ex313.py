"""ex313.py -- {3,5,11,13}, one element shared between 3 and 13: exact N, W_ind, and the family's loss on the independent sets."""
from fractions import Fraction as Fr
from chk import f, prep, graph_data
from sysn import exactN
V = [3, 5, 11, 13]; n = 4
A = [set((i, t) for t in range(V[i] - 1)) for i in range(n)]
A[3].discard((3, 0)); A[3].add((0, 0))                    # 13 takes one element of 3
N, edges = exactN(V, [frozenset(a) for a in A])
fam, _ = exactN(V, [frozenset((i, t) for t in range(V[i] - 1)) for i in range(n)])
adj, indep, mx, first = graph_data(V, edges)
def wt(T):
    w = Fr(1)
    for i in range(n):
        if T >> i & 1: w *= f(V[i])
    return w
odd = [T for T in range(1, 16) if bin(T).count("1") % 2]
Wind = sum(wt(T) for T in odd if indep[T]); Wnon = sum(wt(T) for T in odd if not indep[T])
lossI = Fr(0)
for w0, subs, sums, pairs in prep(V):
    S = [T for T in subs if indep[T]]
    lossI += w0 * (len(S) - len({sums[T] for T in S}))
u = Fr(1, 2 ** 25)
print("edges", [(V[a], V[b]) for a, b in edges], "; K_fam - N =", (fam - N) / u, "/2^25 ; W_non =", Wnon / u, "/2^25 ; W_ind - N =", (Wind - N) / u, "/2^25 (the system's loss on the independent sets) ; the family's loss on the same sets =", lossI / u, "/2^25")
