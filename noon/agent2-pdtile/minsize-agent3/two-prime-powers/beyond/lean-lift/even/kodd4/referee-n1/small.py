"""small.py -- single facts quoted in the text, recomputed with the referee's evaluator"""
from fractions import Fraction as Fr
from core import *
P = [3, 5, 11, 13]; n = 4; fw = [f(p) for p in P]; KF = Kfam(n, P, fw)
def sysval(cl):
    N, adj = exactN(n, P, cl); ind = indep_table(n, adj); Wall, Wind, W3 = weights(n, fw, adj, ind)
    return N, Wall - Wind, Wind
N, Wnon, Wind = sysval({12: 1, 1: 2, 2: 4, 4: 9, 8: 11})
print("{3,5,11,13}, one element shared between 11 and 13: K_fam - N =", KF - N, "; W_non =", Wnon, "; equal:", KF - N == Wnon, "; 5/2^23 =", Fr(5, 2**23))
N, Wnon, Wind = sysval({9: 1, 1: 1, 2: 4, 4: 10, 8: 11})
print("{3,5,11,13}, one element shared between 3 and 13: K_fam - N =", (KF - N) * 2**25, "/2^25 ; W_non =", Wnon * 2**25, "/2^25 ; W_ind - N =", Wind - N)
# the family's loss on the independent sets of the edge 3-13
adj = [8, 0, 0, 1]; ind = indep_table(n, adj); tot = Fr(0)
for F in range(16):
    bF = bits(F); pF = Fr(1)
    for v in range(n): pF *= (fw[v] / 2) if (F >> v) & 1 else (1 - fw[v])
    for sv in range(1 << len(bF)):
        val = {bF[i]: (P[bF[i]] if (sv >> i) & 1 else -P[bF[i]]) for i in range(len(bF))}
        I = [T for T in submasks(F) if popc(T) & 1 and ind[T]]
        tot += pF * (len(I) - len({sum(val[v] for v in bits(T)) for T in I}))
print("the family's loss on the sets without the edge 3-13:", tot, "= 2^-26:", tot == Fr(1, 2**26))
P3 = [3, 5, 7]; cl = {7: 2, 6: 2, 4: 2}   # A_3 inside A_5 inside A_7
N, adj = exactN(3, P3, cl); print("{3,5,7}, A_3 in A_5 in A_7: K_fam - N =", Kfam(3, P3, [f(p) for p in P3]) - N)
