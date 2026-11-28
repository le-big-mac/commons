"""obs3.py -- Observation 3 on V = {3,5,11,13,23,29}, edges 11-23 and 13-29: for each of the 24 orders of the four maximal
independent sets: Loss - LB exactly, and how many (signing, j, value v in D_j) have a representing pair T, T' whose union has NO edge."""
import itertools
from fractions import Fraction as Fr
from core import *
import sys
primes = [int(x) for x in sys.argv[1].split(",")]; n = len(primes); fw = [f(p) for p in primes]
adj = [0] * n
for a, b in [tuple(primes.index(int(x)) for x in e.split("-")) for e in sys.argv[2].split(",")]: adj[a] |= 1 << b; adj[b] |= 1 << a
ind = indep_table(n, adj); mx0 = lex_order(maximal_sets(n, adj, ind))
Wall, Wind, W3 = weights(n, fw, adj, ind); Wnon = Wall - Wind
print("W_non =", Wnon, "= %.6e" % float(Wnon), "; lex order:", [[primes[v] for v in bits(U)] for U in mx0])
def edgefree_missed(mx):
    """E[number of (j, v in D_j) with a pair T in 2^U_j, T' in I_(j-1), equal sums v, union independent], and the number of signings with one"""
    tot = Fr(0); cnt = 0
    for F in range(1 << n):
        bF = bits(F); m = len(bF); subs = submasks(F); odd = [s for s in subs if popc(s) & 1]
        pF = Fr(1)
        for v in range(n): pF *= (fw[v] / 2) if (F >> v) & 1 else (1 - fw[v])
        for sv in range(1 << m):
            val = {bF[i]: (primes[bF[i]] if (sv >> i) & 1 else -primes[bF[i]]) for i in range(m)}
            sig = {T: sum(val[v] for v in bits(T)) for T in odd}
            if len(set(sig.values())) == len(odd): continue
            c = 0
            for j in range(len(mx)):
                A = [T for T in odd if T & ~mx[j] == 0]
                old = [T for T in odd if ind[T] and any(T & ~mx[i] == 0 for i in range(j))]
                both = {sig[T] for T in A if T in old}
                oldv = {sig[T] for T in old}
                for v in {sig[T] for T in A}:
                    if v in both or v not in oldv: continue
                    if any(ind[T | T2] for T in A if sig[T] == v for T2 in old if sig[T2] == v): c += 1
            if c: tot += pF * c; cnt += 1
    return tot, cnt
rows = []
for perm in itertools.permutations(range(4)):
    mx = [mx0[i] for i in perm]
    r = analyse(n, primes, adj, fw, mx=mx)
    ef, cnt = edgefree_missed(mx)
    rows.append((perm, r['Loss'] - r['LB'], ef, cnt))
    tag = "lex" if perm == (0, 1, 2, 3) else "reversed lex" if perm == (3, 2, 1, 0) else ""
    print("order", perm, tag, ": Loss - LB =", r['Loss'] - r['LB'], "; ratio to W_non %.6f" % float((r['Loss'] - r['LB']) / Wnon),
          "; signings with a missed value whose pair has no edge:", cnt, "; their expected number %.3e" % float(ef))
print("orders that miss NO coinciding pair without an edge:", sum(1 for r in rows if r[3] == 0), "of", len(rows))
