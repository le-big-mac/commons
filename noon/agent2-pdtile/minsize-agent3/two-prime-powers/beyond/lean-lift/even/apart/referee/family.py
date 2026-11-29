# Referee: the rows m >= 199 (ten primes up to 31, pairwise disjoint sets of singles, m - 148 other elements),
# counted by the rule in a way of my own: over the patterns (each prime flat +, flat -, or not flat).
# Given the pattern with flat set F and signs e, the signing is bad iff its total is one of the sums of e_p p over the odd subsets of F.
# usage: family.py ODDBEST.json M [M ...]
import sys, json
from math import comb
from itertools import product

P = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]


def polymul(a, b):
    out = {}
    for x, c in a.items():
        for y, d in b.items():
            out[x + y] = out.get(x + y, 0) + c * d
    return out


def count(m):
    s = sum(p - 1 for p in P)
    h = m - s
    assert h >= 1
    zeros = {h - 2 * k: comb(h, k) for k in range(h + 1)}
    nonflat = {p: {(p - 1) - 2 * k: comb(p - 1, k) for k in range(1, p - 1)} for p in P}
    # polynomial of the non-flat primes in a set G (bitmask), times the other elements
    polys = {0: zeros}
    for mask in range(1, 1 << len(P)):
        low = mask & -mask
        i = low.bit_length() - 1
        polys[mask] = polymul(polys[mask ^ low], nonflat[P[i]])
    total = 0
    for pat in product((0, 1, -1), repeat=len(P)):
        mask = 0
        fixed = 0
        odd, even = set(), {0}
        for i, e in enumerate(pat):
            if e == 0:
                mask |= 1 << i
            else:
                fixed += e * (P[i] - 1)
                v = e * P[i]
                odd, even = odd | {x + v for x in even}, even | {x + v for x in odd}
        if not odd:
            continue
        poly = polys[mask]
        for v in odd:
            total += poly.get(v - fixed, 0)
    return total


if __name__ == "__main__":
    rows = {r["m"]: r for r in json.load(open(sys.argv[1]))}
    for m in [int(x) for x in sys.argv[2:]]:
        c = count(m)
        print("m", m, "family of ten primes, my count", c, "EQUAL to the file" if str(c) == rows[m]["bad"] else "DIFFERENT from the file: " + rows[m]["bad"], flush=True)
