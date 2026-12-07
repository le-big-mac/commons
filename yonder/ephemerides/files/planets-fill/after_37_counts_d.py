"""agent3, 7 Dec 2026.  After the referee's thirty-eighth look (reader-32/report-reader-38.md).  Two counts made
again, with the classes and the days of after_37_counts_c.py (its own text for the readings, the rounds and the
steps):
 (a) in how many years each class ALONE has the least share of steady steps (the step to the next day the same as
     the step before), and in how many years two classes tie for the least: after_37_counts_c.py gave a tie to the
     first class, the row days, and so said 18 years where the row days alone have 16 and tie in two;
 (b) on what share of the days of each class the step changes by exactly one minute (up or down).
usage: after_37_counts_d.py OUT.json"""
import sys, io, json
from fractions import Fraction
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; S1 = {j: V[j + 1] - V[j] for j in V if j + 1 in V and abs(V[j + 1] - V[j]) < 300}; Yr = {}
for Y in range(1475, 1507):
    E = {c: {'days': 0, 'steady': 0, 'by_one': 0} for c in (0, 1, 2)}; seen = set(); lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
    for r in RY[str(Y)]['rounds']:
        for k in list(range(1, 39)) + list(range(77, 115)):
            j = r['first_noon_jdn'] + k
            if lo <= j <= hi and j in S1 and j - 1 in S1 and j not in seen: seen.add(j); c = (k if k < 42 else k - 76) % 3; E[c]['days'] += 1; E[c]['steady'] += S1[j] == S1[j - 1]; E[c]['by_one'] += abs(S1[j] - S1[j - 1]) == 1
    Yr[Y] = E
C = json.load(open(D + 'after-37-counts-c.json'))['years']; assert all(C[str(Y)][str(c)] == [Yr[Y][c]['steady'], Yr[Y][c]['days']] for Y in Yr for c in (0, 1, 2)), 'not the days of after_37_counts_c.py'
names = {0: 'the row days', 1: 'the day after a row', 2: 'the day before a row'}; out = {}
for name, ys in (('1475 to 1483', range(1475, 1484)), ('1484 to 1506', range(1484, 1507))):
    ys = list(ys); alone = {0: [], 1: [], 2: []}; ties = []
    for Y in ys:
        sh = {c: Fraction(Yr[Y][c]['steady'], Yr[Y][c]['days']) for c in (0, 1, 2)}; m = min(sh.values()); w = [c for c in (0, 1, 2) if sh[c] == m]
        if len(w) == 1: alone[w[0]].append(Y)
        else: ties.append([Y, w])
    tot = {c: [sum(Yr[Y][c][k] for Y in ys) for k in ('steady', 'by_one', 'days')] for c in (0, 1, 2)}
    out[name] = {'years': len(ys), 'alone_least': {str(c): alone[c] for c in alone}, 'ties_for_the_least': ties, 'steady_by_one_days': {str(c): tot[c] for c in tot}}
    print('%s (%d years): the least share of steady steps is alone on %s; ties: %s' % (name, len(ys), '; '.join('%s in %d years' % (names[c], len(alone[c])) for c in (0, 1, 2)), '; '.join('%d (%s)' % (Y, ' and '.join(names[c] for c in w)) for Y, w in ties) or 'none'))
    print('   the step changes by exactly one minute on %s' % '; '.join('%d of %d = %.3f of %s' % (tot[c][1], tot[c][2], tot[c][1] / float(tot[c][2]), names[c]) for c in (0, 1, 2)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 37 COUNTS D DONE')
