"""Check for the second referee's optional replacement 4 (after its second look): the third text's numbers lambda(G, R) for one
level of 5 with TWELVE elements, by structure, with the BB of its Theorem 6 (and again with the exact values beta(6), beta(8) and
the bounds of its Remark 6.1), by the rules of its Proposition 5 as printed.  Which structures have the largest number?"""
from fractions import Fraction as Fr
from itertools import combinations
from lib13 import partitions, c
T6 = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(3, 8), 7: Fr(7, 32), 8: Fr(11, 32), 9: Fr(31, 128), 10: Fr(91, 256), 11: Fr(331, 1024)}
EX = dict(T6); EX.update({6: Fr(11, 32), 8: Fr(39, 128), 9: Fr(25, 128), 10: Fr(83, 256), 11: Fr(235, 1024)})
def lam12(s, R, BB):
    if R == 1: return Fr(0)
    w = Fr(1, 2) if R >= 2 else Fr(1)
    k = sum(1 for x in s if x == 1)
    if k:
        f = Fr(1, 2 ** (k - 1))
        for x in s:
            if x >= 2: f *= BB[x + 1]
        return f * w
    if s == (2, 2, 2, 2, 2): return (Fr(2, 1024) if R == 0 else Fr(34, 1024)) * w
    if s == (4, 2, 2, 2, 2) and R == 0: return Fr(2, 1024) + (BB[6] - c(6)) / 8
    best = None
    for a, b in combinations(range(5), 2):
        rest = [t for t in range(5) if t not in (a, b)]
        for c_, d_ in combinations(rest, 2):
            v = BB[s[a] + s[b]] * BB[s[c_] + s[d_]]
            best = v if best is None else min(best, v)
    if s == (3, 3, 2, 2, 2): best = min(best, BB[5] ** 2 / 2)
    return best * w
for name, BB in (("the BB of Theorem 6", T6), ("beta(6), beta(8) exact and Remark 6.1's bounds for 9 to 11", EX)):
    rows = sorted(((lam12(s, R, BB), s, R) for R in range(0, 8) for s in partitions(12 - R, 5)), reverse=True)
    top = rows[0][0]
    print('twelve elements, one level of 5, with', name, ':', len(rows), 'structures; largest number', top, 'at', [(s, R) for v, s, R in rows if v == top], '; next', str(rows[len([1 for v, s, R in rows if v == top])][0]))
