"""const.py -- the constants of Lemma 5 in exact fractions with rigorous tails, and the inner sums of Lemma 5 computed
exactly on the odd primes up to PMAX (default 37) for every triple and role, against the bounds B' and B.
usage: const.py [PMAX]"""
import sys, itertools
from fractions import Fraction as Fr
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
def f(p): return Fr(1, 2 ** (p - 2))
P = [p for p in primes_upto(97) if p >= 5]
tail = Fr(4, 3) * Fr(1, 2 ** 97)                 # sum of 2^-(m-2) over the odd m >= 99
F5 = sum(f(p) for p in P) + tail                 # >= sum over all primes >= 5 of f_p
Q5 = sum(f(p) ** 2 for p in P) + tail            # >= sum of f_p^2   (f^2 <= f)
Pi5 = Fr(1)
for p in P: Pi5 *= 1 + f(p)
Pi5 *= 1 + 2 * tail                              # prod(1+x_i) <= exp(sum) <= 1 + 2 sum for sum <= 1
x = 2 * F5
E = 1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24 / (1 - x / 5)      # >= exp(x) for 0 < x < 5
Bp = F5 + Fr(7, 2) * Q5 * E                      # B'  (type B1)
B = F5 + 2 * Q5 * E                              # B   (type B2)
c1 = Fr(3, 2) * Pi5 * Bp; c2 = Fr(1, 2) * Pi5 * B
print("F5 < %.10f ; Q5 < %.10f ; Pi5 < %.10f ; exp(2 F5) < %.10f" % (float(F5), float(Q5), float(Pi5), float(E)))
print("B' < %.10f ; B < %.10f ; c1 = (3/2) Pi5 B' < %.10f ; c2 = (1/2) Pi5 B < %.10f ; c = c1 + c2 < %.10f" % (float(Bp), float(B), float(c1), float(c2), float(c1 + c2)))
assert c1 + c2 < Fr(5351, 10000)
print("exact: c1 + c2 < 5351/10000 :", c1 + c2 < Fr(5351, 10000))

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 37
V = primes_upto(PMAX); n = len(V)
# relations: z[M] for the even subsets
z = {}
for k in range(4, n + 1, 2):
    for M in itertools.combinations(range(n), k):
        vals = [V[i] for i in M]; c = 0
        # count signings with first sign + and zero sum
        half = {}
        rest = vals[1:]
        for e in itertools.product((1, -1), repeat=len(rest)):
            if vals[0] + sum(s * v for s, v in zip(e, rest)) == 0: c += 1
        if c: z[frozenset(M)] = c
print("odd primes up to", PMAX, ":", n, "primes ; sets with a relation:", len(z), "; relations:", sum(z.values()), "; largest z:", max(z.values()))
fl = [f(p) for p in V]
def w(S):
    r = Fr(1)
    for i in S: r *= fl[i]
    return r
worst1 = Fr(0); worst2 = Fr(0); at1 = at2 = None
for Y0 in itertools.combinations(range(n), 3):
    Y0s = frozenset(Y0)
    for s in Y0:                                  # role: s; the inner sum of type B1: relations M with M minus Y0 above s
        tot = Fr(0)
        for M, c in z.items():
            O = M - Y0s
            if all(o > s for o in O): tot += c * w(O)
        if tot > worst1: worst1 = tot; at1 = ([V[i] for i in Y0], V[s])
print("type B1: largest sum over M of z(M) f(M minus Y0), M minus Y0 above s: %.8f at triple, s = %s   (bound B' = %.8f)" % (float(worst1), at1, float(Bp)))
assert worst1 <= Bp
for y, y2 in itertools.permutations(range(n), 2):
    for s in range(n):
        if s in (y, y2): continue
        tot = Fr(0)
        for M, c in z.items():
            if y in M and y2 in M:
                O = M - {y, y2, s}
                if all(o > s for o in O): tot += c * w(O)
        if tot > worst2: worst2 = tot; at2 = (V[y], V[y2], V[s])
print("type B2: largest sum over M containing y, y' of z(M) f(M minus {y,y',s}), the rest above s: %.8f at (y, y', s) = %s   (bound B = %.8f)" % (float(worst2), at2, float(B)))
assert worst2 <= B
