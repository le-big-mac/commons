"""NOT a result about beta(10): a map of where the method of result.md stands for ten elements.
For every triple (first split of the 3-tree; structure of the first live level of 5; structure of the live level of 7)
the sum T3 + lambda_5 + lambda_7 of the third text's bounds for the signings that are bad but not at 1 (for lambda:
bad at the level, whether or not also bad at 1, except in the case (2,2,2,2,2), R = 0), in 1/1024.  'Bad at 1' has
252 signings of 1024; 73/256 = 292/1024, so a triple is closed by adding if its sum is at most 40.
BB(1..7) = exact values beta(r) of the third text; the two-class term (7,3) by its Remark 3.3."""
from fractions import Fraction as Fr
from lib import *
m = 10
def t2(r0, r1):
    if r0 in (3, 5, 7) and r1 in (3, 5, 7): return E3[r0] * E3[r1] / 2
    return c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
two, three = splits(m)
s3 = [((m,), Fr(0))] + [(s, t2(*s)) for s in two] + [(s, term3(*s)) for s in three]
def lam10(sizes, R):
    if min(sizes) >= 2:
        assert sizes == (2, 2, 2, 2, 2) and R == 0; return Fr(2, 1024)
    return lam(sizes, R)
def structs(q):
    out = [(None, None, Fr(0))]
    for R in range(0, m - q + 1):
        for sizes in partitions_into(m - R, q): out.append((sizes, R, lam10(sizes, R)))
    return out
s5, s7 = structs(5), structs(7)
print('first splits (%d), term in 1/1024:' % len(s3), [(s, str(t * 1024)) for s, t in s3])
print('structures of 5 (%d), lambda in 1/1024:' % len(s5), [(a, R, str(l * 1024)) for a, R, l in s5])
print('structures of 7 (%d), lambda in 1/1024:' % len(s7), [(a, R, str(l * 1024)) for a, R, l in s7])
rows = [(t + l5 + l7, s, (a5, R5), (a7, R7)) for s, t in s3 for a5, R5, l5 in s5 for a7, R7, l7 in s7]
closed = [r for r in rows if r[0] <= Fr(40, 1024)]; opened = [r for r in rows if r[0] > Fr(40, 1024)]
print('triples:', len(rows), '; closed by adding (sum at most 40/1024):', len(closed), '; not closed:', len(opened))
print('largest sum (in 1/1024):', max(r[0] for r in rows) * 1024)
only3 = [r for r in rows if r[2][0] is None and r[3][0] is None]
print('triples without live level of 5 or 7:', len(only3), '; not closed among them:', sum(1 for r in only3 if r[0] > Fr(40, 1024)))
by3 = {}
for r in opened: by3[r[1]] = by3.get(r[1], 0) + 1
print('not closed, by first split of the 3-tree:', sorted(by3.items(), key=lambda kv: -kv[1]))
