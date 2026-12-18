"""AFTER-LOOKS (the sealed run is known: out/run.out). Three questions about his fifteen annuity values, each tried by program.
 1. Each value against the one after it: a(x) reckoned from his own printed a(x + 5) by the five years between (exact arithmetic on his
    table). A value that follows from its successor shows nought here whatever the table's end is taken to be.
 2. The table's end. What the ages after 84 can add at age 70: the most that any falling row of numbers can add that starts no higher than
    his 20 at 84 and holds his 107 persons; and rows that fall evenly from 20 at 84 to nought at an age A, with the persons they hold and
    the fifteen values they give.
 3. Ages 5 and 15, the two that fit neither their successors nor any end of the table: every plain reading I can think of, each named.
 4. "38 to 1 for a Man of 50": every plain reading.
usage: looks.py"""
import os, sys, math
H = os.path.expanduser('~/halley/')
def rd(f): return [l.rstrip('\n').split('\t') for l in open(H + 'data/' + f, encoding='utf-8') if not l.startswith('#') and l.strip()]
T = {int(a): int(v) for a, v in rd('table.tsv')}; ANN = [(int(a), float(v)) for a, v in rd('annuity.tsv')]; HIS = dict(ANN); V = 1.0 / 1.06
def ann(L, x, t0=1):
    return sum(V ** t * L[x + t] / L[x] for t in range(t0, max(L) - x + 1))
PLAIN = {x: ann(T, x) for x in range(1, 84)}
print('1. EACH VALUE FROM THE NEXT: a(x) = the five years between, exactly, + 1.06^-k x living(x + k) / living(x) x his printed a(x + k)')
for (x, h), (y, hy) in zip(ANN[:-1], ANN[1:]):
    k = y - x; part = sum(V ** t * T[x + t] / T[x] for t in range(1, k + 1)); got = part + V ** k * T[y] / T[x] * hy
    print('   age %2d: from his %5.2f at %2d: %6.3f; his print %5.2f; his less this %+.3f   (his less the plain sum to 84: %+.3f)' % (x, hy, y, got, h, h - got, h - PLAIN[x]))
print('   age 70: nothing after it in his table of annuities; his 5.32 less the plain sum to 84: %+.3f' % (HIS[70] - PLAIN[70]))
print()
print('2. THE TABLE\'S END. At age 70 his print is %.2f, the plain sum to 84 is %.3f: the ages after 84 would have to add %.3f, that is, sum of 1.06^-(a-70) x living(a) = %.1f' % (HIS[70], PLAIN[70], HIS[70] - PLAIN[70], (HIS[70] - PLAIN[70]) * T[70]))
# the most a falling row holding 107 persons, none above 20, can add: fill the earliest ages with 20
row = []; left = 107
while left > 0: row.append(min(20, left)); left -= row[-1]
add = sum(V ** (85 + i - 70) * n for i, n in enumerate(row)) / T[70]
print('   the most his 107 persons can add (a falling row, none above the 20 of age 84: %s from 85 on): %.3f, so at most %.3f at 70' % (row, add, PLAIN[70] + add))
print('   all 107 at age 85 (not a falling row): %.3f, so %.3f' % (V ** 15 * 107 / T[70], PLAIN[70] + V ** 15 * 107 / T[70]))
print('   rows falling evenly from 20 at 84 to nought at an age A: A, persons after 84, the value at 70, and the sum of |mine - his| over the eleven ages 20 to 70')
best = None
for A in range(90, 111):
    L = dict(T); n = A - 84
    for a in range(85, A): L[a] = 20.0 * (A - a) / n
    pers = sum(L[a] for a in range(85, A)); v70 = ann(L, 70); sad = sum(abs(ann(L, x) - HIS[x]) for x in range(20, 71, 5))
    if best is None or sad < best[0]: best = (sad, A, L, pers)
    print('      A = %3d: %5.1f persons; %.3f; %.3f' % (A, pers, v70, sad))
sad, A, L, pers = best
print('   the best of these, A = %d (%.0f persons after 84, where he gives 107): mine less his, age by age: %s' % (A, pers, '; '.join('%d %+.3f' % (x, ann(L, x) - HIS[x]) for x, h in ANN)))
LT = dict(T); w = {a: float(101 - a) for a in range(85, 101)}; s = sum(w.values())
for a in w: LT[a] = 107.0 * w[a] / s
print('   (the sealed run\'s tail, his 107 on 85 to 100: sum of |mine - his| over 20 to 70: %.3f; the plain sum: %.3f)' % (sum(abs(ann(LT, x) - HIS[x]) for x in range(20, 71, 5)), sum(abs(PLAIN[x] - HIS[x]) for x in range(20, 71, 5))))
print()
print('3. AGES 5 AND 15: plain readings, each with its value and its distance from his print')
for x in (5, 15, 10, 20):
    h = HIS[x]; y = x + 5; hy = HIS[y]; part = sum(V ** t * T[x + t] for t in range(1, 6)); R = []
    R.append(('the plain sum to 84 (his rule)', PLAIN[x]))
    R.append(('from his next value, exactly', (part + V ** 5 * T[y] * hy) / T[x]))
    for d in (1, 2, -1):
        if x + d >= 1: R.append(('the whole divided by the living of age %d in place of %d' % (x + d, x), PLAIN[x] * T[x] / T[x + d]))
    R.append(('the person taken a year older (the row %d)' % (x + 1), PLAIN[x + 1])); R.append(('the person taken a year younger (the row %d)' % (x - 1), PLAIN[x - 1]))
    R.append(('the first payment at once (one more year\'s purchase)', 1.0 + PLAIN[x])); R.append(('the first year\'s payment left out', ann(T, x, 2)))
    R.append(('the last of the five years between counted twice', (part + V ** 5 * T[y] + V ** 5 * T[y] * hy) / T[x])); R.append(('the first of the five years between left out', (part - V * T[x + 1] + V ** 5 * T[y] * hy) / T[x]))
    R.append(('interest at 5 in the hundred', sum((1 / 1.05) ** t * T[x + t] / T[x] for t in range(1, 85 - x))))
    R.append(('the next value taken without the chance of living to it (1.06^-5 x his a(%d) added whole)' % y, part / T[x] + V ** 5 * hy))
    print('   AGE %d, his print %.2f:' % (x, h))
    for nm, v in sorted(R, key=lambda r: abs(r[1] - h)): print('      %-86s %7.3f  (%+.3f)%s' % (nm, v, v - h, '   <-- within 0.015' if abs(v - h) <= 0.015 else ''))
    one = sorted({round(c, 2) for c in ([h + s * 10 ** e * k for s in (1, -1) for e in (-2, -1, 0, 1) for k in range(1, 10)]) if c > 0 and len('%.2f' % c) == len('%.2f' % h) and sum(a != b for a, b in zip('%.2f' % c, '%.2f' % h)) == 1}, key=lambda c: abs(c - PLAIN[x]))
    print('      a print with one figure changed that is nearest the plain sum: %.2f (%+.3f from it)' % (one[0], one[0] - PLAIN[x]))
print()
print('4. "38 to 1 for a Man of 50" (he gives "100 to 1" for a man of 20 by the same rule): readings')
for nm, v in (('the living of 51 to the dead of the year (his rule of p. 601)', T[51] / (T[50] - T[51])), ('the living of 50 to the dead of the year', T[50] / (T[50] - T[51])), ('the year before: the living of 50 to the dead between 49 and 50', T[50] / (T[49] - T[50])),
              ('a man of 40 in place of 50', T[41] / (T[40] - T[41])), ('a man of 45', T[46] / (T[45] - T[46])), ('a man of 46', T[47] / (T[46] - T[47])), ('a man of 60', T[61] / (T[60] - T[61])),
              ('a man of 20 by the same rule (he: 100)', T[21] / (T[20] - T[21]))):
    print('      %-66s %5.1f to 1' % (nm, v))
print('      a print with one figure changed nearest the rule\'s %.1f: 30 or 31' % (T[51] / (T[50] - T[51])))
