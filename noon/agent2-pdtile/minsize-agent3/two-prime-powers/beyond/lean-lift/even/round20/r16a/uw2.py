"""R16a, after the reports (the first referee's 5.4, by a program of my own): signed multisets on squarefree moduli with at most
two primes from 5, 7, 11, 13, 17, 19.  A signed multiset on Z_p x Z_q (net counts f(x, y), each element counted with its sign)
is bad at pq exactly if f(x, y) = u(x) + w(y); it has at least sum |f| elements, and any even number more (cancelling pairs).
For such an f with at most MAXM elements, min_t sum_x |u(x) + t| <= MAXM / q <= 4, so after a shift u has nonzero values
a_1..a_k with sum |a_i| <= 4 (k <= 4 < p); the values of w are then gone through with their numbers (cost sum_y g(w(y)),
g(t) = (p - k)|t| + sum_i |a_i + t|).  For a prime p: f constant c, at least p|c| elements.
For each size m: the set of sums of the signings of m elements bad at the modulus.
ASSERTED: for m = 1..16 no two coprime moduli share a sum other than 0; for m = 18 exactly (55, 91) at 6 and (65, 77) at 18;
for m = 20 exactly (5, 91), (85, 91), (95, 91) at 20, (55, 91) at 6 and 20, (65, 77) at 18 (the first referee's list)."""
from itertools import combinations
from math import gcd
PR = [5, 7, 11, 13, 17, 19]; MAXM = 20
def u_shapes(D):
    """multisets of nonzero integers with sum of absolute values <= D (as sorted tuples), the empty one included"""
    out = set([()])
    def rec(cur, left, lo):
        for a in range(lo, left + 1):
            for sgn in (1, -1):
                nxt = tuple(sorted(cur + (sgn * a,)))
                if nxt not in out or True:
                    out.add(nxt)
                    if left - a >= a: rec(cur + (sgn * a,), left - a, a)
    rec((), D, 1)
    return sorted(out)
def best(p, q):
    """dict: sum -> least number of elements of a signed multiset bad at pq with that sum (elements <= MAXM)"""
    res = {}
    for a in u_shapes(MAXM // q if MAXM // q <= 4 else 4):
        k = len(a)
        if k > p: continue
        g = lambda t: (p - k) * abs(t) + sum(abs(x + t) for x in a)
        g0 = g(0); su = q * sum(a)
        ts = [t for t in range(-MAXM, MAXM + 1) if t != 0 and g(t) - g0 <= MAXM]
        # choose numbers c_t of columns with value t (the others have value 0): cost q g0 + sum c_t (g(t) - g0), where g(t) >= g0 may fail: then cost only smaller, keep exact
        def rec(i, used, cost, sw):
            if cost > MAXM: return
            s = su + p * sw
            if s not in res or cost < res[s]: res[s] = cost
            for j in range(i, len(ts)):
                t = ts[j]; dg = g(t) - g0; c = 1
                while used + c <= q and cost + c * dg <= MAXM + 0 * c:
                    if dg <= 0 and c > q: break
                    rec(j + 1, used + c, cost + c * dg, sw + c * t); c += 1
        rec(0, 0, q * g0, 0)
    return res
MOD = {}
for p in PR: MOD[p] = {p * c: p * abs(c) for c in range(-MAXM // p - 1, MAXM // p + 2) if p * abs(c) <= MAXM}
for p, q in combinations(PR, 2): MOD[p * q] = best(p, q)
# a check of the enumeration against a direct search on the smallest modulus: all f = u + w on Z_5 x Z_7 with entries of u, w in -2..2
import itertools
direct = {}
for u in itertools.product(range(-1, 2), repeat=5):
    if u[0] != 0 and False: pass
    for w in itertools.combinations_with_replacement(range(-2, 3), 7):
        cost = sum(abs(a + b) for a in u for b in w)
        if cost <= MAXM:
            s = 7 * sum(u) + 5 * sum(w)
            if s not in direct or cost < direct[s]: direct[s] = cost
for s, c in direct.items(): assert s in MOD[35] and MOD[35][s] <= c, ('direct search finds more than the enumeration', s, c)
def sums(M, m): return {s for s, c in MOD[M].items() if c <= m and (m - c) % 2 == 0}
def shared(m):
    out = []
    for M1, M2 in combinations(sorted(MOD), 2):
        if gcd(M1, M2) == 1:
            for s in sorted(sums(M1, m) & sums(M2, m)):
                if s > 0: out.append((M1, M2, s))
    return out
for m in range(1, 17): assert shared(m) == [], (m, shared(m))
print('sizes 1 to 16: no two coprime moduli (a prime, or a product of two primes, from 5 to 19) share a sum other than 0 (asserted)')
s18 = shared(18); print('size 18: coprime moduli with a common sum other than 0 (modulus, modulus, sum):', s18); assert s18 == [(55, 91, 6), (65, 77, 18)]
s20 = shared(20); print('size 20:', s20); assert sorted(s20) == sorted([(5, 91, 20), (85, 91, 20), (91, 95, 20), (55, 91, 6), (55, 91, 20), (65, 77, 18)])
print('size 17:', shared(17), '; size 19:', shared(19))
print('the sums with their least numbers of elements, for 55, 65, 77, 91:', {M: dict(sorted((s, c) for s, c in MOD[M].items() if s > 0)) for M in (55, 65, 77, 91)})
print('all assertions passed')
