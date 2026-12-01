"""Plan for twenty-four elements: evaluations (NOT proofs) of what 'one size up' lemmas would give, the heavy lists of
five even sizes with their numbers at the first level of 5, and what the open rows need.  Inputs: numbers of earlier
texts as named in plan24.md.
usage: lem24.py"""
from math import comb
from itertools import combinations_with_replacement
import table24 as t
b, O, Z, M, Eq = t.b, t.O, t.Z, t.M, t.Eq
X = 30928
for name, total in (('the brief\'s 3205822', 3205822), ('this plan\'s 3206110', 3206110)):
    target = total - comb(24, 12)
    R = t.Rules(24, X, t.os24)
    op = []
    for sp in t.splits(24):
        E, S, III = R.row(sp)
        lem = t.III_lemma(sp, t.PAIR) if (len(sp) == 3 and all(r % 2 == 0 for r in sp)) else None
        tot = E + S + (min(III, lem[0]) if lem else III) + X
        if tot > target: op.append((sp, tot - target))
    print('against %s (outside F_0: %d), at X = %d: %d open rows: %s' % (name, target, X, len(op), '; '.join('%s +%d' % (str(sp).replace(' ', ''), d) for sp, d in op)))
TARGET = 3206110 - comb(24, 12)
print('number to reach outside F_0 from here on: %d (the new count); the brief\'s: %d' % (TARGET, 3205822 - comb(24, 12)))
# two classes
N19, B19, B19o = 16668, 65526, 57346
def IIImax(m, excl):
    best = (0, ())
    for a in range(m - 1, 0, -1):
        c = m - a
        if a >= c and (a, c) not in excl: best = max(best, (b[a] * b[c], (a, c)))
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if c >= d >= 1 and (a, c, d) not in excl: best = max(best, (b[a] * b[c] * b[d], (a, c, d)))
    return best
III19, at19 = IIImax(19, {(17, 1, 1)})
c1 = 8 * N19
c2 = 2 * N19 + max(3 * 2 * comb(17, 9) + 6 * 544, 6 * B19o)
c3 = 2 * B19 + 6 * III19
c4 = max(2 * B19 + 4 * III19, 2 * N19 + 4 * B19)
c5 = 2 * B19
l195 = max(c1, c2, c3, c4, c5)
print('(19,5): the planner\'s evaluation of L175\'s five cases one size up (largest product of b over the classes of nineteen not (17,1,1): %d at %s): %d, %d, %d, %d, %d: III <= %d; row %d at X; %+d' % (III19, at19, c1, c2, c3, c4, c5, l195, l195 + X, l195 + X - TARGET))
l213 = max(248462 + 62838 + 2178, 2 * 215998)
print('(21,3): L193 one size up: max(248462 + (62838 + 2178), 2 * 215998) = %d; with O21\'s 210194: %d; row %d at X; %+d' % (l213, max(248462 + 65016, 2 * 210194), l213 + X, l213 + X - TARGET))
R = t.Rules(24, X, t.os24)
print('(17,7): (R3) with os(17) = 15344: III = %d, row %+d' % (R.row((17, 7))[2], R.row((17, 7))[2] + X - TARGET))
E, II, III = R.row((9, 9, 6))
print('(9,9,6): (R6): II <= NU(15) * min(NU(15)/2, M(9) + NP(18)/2, 2^9) = 1202 * min(601, %d, 512) = %d; III = %d; needed: II <= %d' % (M(9) + 544 // 2, II, III, TARGET - X - III))
# pair lemmas needed for the rows with a class of two
for sp in ((16, 6, 2), (14, 8, 2), (12, 10, 2)):
    E, S, III = R.row(sp); a, c, _ = sp
    rule = (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c)
    print('%s: pairs needed at the Rules\' S\' = %d: at most %d; rule (R2) has %d (share %.3f)' % (sp, S, (TARGET - E - X - S) // 2, rule, (TARGET - E - X - S) / 2 / rule))
print('shares of the rule reached at twenty-two: P146 %.3f (%.3f with Remark P146\'), P128 %.3f, P1010 %.3f (%.3f)' % (14616 / 20372, 14216 / 20372, 13276 / 19404, 14184 / 21760, 14008 / 21760))
# rows with a class of four and a pair lemma
for sp, pairs in (((14, 6, 4), 14216), ((12, 8, 4), 13276), ((10, 10, 4), 14008)):
    E, S, III = R.row(sp)
    print('%s: E = %d; 6 * %d = %d; with the Rules\' S\' = %d: row %d (%+d); III + S\' may have %d' % (sp, E, pairs, 6 * pairs, S, E + 6 * pairs + S + X, E + 6 * pairs + S + X - TARGET, TARGET - E - X))
E, S, III = R.row((16, 4, 4))
print('(16,4,4): E = %d; 36 * 2226 = %d (R16a: |Z| <= 2208 + 18 for sixteen elements); then S\' + N\' may have %d; the best multiset has 8706 + 30520 = %d and III = 36 * 2208' % (E, 36 * 2226, TARGET - E - 36 * 2226, 8706 + 30520))
E, S, III = R.row((18, 4, 2))
print('(18,4,2): E = %d; S\' <= 6 * 2178 = %d; III <= 12 * O(18) = %d: row %d (%+d); with 12 * 8468 (W18) for III outside N\': %d (%+d)' % (E, S, III, E + S + III + X, E + S + III + X - TARGET, E + S + 12 * 8468 + X, E + S + 12 * 8468 + X - TARGET))
E, S, III = R.row((20, 2, 2))
print('(20,2,2): E = %d; the record: 4 * 31776 + 7714 + 30928 = %d; the new multiset: 4 * 31848 + 7714 + 30928 = %d; single bounds 4 * 32256 + 8206 + 30928 = %d would be %+d' % (E, 4 * 31776 + 7714 + 30928, 4 * 31848 + 7714 + 30928, 4 * 32256 + 8206 + 30928, E + 4 * 32256 + 8206 + 30928 - TARGET))
# heavy lists for twenty-four: five even sizes; signings with five equal sums other than 0 (bad at the first level of 5)
def pure(sizes):
    tot = 0
    for s in range(-min(sizes), min(sizes) + 1):
        if s == 0 or any((c + s) % 2 for c in sizes): continue
        p = 1
        for c in sizes: p *= comb(c, (c + s) // 2)
        tot += p
    return tot
NP5 = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}       # the largest number that I know of signings outside sum 0 bad at a power of 5 (10: N1; 12: N12; 14, 16: (4,4,2,2,2), (4,4,4,2,2): my arithmetic)
def Tset(sizes):
    p = q = 1
    for c in sizes: p *= Z(c) + NP5[c]; q *= Z(c)
    return p - q
lists = sorted((l for l in combinations_with_replacement(range(2, 18, 2), 5) if sum(l) == 24), key=lambda l: -pure(l) - Tset(l))
print('%d lists of five even sizes with sum 24; five equal sums other than 0, and (my arithmetic, a count of the set T(B,i) for the best second level that I know) the signings bad at a higher power of 5:' % len(lists))
for l in lists:
    print('   %s: %d + %d = %d' % (str(tuple(reversed(l))).replace(' ', ''), pure(l), Tset(l), pure(l) + Tset(l)))
seven = sorted((l for l in combinations_with_replacement(range(2, 14, 2), 7) if sum(l) == 24), key=lambda l: -pure(l))[:4]
print('seven even sizes with sum 24, seven equal sums other than 0: ' + '; '.join('%s: %d' % (str(tuple(reversed(l))).replace(' ', ''), pure(l)) for l in seven))
el = sorted((l for l in combinations_with_replacement(range(2, 6, 2), 11) if sum(l) == 24), key=lambda l: -pure(l))
print('eleven even sizes with sum 24: ' + '; '.join('%s: %d' % (str(tuple(reversed(l))).replace(' ', ''), pure(l)) for l in el))
print('S under (6,6,4,4,4) by hand: both pairs in one class of six: 2 * (2*15*64 + 6) = %d; the pairs a class of four: %d (five equal sums of A = (6,6,4,4,2))' % (2 * (2 * 15 * 64 + 6), pure((6, 6, 4, 4, 2))))
