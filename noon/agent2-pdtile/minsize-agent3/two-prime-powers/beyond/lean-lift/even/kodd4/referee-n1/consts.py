"""consts.py -- referee's recomputation of the constants of Lemma 5, exact fractions, rigorous tails.
Cut at the prime CUT; tail: every prime > CUT is an odd number >= CUT+2, so sum of f over them <= sum_{odd m >= CUT+2} 2^-(m-2)."""
import sys
from fractions import Fraction as Fr
CUT = int(sys.argv[1]) if len(sys.argv) > 1 else 199
def isp(m): return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))
P = [p for p in range(5, CUT + 1) if isp(p)]
f = lambda p: Fr(1, 2 ** (p - 2))
m0 = CUT + 1 if (CUT + 1) % 2 else CUT + 2
tail = Fr(1, 2 ** (m0 - 2)) * Fr(4, 3)
F5lo = sum(f(p) for p in P); F5 = F5lo + tail
Q5lo = sum(f(p) ** 2 for p in P); Q5 = Q5lo + Fr(1, 2 ** (2 * (m0 - 2))) * Fr(16, 15)
Pilo = Fr(1)
for p in P: Pilo *= 1 + f(p)
# prod over the tail <= exp(tail) <= 1/(1 - tail)
Pi5 = Pilo / (1 - tail)
x = 2 * F5
# exp(x) <= sum_{n<N} x^n/n! + x^N/N! * 1/(1 - x/(N+1))
N = 30; E = Fr(0); t = Fr(1)
for i in range(N): E += t; t = t * x / (i + 1)
Ehi = E + t / (1 - x / (N + 1)); Elo = E
Bp = F5 + Fr(7, 2) * Q5 * Ehi; B = F5 + 2 * Q5 * Ehi
c1 = Fr(3, 2) * Pi5 * Bp; c2 = Fr(1, 2) * Pi5 * B
Bplo = F5lo + Fr(7, 2) * Q5lo * Elo; Blo = F5lo + 2 * Q5lo * Elo; clo = Pilo / 2 * (3 * Bplo + Blo)
for name, lo, hi in (("F5", F5lo, F5), ("Q5", Q5lo, Q5), ("Pi5", Pilo, Pi5), ("exp(2F5)", Elo, Ehi), ("B'", Bplo, Bp), ("B", Blo, B),
                     ("(3/2)Pi5 B'", Fr(3, 2) * Pilo * Bplo, c1), ("(1/2)Pi5 B", Pilo / 2 * Blo, c2), ("c", clo, c1 + c2)):
    print("%-12s in [%.12f, %.12f]  width %.3e" % (name, float(lo), float(hi), float(hi - lo)))
print("text's printed bounds hold:", F5 < Fr(158731, 10**6), Q5 < Fr(16606, 10**6), Pi5 < Fr(1163035, 10**6), Ehi < Fr(1373635, 10**6),
      Bp < Fr(238566, 10**6), B < Fr(204351, 10**6), c1 < Fr(416190, 10**6), c2 < Fr(118834, 10**6), c1 + c2 < Fr(535023, 10**6), c1 + c2 < Fr(5351, 10**4))
print("text's ten-digit values are upper bounds:", F5 < Fr(1587300394, 10**10), Q5 < Fr(166056166, 10**10), Pi5 < Fr(11630346994, 10**10), Ehi < Fr(13736347395, 10**10),
      Bp < Fr(2385652208, 10**10), B < Fr(2043501431, 10**10), c1 < Fr(4161894449, 10**10), c2 < Fr(1188331536, 10**10), c1 + c2 < Fr(5350225985, 10**10))
print("1 - c > 0.4649:", 1 - (c1 + c2) > Fr(4649, 10**4))
