"""order_bad.py -- the order of the maximal independent sets matters in Proposition U5's bound.
V = 3,5,11,13,23,29 with the two edges 11-23 and 13-29: Loss - LB for the lex order (small primes first) and for the
reversed order, against W_non.  Exact fractions; family's law."""
from fractions import Fraction as Fr
from chk import f, prep, graph_data
V = [3, 5, 11, 13, 23, 29]; n = len(V); edges = [(2, 4), (3, 5)]
cfgs = prep(V); adj, indep, mx, first = graph_data(V, edges)
Wnon = Fr(0)
for T in range(1, 1 << n):
    if bin(T).count("1") % 2 == 1 and not indep[T]:
        w = Fr(1)
        for i in range(n):
            if T >> i & 1: w *= f(V[i])
        Wnon += w
def diff(order):
    fst = {}
    for S in range(1 << n):
        if indep[S]:
            for j, U in enumerate(order):
                if S & ~U == 0: fst[S] = j; break
    tot = Fr(0)
    for w0, subs, sums, pairs in cfgs:
        def loss(pred):
            S = [T for T in subs if pred(T)]
            return len(S) - len({sums[T] for T in S})
        d = loss(lambda T: True)
        for j, U in enumerate(order):
            d -= loss(lambda T: T & ~U == 0) - loss(lambda T: T & ~U == 0 and fst[T] < j)
        tot += w0 * d
    return tot
show = lambda order: [[V[i] for i in range(n) if U >> i & 1] for U in order]
a = diff(mx); b = diff(mx[::-1])
print("W_non =", Wnon, "= %.6e" % float(Wnon))
print("lex order", show(mx), ": Loss - LB =", a, "= %.6e" % float(a), "; ratio to W_non %.6f" % float(a / Wnon))
print("reversed ", show(mx[::-1]), ": Loss - LB =", b, "= %.6e" % float(b), "; ratio to W_non %.3f" % float(b / Wnon), "(above 1: the bound proves nothing)" if b > Wnon else "")
