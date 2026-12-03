# n1last.py -- the checks of the last replacements of result.md (role N).  Reads only; writes its output.
import json
from fractions import Fraction as F
from math import comb
T = json.load(open('n1-table-150-1000.json'))
rows = [l.split('\t') for l in open('n1-table-150-1000.tsv').read().splitlines()]
head, rows = rows[0], rows[1:]
file9 = {int(r[0]): (F(r[1]), F(r[2])) for r in rows}          # the file's nine decimals, as exact fractions
mine = {r['m']: (r['nu1'], r['nu2']) for r in T}                # the sums as the program held them (floats of upper values)
ms = list(range(202, 1001, 2))
below = [sum(1 for m in ms if float(file9[m][i]) < mine[m][i]) for i in (0, 1)]
gap = max(mine[m][i] - float(file9[m][i]) for m in ms for i in (0, 1))
print('the file against the sums that it rounds, even m from 202 to 1000: %d sizes; the file\'s value is below the sum at %d (a) and %d (b), %d of %d entries; largest gap %.2e' % (len(ms), below[0], below[1], sum(below), 2 * len(ms), gap))
assert gap < 5.1e-10
for name, consts in (('six decimals', (F(15667, 10 ** 6), F(11351, 10 ** 6))), ('twelve decimals', (F(15666157077, 10 ** 12), F(11350653079, 10 ** 12)))):
    for i, form in ((0, '(a)'), (1, '(b)')):
        C = consts[i]
        for raise_ in (F(0), F(1, 10 ** 9)):
            val = {m: file9[m][i] + raise_ for m in ms}
            above = [m for m in ms if val[m] > C]
            last = max(above)
            assert above == [m for m in ms if m <= last]            # the table is above the constant exactly up to `last`
            f = {m: max(val[m], C) for m in ms}
            rises = [m for m in ms[1:] if f[m] > f[m - 2]]
            rise_at_1002 = C > f[1000]
            # the function as the text as revised wrote it: table up to 656 (508), the constant from 658 (510)
            cut = 656 if i == 0 else 508
            g = {m: (val[m] if m <= cut else C) for m in ms}
            grises = [m for m in ms[1:] if g[m] > g[m - 2]]
            print('%-15s %s, table %s: the table\'s value is above %s up to m = %d, the constant holds from %d on; the larger of the two rises at %s and at 1002: %s; "table up to %d, then the constant" rises at %s' % (
                name, form, 'raised by 1e-9' if raise_ else 'as in the file', float(C), last, last + 2, rises, rise_at_1002, cut, grises))
            assert not rises and not rise_at_1002
print('the table then the constant from 1002 on: (a) %s at 1000 against 0.015667; (b) %s at 1000 against 0.011351' % (float(file9[1000][0]), float(file9[1000][1])))

# ---- the identity of Remark N10 (4) and where it fails, by the cell probabilities (exact)
def P(n, u):
    return F(comb(n, (n + u) // 2), 2 ** n) if (n + u) % 2 == 0 and abs(u) <= n else F(0)
def alpha(ns, p):
    """{value u: probability that the cell is flat with value u}; a cell with fewer than p classes: value 0 only."""
    out = {}
    us = range(-min(ns), min(ns) + 1) if len(ns) == p else [0]
    for u in us:
        t = F(1)
        for n in ns:
            t *= P(n, u)
        if t:
            out[u] = t
    return out
def count(cells, p):
    """(2^m prod a, number of signings with all cells flat and sum of signs != 0); the sum is p * (sum of the values of the full cells)."""
    m = sum(sum(c) for c in cells)
    dist = {0: F(1)}
    for c in cells:
        al = alpha(c, p)
        new = {}
        for t, pr in dist.items():
            for u, q in al.items():
                tt = t + (u if len(c) == p else 0)
                new[tt] = new.get(tt, 0) + pr * q
        dist = new
    tot = sum(dist.values())
    return m, tot * 2 ** m, (tot - dist.get(0, 0)) * 2 ** m
for label, cells in (('two cells of five singles', [[1] * 5, [1] * 5]),
                     ('(1^5), (1,1,1,1,11): the "924 of 1848"', [[1] * 5, [1, 1, 1, 1, 11]]),
                     ('(1^5), (3^5): an odd cell without a single', [[1] * 5, [3] * 5]),
                     ('(1^5), (1^5), (2^5): a further full cell', [[1] * 5, [1] * 5, [2] * 5]),
                     ('four cells of five singles', [[1] * 5] * 4),
                     ('(1^5), (1,1,1,1,11), (2), (4,2)', [[1] * 5, [1, 1, 1, 1, 11], [2], [4, 2]])):
    m, allflat, notzero = count(cells, 5)
    print('%-48s m = %2d: all cells flat %s signings; of them with sum not 0: %s; half of the first: %s' % (label, m, allflat, notzero, allflat / 2))
# Lemma N3's bound at the list of "924 of 1848" (referee n1a: 2016)
c = lambda h: F(comb(h, h // 2), 2 ** h)
m = 20
print('Lemma N3 at m = 20, k = 2: 2^m 2^-1 Hoo(8) c_(M-8) with M = 18: %s (the larger candidates of Q_o(18) are not formed here)' % (2 ** m * F(1, 2) * F(1, 64) * c(10)))
# referee n1b's argument: 2 sum_{u>0} a1(u) a2(u) <= a1 a2 / 2, equality iff both cells hold a single; on all pairs of odd lists with classes 1, 3, 5
import itertools
lists = [list(t) for t in itertools.combinations_with_replacement((1, 3, 5), 5)]
n_eq = n_all = 0
for A in lists:
    for B in lists:
        a1, a2 = alpha(A, 5), alpha(B, 5)
        lost = 2 * sum(a1[u] * a2.get(u, 0) for u in a1 if u > 0)
        half = sum(a1.values()) * sum(a2.values()) / 2
        assert lost <= half
        n_all += 1
        if lost == half:
            n_eq += 1
            assert 1 in A and 1 in B
        else:
            assert not (1 in A and 1 in B)
print('2 sum_(u>0) a1(u) a2(u) <= a1 a2 / 2 at all %d pairs of lists of five odd classes from {1, 3, 5}; equality at %d pairs, exactly those where both lists hold a single (asserted)' % (n_all, n_eq))
