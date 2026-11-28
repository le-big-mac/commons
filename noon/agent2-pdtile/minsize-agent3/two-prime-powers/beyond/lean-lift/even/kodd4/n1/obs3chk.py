"""obs3chk.py -- Observation 3 (b) after the referee's report: two disjoint edges on a set of primes, all 24 orders of the
four maximal independent sets.  For each order:
 (A) the number of pairs (T, T') of odd independent sets with T u T' independent and a relation on T xor T' (so that they
     coincide for some signing), which the order leaves uncompared: first(T) = j > first(T') and T' not inside U_j;
 (B) Loss - LB exactly (family's law), as a multiple of W_non.
usage: obs3chk.py primes p-q,p-q"""
import sys, itertools
from fractions import Fraction as Fr
from chk import f, prep, zrel, graph_data
V = [int(x) for x in sys.argv[1].split(",")]; n = len(V)
edges = [tuple(sorted(V.index(int(a)) for a in e.split("-"))) for e in sys.argv[2].split(",")]
cfgs = prep(V); z = zrel(V); adj, indep, mx, first_lex = graph_data(V, edges)
Wnon = Fr(0)
for T in range(1, 1 << n):
    if bin(T).count("1") % 2 == 1 and not indep[T]:
        w = Fr(1)
        for i in range(n):
            if T >> i & 1: w *= f(V[i])
        Wnon += w
oddind = [T for T in range(1, 1 << n) if indep[T] and bin(T).count("1") % 2 == 1]
def study(order):
    fst = {}
    for S in range(1 << n):
        if indep[S]:
            for j, U in enumerate(order):
                if S & ~U == 0: fst[S] = j; break
    missed = 0
    for T in oddind:
        U = order[fst[T]]
        for T2 in oddind:
            if fst[T2] < fst[T] and T2 & ~U and indep[T | T2] and (T ^ T2) in z: missed += 1
    tot = Fr(0)
    for w0, subs, sums, pairs in cfgs:
        def loss(pred):
            S = [T for T in subs if pred(T)]
            return len(S) - len({sums[T] for T in S})
        d = loss(lambda T: True)
        for j, U in enumerate(order):
            d -= loss(lambda T: T & ~U == 0) - loss(lambda T: T & ~U == 0 and fst[T] < j)
        tot += w0 * d
    return missed, tot
show = lambda U: [V[i] for i in range(n) if U >> i & 1]
print("primes", V, "; edges", [(V[a], V[b]) for a, b in edges], "; maximal independent sets:", len(mx), "; W_non =", Wnon)
res = {}; nomiss = 0; lexres = None; norders = 0
for order in itertools.permutations(mx):
    m, d = study(order); norders += 1
    if m == 0: nomiss += 1
    res.setdefault((d, m == 0), 0); res[(d, m == 0)] += 1
    if list(order) == mx: lexres = (m, d)
print("orders:", norders, "; orders that leave NO such pair uncompared:", nomiss, "; orders that leave some:", norders - nomiss)
for (d, nm), c in sorted(res.items()):
    print("  %2d orders: Loss - LB = %s = %.6f * W_non ; %s" % (c, d, float(d / Wnon), "no pair left uncompared" if nm else "some pair left uncompared"))
print("lex order: pairs left uncompared: %d ; Loss - LB = %.6f * W_non" % (lexres[0], float(lexres[1] / Wnon)))
ds = [d for (d, nm) in res]
print("smallest Loss - LB = %.6f * W_non ; largest = %.6f * W_non" % (float(min(ds) / Wnon), float(max(ds) / Wnon)))
