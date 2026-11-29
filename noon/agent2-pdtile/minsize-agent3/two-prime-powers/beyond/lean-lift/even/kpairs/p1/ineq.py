"""Exact tables for the proof (fractions).  usage: ineq.py NMAX
 (a) one-variable facts used by hand: P_n(0), P_n(2) nonincreasing; E3(m) = sum_{w != 0} P_m(w)^3 <= 65/2048;
     E4(n) <= E4(6) for even n >= 6; G_p(n) <= kappa_p for p = 5, 7, 11, 13 and even n.
 (b) p = 5: the whole table Phi(n1..n4) <= alpha for even n_t <= NMAX (the proof needs n_t <= 8 only; the rest is a check
     of the argument by hand), with the equality cases.
 (c) p = 7: the table for even n_t <= 14 over sorted 6-tuples (a check of the general argument)."""
import sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import comb, prod
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40

def P(n, w):
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2 ** n)
def kappa(p): return Fr(2, 4 ** (p - 1)) / (1 - Fr(1, 2 ** (p - 1)))
def E(k, m): return sum(P(m, w) ** k for w in range(-m, m + 1) if w != 0)

print("(a1) P_n(0) decreasing and P_n(2) nonincreasing on even n = 2..400:",
      all(P(n + 2, 0) < P(n, 0) and P(n + 2, 2) <= P(n, 2) for n in range(2, 400, 2)))
print("     P_10(0) =", P(10, 0), " P_10(2) =", P(10, 2), " P_6(2) =", P(6, 2), " P_6(0) =", P(6, 0), " P_14(0) =", P(14, 0), "P_14(2) =", P(14, 2))
e3 = {m: E(3, m) for m in range(2, 402, 2)}
mx = max(e3, key=lambda m: e3[m])
print("(a2) E3(m), even m = 2..400: largest at m = %d: %s; E3(2) = %s; all <= 65/2048: %s; c_20^2 = %s <= 65/2048: %s"
      % (mx, e3[mx], e3[2], all(v <= Fr(65, 2048) for v in e3.values()), P(20, 0) ** 2, P(20, 0) ** 2 <= Fr(65, 2048)))
e4 = {n: E(4, n) for n in range(2, 402, 2)}
print("(a3) E4(2) = %s, E4(4) = %s, E4(6) = %s; E4(n) <= E4(6) for even n = 6..400: %s; P_14(2)^3 = %s <= E4(6): %s; 256*E4(6) = %s = %.6f"
      % (e4[2], e4[4], e4[6], all(e4[n] <= e4[6] for n in range(6, 402, 2)), P(14, 2) ** 3, P(14, 2) ** 3 <= e4[6], 256 * e4[6], float(256 * e4[6])))
for p in (5, 7, 11, 13):
    al = kappa(p)
    G = {n: E(p - 1, n) + al * P(n, 0) ** (p - 1) for n in range(0, 202, 2)}
    eq = [n for n in G if G[n] == al]
    print("(a4) p = %d: kappa = %s; G_p(n) <= kappa for even n = 0..200: %s; equality at n in %s; G(4)/kappa = %.6f, G(6)/kappa = %.6f, largest of G(n)/kappa over n >= 6: %.6f"
          % (p, al, all(G[n] <= al for n in G), eq, float(G[4] / al), float(G[6] / al), float(max(G[n] for n in G if n >= 6) / al)))

def table(p, nmax, label):
    al = kappa(p); xe = Fr(1, 4 ** (p - 1))
    xi = lambda n: xe if n >= 2 * p else Fr(0)
    Pw = {n: [P(n, w) for w in range(2, nmax + 1, 2)] for n in range(0, nmax + 1, 2)}
    cnt = 0; viol = 0; eqs = []; best = []
    for nt in combinations_with_replacement(range(0, nmax + 1, 2), p - 1):
        cnt += 1
        e = 2 * sum(prod(Pw[n][j] for n in nt) for j in range(min(nt) // 2)) if min(nt) > 0 else Fr(0)
        pz = prod(P(n, 0) for n in nt)
        pp = prod(P(n, 0) + xi(n) for n in nt)
        phi = e + al * pz + (1 + al) * (pp - pz)
        if phi > al: viol += 1; print("VIOLATION", nt, phi)
        if phi == al: eqs.append(nt)
        else: best.append((phi, nt))
    best.sort(reverse=True)
    print("(%s) p = %d, even sizes <= %d: %d sorted tuples, violations %d; equality at %s; next largest Phi/alpha: %s"
          % (label, p, nmax, cnt, viol, eqs, ", ".join("%s %.6f" % (nt, float(v / al)) for v, nt in best[:6])))
    withS = [(v, nt) for v, nt in best if max(nt) >= 2 * p]
    if withS:
        print("     largest Phi/alpha among tuples with a size >= %d: %s" % (2 * p, ", ".join("%s %.6f" % (nt, float(v / al)) for v, nt in withS[:4])))

table(5, 8, "b0: the table the proof needs")
table(5, NMAX, "b")
table(7, 14, "c")
# the numbers of the argument by hand for a size >= 2p (p = 5)
al = kappa(5)
print("(d) by hand, p = 5, some n_t >= 10: e <= P_10(2)*65/2048 = %s; alpha/32*... total bound %s = %.6f alpha"
      % (P(10, 2) * Fr(65, 2048), P(10, 2) * Fr(65, 2048) + al * Fr(1, 8) * P(10, 0) + (1 + al) * Fr(1, 8) * Fr(1, 256),
         float((P(10, 2) * Fr(65, 2048) + al * Fr(1, 8) * P(10, 0) + (1 + al) * Fr(1, 8) * Fr(1, 256)) / al)))
print("    with an empty class: alpha*P_10(0) + (1+alpha)/256 = %s = %.6f alpha" % (al * P(10, 0) + (1 + al) / 256, float((al * P(10, 0) + (1 + al) / 256) / al)))
s = sum(float(kappa(q)) for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37))
pr = 1.0
for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37): pr *= 1 + float(kappa(q))
print("(e) kappa_5 = %s, kappa_7 = %s, kappa_11 = %s, kappa_13 = %s; sum over primes 5..37 = %.10f; product of (1 + kappa_q) = %.10f" % (kappa(5), kappa(7), kappa(11), kappa(13), s, pr))
