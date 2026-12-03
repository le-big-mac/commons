# salast.py -- numbers for the last replacements (after the second looks).  Changes no file of numbers:
# it forms again, from salib and the patterns, U(m) and U°(m) for the even m from 26 to 200 with the terms of
# every group, asserts that they give the NP*(m) and NP°(m) of sanum2-10-200.json, and prints
#  (1) the three numbers on the prime power terms, (2) the group of 25 at 26 under referee saa's lead,
#  (3) NP*(38) without the tail term, (4) the patterns with N(d*) > 33 by their least size 2(G-1)+P,
#  (5) the sums of the tail without the prime 3, (6) Z_35 twice with all signs +, (7) side numbers.
import json, time
from fractions import Fraction as F
from math import comb, sqrt
import salib as L

t0 = time.time()
RM = 200
pats = L.patterns_upto(33)
pp = [x for x in pats if len(x) == 1]
p2 = [x for x in pats if len(x) == 2]
p3 = [x for x in pats if len(x) >= 3]
primes = sorted(set(p for (p, j), in pp))
D = {}
for p in primes:
    Xint, Aint = L.cell_tables(p, RM)
    if p == 5:
        Xint = [L.x_exact(5, R)[0] if R >= 5 else 0 for R in range(RM + 1)]
    D[p] = L.direct_tables(Xint, Aint, RM, RM // 2)[0]
ROWS = {r['m']: r for r in json.load(open('sanum2-10-200.json'))}


def even(tot, two):
    return 2 * ((tot * two // 2).__floor__())


q1 = {}
q2 = {}
q3 = {}
onfail = {}
for m in range(26, 201, 2):
    two = 2 ** m
    U = Uc = pps = summ = F(0)
    for (p, j), in pp:
        if L.N_of(((p, j),)) > m:
            continue
        G = 1 + (j - 1) * (p - 1)
        direct = F(max([D[p][k][m] for k in range(G, m // 2 + 1)] + [0]), two)
        att = [x for x in p2 if x[0] == (p, j) and L.N_of(x) <= m]
        sC = sum((L.two_prime_term(x, m, 'C', True, RM)[0] for x in att), F(0))
        sJ = sum((L.two_prime_term(x, m, 'J', True, RM)[0] for x in att), F(0))
        U += max(sC, direct + sJ)
        Uc += direct + sC
        pps += direct
        if direct + sJ >= sC:
            summ += direct
        elif direct > 0:
            onfail.setdefault((p, j), []).append(m)
        if m == 26 and (p, j) == (5, 2):
            cost = max(sC, direct + sJ)
            alt = max(sC, F(8192, two) + sJ)
            print('(2) the group of 25 at 26: Direct = %s signings, sum of T_J = %.1f, sum of T_C = %.1f, cost %.1f; with 8192 for Direct: cost %.1f (branch %s), saved %.1f signings = %.2f per cent of NP*(26) = %d; the two entries differ by %d'
                  % (direct * two, float(sJ * two), float(sC * two), float(cost * two), float(alt * two), 'NS fails' if sC > F(8192, two) + sJ else 'NS holds', float((cost - alt) * two), float(100 * (cost - alt) * two / ROWS[26]['npstar']), ROWS[26]['npstar'], direct * two - 8192))
    s3 = sum((L.many_prime_term(x, m) for x in p3 if L.N_of(x) <= m), F(0))
    tail = L.TAIL / 2 if m >= 38 else F(0)
    U += s3 + tail
    Uc += s3 + tail
    assert even(U, two) == ROWS[m]['npstar'] and even(Uc, two) == ROWS[m]['np_circ'], m
    q1[m] = pps / U
    q2[m] = summ / U
    q3[m] = pps / Uc
    if m == 38:
        print('(3) NP*(38) = %d; without the tail term it would be %d: %d less, %.2f per cent' % (ROWS[38]['npstar'], even(U - tail, two), ROWS[38]['npstar'] - even(U - tail, two), 100 * (ROWS[38]['npstar'] - even(U - tail, two)) / ROWS[38]['npstar']))
fm = lambda d: (min((float(v), m) for m, v in d.items()), max((float(v), m) for m, v in d.items()))
print('(1) even m from 26 to 200, NP* and NP° formed again: equal to sanum2-10-200.json at all', len(q1), 'sizes (asserted)')
print('    quotient (sum of all Direct)/U(m): least, largest:', fm(q1), ' at 26: %.4f' % float(q1[26]))
print('    share of U(m) of the Direct terms that are summands (groups on the branch NS holds): least, largest:', fm(q2), ' largest gap to the quotient:', max((float(q1[m] - q2[m]), m) for m in q1))
print('    quotient (sum of all Direct)/U°(m), where every Direct is a summand: least, largest:', fm(q3))
print('    groups with Direct > 0 on the branch NS fails, with their first size and number of sizes:', sorted((v[0], k, len(v)) for k, v in onfail.items()), ' sizes with none such:', [m for m in q1 if all(m not in v for v in onfail.values())])

# (4)
big = [x for x in L.patterns_upto(41) if L.N_of(x) > 33]
least = {}
for x in big:
    least.setdefault(2 * (L.G_of(x) - 1) + max(p for p, j in x), []).append(x)
k = min(least)
print('(4) patterns without 3 with 33 < N(d*) <= 41:', len(big), '; by N:', {N: sum(1 for x in big if L.N_of(x) == N) for N in (35, 37, 39, 41)}, '; least 2(G-1)+P:', k, 'for', len(least[k]), 'patterns; all of them with G = 1 and largest prime 37:', all(L.G_of(x) == 1 and max(p for p, j in x) == 37 for x in least[k]),
      '; of them with one prime:', sum(1 for x in least[k] if len(x) == 1), '; least Emin(1)+1 among those with two primes or more:', min(L.Emin(x, 1) + 1 for x in least[k] if len(x) > 1), '; next least size:', sorted(least)[1])

# (5) root/one's product formula, the prime 3 left out
def J(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0
PR = [p for p in L.primes_upto(310) if p >= 5]
def upto(P, g):
    if g < 1:
        return 0
    v = J(P, g)
    for q in PR:
        if q >= P:
            break
        v *= 1 + J(q, g)
    return v
def cnt(N):
    return sum(upto(P, N - P + 1) - upto(P, N - P - 1) for P in PR if P <= N)
plain = {}
for x in pats:
    plain[L.N_of(x)] = plain.get(L.N_of(x), 0) + 1
assert all(cnt(N) == plain.get(N, 0) for N in range(5, 34, 2))
a = sum(F(cnt(N), 2 ** (N - 2)) for N in range(35, 62, 2))
b = sum(F(cnt(N), 2 ** (N - 2)) for N in range(63, 302, 2))
u = 151
rest = 2 * sqrt(2 * u + 1) * (u + 1) * 0.5783 ** u / (1 - 0.607)
print('(5) patterns without 3, by the product formula (equal to my plain list for N <= 33, asserted): sum of cnt(N) 2^-(N-2) over 35..61 = %.4e, over 63..301 = %.3e; by root/one\'s bound 2 sqrt(2u+1)(u+1)x^u with x = 0.5783 and quotient 0.607, the rest from N = 303 on is below %.2e (floating point)' % (float(a), float(b), rest))
print('    the three together: %.4e, against 5.74e-05; half of it: %.3e' % (float(a) + float(b) + rest, (float(a) + float(b) + rest) / 2))

# (6)
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
def pdiv(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = num[i + len(den) - 1] // den[-1]
        for jj, dc in enumerate(den):
            num[i + jj] -= q[i] * dc
    return q, num
PHI = {}
def cyclo(d):
    if d not in PHI:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num, r = pdiv(num, cyclo(e))
                assert not any(r)
        PHI[d] = num
    return PHI[d]
S = [2] * 35
badat = [d for d in divisors(35) if d > 1 and not any(pdiv(S, cyclo(d))[1])]
print('(6) Z_35 with every residue twice and all signs + (70 elements, sum 70): bad at exactly', badat, '; least divisors', [d for d in badat if not any(e != d and d % e == 0 for e in badat)])

# (7)
R = [ROWS[m] for m in sorted(ROWS)]
big = [r for r in R if r['m'] >= 26]
none_fail = [r['m'] for r in big if not r['below_none']]
assert none_fail == [26, 28, 30, 32]
assert [r['m'] for r in big if not r['below_circ']] == [26] and all(r['below_noA6'] for r in big)
print('(7) the row without both lemmas is not below both numbers of (S1) exactly at', none_fail, '(asserted); NP° only at 26, the row without Lemma A6 nowhere (asserted)')
print('    X_5 as a sum of maxima: largest quotient to NP*: %.7f at %d' % max((r['overstar_sumx'], r['m']) for r in R))
print('    NP°/NP*, 26 to 200: least %.4f at %d, largest %.4f at %d' % (min((r['overstar_circ'], r['m']) for r in big) + max((r['overstar_circ'], r['m']) for r in big)))
print('    NP°(26) = %d; J\'s even number at 26: %d' % (ROWS[26]['np_circ'], 2 * (F(46355, 10 ** 7) * 2 ** 25).__floor__()))
print('    np-star.tsv sha256 unchanged is checked outside; seconds:', round(time.time() - t0, 1))
