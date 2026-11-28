# Referee, second look: can a product use the OTHER parity to pass the products of chains of pairs?
# Family: for each prime p a chain of pairs of depth a (a = 0..8 or infinite), optionally followed by one level of single
# elements (one in each nonzero class at the next level), which adds a value of the other parity with probability
# 2^(-(p-1)a) * 2^(-(p-2)):  (s_p, o_p) = (1 + kappa_p(a), that number or 0).
# Upper bound for the product by (P4): K_same <= (prod(s+o) + prod(s-o))/2 (coincidences only lower it).
import itertools
from fractions import Fraction as Fr
def kap(p, a):
    x = Fr(1, 2 ** (p - 1))
    return 2 * x * x * ((1 - x ** a) if a is not None else 1) / (1 - x)
opts = {}
for p in (3, 5, 7, 11, 13):
    lst = [(1 + kap(p, None), Fr(0), "inf")]
    for a in range(0, 9):
        lst.append((1 + kap(p, a), Fr(0), "%d" % a))
        lst.append((1 + kap(p, a), Fr(1, 2 ** ((p - 1) * a)) * Fr(1, 2 ** (p - 2)), "%d+singles" % a))
    opts[p] = lst
best = None; best_mixed = None
for ch in itertools.product(*opts.values()):
    A = B = Fr(1)
    for s, o, _ in ch:
        A *= s + o; B *= s - o
    v = (A + B) / 2
    names = [c[2] for c in ch]
    if best is None or v > best[0]: best = (v, names)
    if any("singles" in n for n in names) and (best_mixed is None or v > best_mixed[0]): best_mixed = (v, names)
print("choices", len(opts[3]) ** 5)
print("largest bound over all choices:", float(best[0]), best[1])
print("largest bound over the choices with at least one level of singles:", float(best_mixed[0]), best_mixed[1])
print("9645/8192 =", 9645 / 8192)
