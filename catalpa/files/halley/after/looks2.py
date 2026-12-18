"""AFTER-LOOKS, second set (after the checker's report 113; its figures made again by my own program before any page tells them).
 1. Every row of the living after 84 acts on all the values through ONE number, T = the sum over those ages of 1.06^-(a-70) x living(a):
    it adds T x 1.06^-(70-x) / living(x) at age x. What each of his printed values asks of T, with the range his rounding (0.005) leaves.
 2. With the T that his 5.32 at 70 asks: his print less the table's value, age by age.
 3. The lawful rows holding his 107 persons (never rising, none above the 20 of age 84, ages 85 to 100): the greatest and the least value
    at 70; and the fewest persons, in such a row, that reach 5.32.
 4. The value at 35 against its neighbours, as ages 5 and 15 were tried.
 5. The present values: the powers with 5 in the fifth place, and which he raises.
 6. The fourth terms of the example by the exact powers.
usage: looks2.py"""
import os, math
H = os.path.expanduser('~/halley/')
def rd(f): return [l.rstrip('\n').split('\t') for l in open(H + 'data/' + f, encoding='utf-8') if not l.startswith('#') and l.strip()]
T = {int(a): int(v) for a, v in rd('table.tsv')}; ANN = [(int(a), float(v)) for a, v in rd('annuity.tsv')]; HIS = dict(ANN); PV = {int(a): float(v) for a, v in rd('pv.tsv')}; THREE = rd('three.tsv'); V = 1.0 / 1.06
PLAIN = {x: sum(V ** t * T[x + t] / T[x] for t in range(1, 85 - x)) for x in range(1, 84)}
def unit(x): return V ** (70 - x) / T[x]          # what one unit of T adds at age x
print('1. WHAT EACH PRINTED VALUE ASKS OF T (the discounted sum of the living after 84, reckoned to age 70); in brackets the range his rounding leaves')
ask = {}
for x, h in ANN:
    lo = (h - 0.005 - PLAIN[x]) / unit(x); hi = (h + 0.005 - PLAIN[x]) / unit(x); ask[x] = ((h - PLAIN[x]) / unit(x), lo, hi)
    print('   age %2d: %7.1f  (%7.1f to %7.1f)%s' % (x, ask[x][0], lo, hi, '   [T cannot be below nought]' if hi < 0 else ''))
both = min(ask[1][2], ask[10][2]); print('   ages 1 and 10 are his print to the last place only for T up to %.1f' % both)
olds = [70, 65, 55, 50, 45, 40]; print('   the ranges at 70, 65, 55, 50, 45, 40 overlap one another: %s' % ('none of them' if all(ask[a][2] < ask[b][1] for a, b in zip(olds[:-1], olds[1:])) else 'some'))
best = min(((max(abs(PLAIN[x] + t * unit(x) - HIS[x]) for x in range(20, 71, 5)), t) for t in [k / 10.0 for k in range(0, 2001)]))
bsum = min(((sum(abs(PLAIN[x] + t * unit(x) - HIS[x]) for x in range(20, 71, 5)), t) for t in [k / 10.0 for k in range(0, 2001)]))
fewest = min(sum(1 for x in range(20, 71, 5) if abs(PLAIN[x] + t * unit(x) - HIS[x]) > 0.005 + 1e-9) for t in [k / 10.0 for k in range(0, 2001)])
print('   one T for the eleven ages 20 to 70: the least greatest difference %.3f (T = %.1f); the least sum %.3f (T = %.1f); never fewer than %d of 11 beyond 0.005' % (best[0], best[1], bsum[0], bsum[1], fewest))
t70 = ask[70][0]; print(); print('2. WITH THE T THAT HIS 5.32 ASKS (%.1f): his print less the table\'s value: %s' % (t70, '; '.join('%d %+.3f' % (x, HIS[x] - (PLAIN[x] + t70 * unit(x))) for x, h in ANN)))
print()
def val(row): return PLAIN[70] + sum(V ** (85 + i - 70) * n for i, n in enumerate(row)) / T[70]
gr = [20, 20, 20, 20, 20, 7]; le = [7] * 11 + [6] * 5; assert sum(gr) == sum(le) == 107 and len(le) == 16
print('3. LAWFUL ROWS OF HIS 107 PERSONS (never rising, none above 20, ages 85 to 100): the greatest value at 70 %.3f (%s); the least %.3f (%s); his print 5.32 is %.3f to %.3f above' % (val(gr), gr, val(le), le, 5.32 - val(gr), 5.32 - val(le)))
n = 0; row = []
while True:
    row.append(20 if True else 0); n = len(row)
    # the fewest persons: twenties from 85 on, the last age holding only what is still wanted
    need = (5.32 - PLAIN[70]) * T[70] - sum(V ** (85 + i - 70) * 20 for i in range(n - 1))
    last = need / V ** (85 + n - 1 - 70)
    if last <= 20: row[-1] = math.ceil(last); break
print('   the fewest persons after 84 that reach 5.32 in such a row: %d (%s: %.3f)' % (sum(row), row, val(row)))
print()
g35 = sum(V ** t * T[35 + t] / T[35] for t in range(1, 6)) + V ** 5 * T[40] / T[35] * HIS[40]; g30a = sum(V ** t * T[30 + t] / T[30] for t in range(1, 6)) + V ** 5 * T[35] / T[30] * HIS[35]; g30b = sum(V ** t * T[30 + t] / T[30] for t in range(1, 11)) + V ** 10 * T[40] / T[30] * HIS[40]
g1 = sum(V ** t * T[1 + t] / T[1] for t in range(1, 10)) + V ** 9 * T[10] / T[1] * HIS[10]; g10 = sum(V ** t * T[10 + t] / T[10] for t in range(1, 11)) + V ** 10 * T[20] / T[10] * HIS[20]
print('4. THE VALUE AT 35: from his 10.57 at 40 it would be %.3f (he prints 11.12: %+.3f; 11,16 is one figure away); the value at 30 from his printed 11.12: %.3f (his 11.72: %+.3f); from his 10.57 at 40, passing over 35: %.3f (%+.3f)' % (g35, 11.12 - g35, g30a, 11.72 - g30a, g30b, 11.72 - g30b))
print('   the same for the others that stand alone: age 1 from his 13.44 at 10, passing over 5: %.3f (his 10.28: %+.3f); age 10 from his 12.78 at 20, passing over 15: %.3f (his 13.44: %+.3f)' % (g1, 10.28 - g1, g10, 13.44 - g10))
print()
five = [(k, V ** k) for k in sorted(PV) if int(V ** k * 1e5) % 10 == 5]
print('5. THE PRESENT VALUES: of his %d, the powers with 5 in the fifth place are %d: %s' % (len(PV), len(five), '; '.join('%d years %.8f, he %.4f (%s)' % (k, p, PV[k], 'raised' if PV[k] > int(p * 1e4) / 1e4 + 1e-9 else 'not raised') for k, p in five)))
oth = [k for k in PV if k not in dict(five) and abs(PV[k] - round(V ** k, 4)) > 1e-9]; print('   the other %d: as the power rounded to four places in %d' % (len(PV) - len(five), len(PV) - len(five) - len(oth)))
print()
N3 = T[10] * T[30] * T[40]
print('6. THE EXAMPLE\'S FOURTH TERMS BY THE EXACT POWERS: ' + '; '.join('year %s: %.8f (he %s)' % (r[0], V ** int(r[0]) * (T[10] - T[10 + int(r[0])]) * (T[30] - T[30 + int(r[0])]) * (T[40] - T[40 + int(r[0])]) / N3, r[6]) for r in THREE))
