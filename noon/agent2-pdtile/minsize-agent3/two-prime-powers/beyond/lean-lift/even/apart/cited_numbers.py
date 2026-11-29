"""agent3, 29 November 2026.  Every number that apart.md cites, printed by program."""
import json
from fractions import Fraction as Fr
from math import comb
from oddtable import U, event, ceiling, P_
from design2 import primes_upto, bad_count, families
from mixed import mixed
from check_mixed import count_bad
print('U(m) for m = 3, 5, 7, 9, 11, 13:', [str(U(m)) for m in (3, 5, 7, 9, 11, 13)])
print('U(13) * 2^13 =', U(13) * 2 ** 13, ' terms p = 3, 5, 7, 11, 13 (in 8192ths):', [str(Fr(2, 2 ** (p - 1)) * P_(13 - p + 1, 1) * 8192) for p in (3, 5, 7, 11, 13)])
print('event of the family (3, 5, 7) for m = 13, 15, 17 in signings:', [str(event(m, [3, 5, 7]) * 2 ** m) for m in (13, 15, 17)], '; of (3, 5, 11) for m = 17:', event(17, [3, 5, 11]) * 2 ** 17)
for m in (13, 15, 17, 19):
    ce, n = ceiling(m); print('m = %d: ceiling for systems of singles %s = %d of 2^%d, from %d sets of an odd number (three or more) of primes that fit' % (m, ce, ce * 2 ** m, m, n))
D, L = mixed(zero11=(0, 1)); B = [0] + D
print('the thirteen marks on Z_%d:' % L, B)
for p in (3, 5, 7, 11, 13): print('   residues modulo %d:' % p, [b % p for b in B], ' nonzero at positions', [i for i, b in enumerate(B) if b % p])
d = {3: frozenset((1, 2)), 5: frozenset(range(3, 7)), 7: frozenset(range(7, 13)), 11: frozenset(range(3, 13)), 13: frozenset(range(1, 13))}
print('   by the rule (design2.bad_count):', bad_count(d, 13), ' from the definition (check_mixed.count_bad):', count_bad(B, L), 'of', 2 ** 13)
sh = {p: frozenset(range(1, p)) for p in (3, 5, 7, 11, 13)}
print('   the shared system on thirteen elements by the rule:', bad_count(sh, 13), '; families of the shared system:', [F for F in families(sh, 13, 5) if len(F) > 1])
rows = json.load(open('oddbest.json'))
print('rows of oddbest.json:', len(rows), 'for m =', [r['m'] for r in rows])
pic = {r['m']: r for r in json.load(open('picture-data-before.json'))['rows']}
gains = [(r['m'], 100 * (r['scaled'] / pic[r['m']]['example_scaled'] - 1)) for r in rows]
print('gain over the picture as it was, per cent:', ' '.join('%d: %.3f' % g for g in gains))
print('smallest and largest gain:', '%.4f' % min(g for m, g in gains), '%.4f' % max(g for m, g in gains), '; all positive:', all(g > 0 for m, g in gains))
for lo, hi in ((13, 21), (23, 33), (35, 999)):
    gs = [g for m, g in gains if lo <= m <= hi]; print('   m from %d to %d: gains between %.4f and %.4f per cent (%d rows)' % (lo, hi, min(gs), max(gs), len(gs)))
att = [r['m'] for r in rows if r['ceiling_systems'] and r['ceiling_systems'] == r['bad']]
print('ceiling attained for m =', att)
gap = [(r['m'], 100 * (int(r['ceiling_systems']) / int(r['bad']) - 1)) for r in rows if r['ceiling_systems']]
print('ceiling above found, per cent, largest: %.4f at m = %d' % max((g, m) for m, g in gap))
print('long run: sqrt(2/pi) * c* = 0.52731174...; scaled values at 199, 399, 599, 799, 999:', ['%.6f' % r['scaled'] for r in rows if r['m'] >= 199])
print('the picture before, m = 13: ceiling', pic[13]['ceiling'], '=', '%.4f' % pic[13]['ceiling_value'], 'source:', pic[13]['source'], '; found', pic[13]['example'])
print('the picture before, examples: m = 3:', pic[3]['example_marks'][:90], '| m = 9:', pic[9]['example_marks'][:120], '| m = 21:', pic[21]['example_marks'][:60], '| m = 23:', pic[23]['example_marks'][:70], '| m = 33:', pic[33]['example_marks'][:70], '| m = 35:', pic[35]['example_marks'][:70])
# the first text's example for seven elements (section 17): which elements are the singles of 3, 5, 7, and its count
B7 = [0, 3, 9, 12, 32, 36, 97]
for p in (3, 5, 7):
    big = max(range(p), key=lambda r: sum(1 for b in B7 if b % p == r))
    print('seven elements %s on Z_105: modulo %d the class of %d holds %d elements; the others, one in each other class:' % (B7, p, big, sum(1 for b in B7 if b % p == big)), sorted(b for b in B7 if b % p != big), '; classes', sorted(b % p for b in B7))
print('   bad signings from the definition:', count_bad(B7, 105), 'of', 2 ** 7, '; U(7) * 2^7 =', U(7) * 2 ** 7)
