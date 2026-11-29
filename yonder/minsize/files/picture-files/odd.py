"""agent3, 29 November 2026.  The family for an odd number of marks: m - r copies of 0 and, for each prime p of a
set P, one element in each nonzero class of p (the elements t*L/p, t = 1..p-1, L the product of P; r = sum of p-1).
Closed form (checked below against the engine that lists all signings): call p FLAT if its p-1 signs are equal
(to e_p).  The signed sum at the root of unity of order prod(T), T a set of flat primes, is
(sum of all m signs) - sum over T of p*e_p, and at an order with a prime that is not flat it is not rational.
So a signing is bad iff the sum of all its signs is a signed subset sum sum_{p in T} p*e_p of flat primes (T empty: 0).
bad_count(P, m) counts the bad signings exactly."""
from math import comb
from itertools import product
from fractions import Fraction as Fr
def bad_count(P, m):
    r = sum(p - 1 for p in P); k = m - r; assert k >= 0
    total = 0
    for status in product((0, 1, -1), repeat=len(P)):          # 0: not flat; +1, -1: flat with that sign
        # distribution of U = (sum of the k signs of the zeros) + (sums of the primes that are not flat)
        dist = {s: comb(k, (k + s) // 2) for s in range(-k, k + 1, 2)}
        for p, st in zip(P, status):
            if st == 0:
                nd = {}
                for s in range(-(p - 3), p - 2, 2):
                    w = comb(p - 1, (p - 1 + s) // 2)
                    for u, c in dist.items(): nd[u + s] = nd.get(u + s, 0) + c * w
                dist = nd
        flat = [(p, st) for p, st in zip(P, status) if st]
        base = sum((p - 1) * e for p, e in flat)
        ss = set()
        for mask in product((0, 1), repeat=len(flat)):
            ss.add(sum(p * e for (p, e), b in zip(flat, mask) if b))
        total += sum(dist.get(t - base, 0) for t in ss)
    return total
def share(P, m): return Fr(bad_count(P, m), 2 ** m)
if __name__ == '__main__':
    from eng import values, share_bad
    for P, L, D in (((3,), 3, [1, 2]), ((3, 5), 15, [5, 10, 3, 6, 9, 12]), ((3, 5, 7), 105, [35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90]), ((5,), 5, [1, 2, 3, 4]), ((3, 7), 21, [7, 14, 3, 6, 9, 12, 15, 18])):
        c, r = values(D, L)
        ok = all(share(P, m) == share_bad(c, r, m) for m in range(r, r + 40))
        print(P, 'closed form = engine for 40 values of m:', ok)
    from math import sqrt
    for m in (9, 13, 21, 41, 81, 161, 321, 641, 1281):
        row = []
        for P in ((3,), (3, 5), (3, 5, 7), (3, 5, 7, 11), (3, 5, 7, 11, 13)):
            if m > sum(p - 1 for p in P): row.append('%.5f' % (float(share(P, m)) * sqrt(m)))
            else: row.append('   -   ')
        print('m = %4d' % m, ' '.join(row))

def counts(P):
    """For the decoration D of the family (the single elements, without the copies of 0): the dictionary
    v -> number of signings of D (of 2^r) with v in V_eps(D), and r.  By the closed form: the values are
    -(sum of the signs of D) + sum over T of p*e_p, T running over the sets of flat primes."""
    r = sum(p - 1 for p in P); out = {}
    for status in product((0, 1, -1), repeat=len(P)):
        dist = {0: 1}
        for p, st in zip(P, status):
            if st == 0:
                nd = {}
                for s in range(-(p - 3), p - 2, 2):
                    w = comb(p - 1, (p - 1 + s) // 2)
                    for u, c in dist.items(): nd[u + s] = nd.get(u + s, 0) + c * w
                dist = nd
        flat = [(p, st) for p, st in zip(P, status) if st]
        base = sum((p - 1) * e for p, e in flat)
        ss = set()
        for mask in product((0, 1), repeat=len(flat)):
            ss.add(sum(p * e for (p, e), b in zip(flat, mask) if b))
        for u, c in dist.items():
            sigma = u + base
            for t in ss:
                v = -(sigma - t); out[v] = out.get(v, 0) + c
    return out, r
