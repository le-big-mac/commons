# Referee: the side numbers of the text sb, by my own library (exact fractions).
import sys, itertools
from fractions import Fraction as Fr
import rlib as L

S1A = Fr(34766, 10 ** 7)
P5 = ((5, 1),)


def five_without_c(m):
    best = Fr(L.F5(m)[0], 2 ** m)
    k = 2
    while True:
        if L.omega(P5, k) / 2 < best:
            break
        v = min(L.Tmax(m, P5, konly=k)[0], L.L4b(m, k))
        best = max(best, v)
        k += 1
    return best


taus, stars, no4c = {}, {}, {}
for m in range(10, 101, 2):
    t, terms = L.tau(m)
    ts, five = L.tau_star(m, terms)
    taus[m], stars[m] = t, ts
    no4c[m] = ts - five[0] + five_without_c(m)
    assert ts <= t
# Theorem 5 (i), (ii)
assert taus[56] <= S1A and taus[54] > S1A
assert all(stars[m] <= S1A for m in range(34, 101, 2)) and stars[32] > S1A
print('tau(54) = %.7f > 0.0034766 >= tau(56) = %.7f: asserted' % (float(taus[54]), float(taus[56])))
print('tau*(m) <= 0.0034766 for every even m from 34 to 100, and tau*(32) = %.7f above: asserted; largest on 34..100: %.7f at 34; margin at 34: %.7f' % (
    float(stars[32]), float(max(stars[m] for m in range(34, 101, 2))), float(S1A - stars[34])))
assert all(stars[m] <= Fr(7, 200) * L.c(m) for m in range(10, 101, 2))
print('tau*(m) <= 0.035 c_m for every even m from 10 to 100: asserted; at 24..32: %s' % ['%.6f' % float(stars[m] / L.c(m)) for m in range(24, 33, 2)])
J = Fr(46355, 10 ** 7)
assert stars[26] > J and all(stars[m] < J for m in range(28, 101, 2))
print('tau*(26) > 0.0046355 and tau*(m) < 0.0046355 for every even m from 28 to 100: asserted')
# without Lemma 4 (c)
print('without Lemma 4 (c): tau* at 26, 34, 36, 38, 40: %s' % ['%.7f' % float(no4c[m]) for m in (26, 34, 36, 38, 40)])
bad = [m for m in range(26, 101, 2) if no4c[m] > S1A]
print('   even m in 26..100 with tau* (without (c)) > 0.0034766: %s' % bad)
# without E7
for m in (34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54):
    w, wo = L.Tmax(m, ((7, 1),))[0], L.Tmax(m, ((7, 1),), e7=False)[0]
    print('without E7, m = %d: T(m; 7) with %.7f, without %.7f; tau* %.7f, without E7 %.7f, <= 0.0034766: %s' % (
        m, float(w), float(wo), float(stars[m]), float(stars[m] - w + wo), stars[m] - w + wo <= S1A))
# the lead as it stands: every listed term at c_(ceil(m/(k g))) times its weight, largest over k
for m in (26, 40, 60, 100, 200):
    tot = L.RHO
    parts = {}
    for pat in L.LIST18:
        G, g = L.Gof(pat), L.gof(pat)
        v = max(L.c(L.ceildiv(m, k * g)) * L.omega(pat, k) for k in range(G, G + 40))
        parts[pat] = v
        tot += v
    print('the lead as it stands, m = %d: %.7f * 2^m = %.6f * C(m, m/2); pattern 5: %.7f, {5,7}: %.7f, 25: %.7f' % (
        m, float(tot), float(tot / L.c(m)), float(parts[P5]), float(parts[((5, 1), (7, 1))]), float(parts[((5, 2),)])))
# Lemma 4 (b) against F2 for two cells
qs = {m: L.L4b(m, 2) / L.F2(m)[0] for m in range(10, 101, 2)}
assert all(q >= 1 for q in qs.values())
print('Lemma 4 (b) for k = 2 over the exact F2: at least 1 for every even m from 10 to 100 (asserted); at 10: %.4f; on 38..56 from %.3f to %.3f' % (
    float(qs[10]), float(min(qs[m] for m in range(38, 57, 2))), float(max(qs[m] for m in range(38, 57, 2)))))
# the product lemma and its monotony
n = 0
for E in range(1, 6):
    for a in itertools.combinations_with_replacement(range(1, 15), E):
        A = sum(a)
        pr = Fr(1)
        for x in a:
            pr *= L.c(x)
        assert pr <= L.half_pow(E - 1) * L.c(max(1, A - 2 * (E - 1))), a
        n += 1
for A in range(1, 300):
    for E in range(1, 40):
        f = lambda E_, A_: L.half_pow(E_ - 1) * L.c(max(1, A_ - 2 * (E_ - 1)))
        assert f(E + 1, A) <= f(E, A) and f(E, A + 1) <= f(E, A)
for a in range(1, 80):
    for b in range(1, 80):
        assert L.c(a) * L.c(b) <= L.c(a + b)
print('product lemma on %d lists of 1 to 5 sizes up to 14; its bound non-increasing in E and in A for A < 300, E < 40; c_a c_b <= c_(a+b) for a, b < 80: no failure' % n)
