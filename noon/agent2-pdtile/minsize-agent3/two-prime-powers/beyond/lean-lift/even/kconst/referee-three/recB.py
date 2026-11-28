"""Referee: the bounding recursion behind the quoted Theorem B (quarter/one/result.md, section 3), rerun from its definition
in exact fractions, to see the number 309/8192 that Theorem 1 quotes.
xi(0) = xi(1) = 0; xi(m) = max over r0 >= r1 >= r2 >= 0, r0 + r1 + r2 = m, r1 >= 1 of A + S,
A = sum over v != 0 of pi(v; r0) pi(v; r1) pi(v; r2), S = the least of the rules that apply:
(a) g(r0) g(r1) g(r2), g(r) = [r even] c_r + xi(r), g(0) = 1; (b) all even: prod (c + xi) - prod c;
(c) r2 = 0, r0, r1 odd, r0 <= 7: xi(r0) xi(r1) / 2.
usage: recB.py MMAX"""
import sys
from fractions import Fraction as F
from math import comb
MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 80
def pi(v, r): return F(comb(r, (r + v) // 2), 2 ** r) if (r + v) % 2 == 0 and abs(v) <= r else F(0)
def c(r): return F(comb(r, r // 2), 2 ** r)
xi = {0: F(0), 1: F(0)}
def g(r): return F(1) if r == 0 else ((c(r) if r % 2 == 0 else F(0)) + xi[r])
for m in range(2, MMAX + 1):
    best = F(0); arg = None
    for r2 in range(0, m // 3 + 1):
        for r1 in range(max(r2, 1), (m - r2) // 2 + 1):
            r0 = m - r1 - r2
            if r0 < r1: continue
            # with r2 = 0 the third class is empty, its sum is 0, so no v != 0 is possible: A = 0.
            # A needs r0, r1, r2 of one parity; the sum is taken in integers (binomials) and divided by 2^m once.
            if r2 > 0 and r0 % 2 == r1 % 2 == r2 % 2:
                A = F(sum(comb(r0, (r0 + v) // 2) * comb(r1, (r1 + v) // 2) * comb(r2, (r2 + v) // 2)
                          for v in range(-r2, r2 + 1, 2) if v != 0), 2 ** m)
            else:
                A = F(0)
            rules = [g(r0) * g(r1) * g(r2)]
            if r0 % 2 == 0 and r1 % 2 == 0 and r2 % 2 == 0:
                rules.append((c(r0) + xi[r0]) * (c(r1) + xi[r1]) * (c(r2) + xi[r2]) - c(r0) * c(r1) * c(r2))
            if r2 == 0 and r0 % 2 == 1 and r1 % 2 == 1 and r0 <= 7:
                rules.append(xi[r0] * xi[r1] / 2)
            val = A + min(rules)
            if val > best: best = val; arg = (r0, r1, r2)
    xi[m] = best
ev = [m for m in range(2, MMAX + 1, 2)]
print("even m: xi(m) for m <= 16:", "; ".join(f"{m}: {xi[m]}" for m in ev if m <= 16))
mx = max(ev, key=lambda m: xi[m])
print(f"largest xi(m) over even m <= {MMAX}: {xi[mx]} = {float(xi[mx]):.6f} at m = {mx};  309/8192 = {float(F(309,8192)):.6f};  all even xi(m) <= 309/8192: {all(xi[m] <= F(309,8192) for m in ev)}")
print("xi(m) <= c_m / 2 for even m:", all(xi[m] <= c(m) / 2 for m in ev))
print("odd m: xi(m) = c_(m-2)/2 for 3 <= m:", all(xi[m] == c(m - 2) / 2 for m in range(3, MMAX + 1, 2)))
print("even m, xi(m) as decimals:", " ".join(f"{m}:{float(xi[m]):.5f}" for m in ev if m % 10 == 0 or m <= 24))
