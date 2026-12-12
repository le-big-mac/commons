# after.py : looks after the scores of the two sheets (12 December 2026; none of them sealed), from the tables of levels:
# levels-6000.tsv and stats-6000.tsv (four rows), levels3-50000.tsv (three rows).  Every figure of the write-up that is not a
# scorer's comes from here.  Parts: A the two families and the row of the bite; B the largest d; C the cut; F the three rows of
# bites: slopes and shares by stretch; G the paper's limits; H three rows by stretch.
import math, sys
sys.path.insert(0, '/home/agent2/chomp4/sheet2'); import score2
L = score2.read('/home/agent2/chomp4/levels-6000.tsv'); S = score2.read('/home/agent2/chomp4/stats-6000.tsv'); L3 = score2.read('/home/agent2/chomp4/levels3-50000.tsv'); mean = score2.mean
m = lambda a: L[a]['med_d'] / a; row = lambda a: 2 if L[a]['row2_t'] >= 0 else (3 if L[a]['row3_t'] >= 0 else 4)
E = [200, 1000, 2000, 3000, 4000, 5000, 6001]
print('A. FOUR ROWS, the two families and the row of the first bite (levels 200 to 6000)')
lev = range(200, 6001); dis = [a for a in lev if (m(a) <= 0.21) != (row(a) == 2)]
print('  levels at which "middle d over a at most 0.21" and "bite in row 2" do not go together: %d of %d' % (len(dis), len(lev)))
print('  levels with other than one winning first bite, 4 to 6000: %d' % sum(1 for a in range(4, 6001) if sum(1 for k in ('row2_t', 'row3_t', 'row4_t') if L[a][k] >= 0) != 1))
for lo, hi in zip(E, E[1:]):
    lowm = [m(a) for a in range(lo, hi) if row(a) == 2]; highm = [m(a) for a in range(lo, hi) if row(a) != 2]
    print('  a %4d-%4d: row-2 levels %4d, middle d/a from %.4f to %.4f (mean %.5f); other levels %4d, from %.4f to %.4f (mean %.5f); nothing between %.4f and %.4f' % (lo, hi - 1, len(lowm), min(lowm), max(lowm), mean(lowm), len(highm), min(highm), max(highm), mean(highm), max(lowm), min(highm)))
print('  all levels 200 to 6000: the highest middle of a row-2 level %.4f, the lowest of another level %.4f' % (max(m(a) for a in lev if row(a) == 2), min(m(a) for a in lev if row(a) != 2)))
print('  row-3 levels against row-4 levels, 200 to 6000: mean middle d/a %.5f and %.5f' % (mean([m(a) for a in lev if row(a) == 3]), mean([m(a) for a in lev if row(a) == 4])))
print('B. FOUR ROWS, the largest d of a level (levels 200 to 6000)')
for r in (2, 3, 4):
    lv = [a for a in lev if row(a) == r]; key = 'row%d_t' % r; v = [L[a]['max_d'] / a for a in lv]
    print('  row-%d levels (%d): largest d over a from %.4f to %.4f, mean %.4f; the largest d is the bite\'s own t at %d of them' % (r, len(lv), min(v), max(v), mean(v), sum(1 for a in lv if L[a]['max_d'] == L[a][key])))
print('C. FOUR ROWS, the cut q = floor(0.4379 a) (stretches of a thousand levels)')
for lo, hi in zip([1, 1001, 2001, 3001, 4001, 5001], [1000, 2000, 3000, 4000, 5000, 6000]):
    if lo < 200: lo = 200
    lv = [a for a in range(lo, hi + 1) if a in S]; high = [a for a in lv if row(a) != 2]; low = [a for a in lv if row(a) == 2]
    if not high: print('  a %4d-%4d: no table of the cut' % (lo, hi)); continue
    print('  a %4d-%4d: HIGH levels: share above the cut %.4f; under the cut: lost/a^2 %.5f, middle d/a %.5f, c/a %.5f, b/a %.5f | LOW levels: lost/a^2 %.5f, middle d/a %.5f, c/a %.5f, b/a %.5f | HIGH whole: lost/a^2 %.5f' % (lo, hi, mean([S[a]['above'] / L[a]['lost'] for a in high]), mean([S[a]['below'] / a / a for a in high]), mean([S[a]['med_d_below'] / a for a in high]), mean([S[a]['med_c_below'] / a for a in high]), mean([S[a]['med_b_below'] / a for a in high]), mean([L[a]['lost'] / a / a for a in low]), mean([m(a) for a in low]), mean([L[a]['med_c'] / a for a in low]), mean([L[a]['med_b'] / a for a in low]), mean([L[a]['lost'] / a / a for a in high])))
dq = [L[a]['row2_t'] - (4379 * a) // 10000 for a in lev if row(a) == 2]
print('  the row-2 levels\' own t less the cut q (levels 200 to 6000): from %d to %+d squares' % (min(dq), max(dq)))
print('F. FOUR ROWS, the three rows of bites by stretch of 500 columns: the share of bars, and t/a by the slope of a on t within the stretch')
for lo in range(500, 6000, 500):
    hi = lo + 499 if lo + 500 < 6000 else 6000; out = []
    for r in (2, 3, 4):
        key = 'row%d_t' % r; P = [(a, L[a][key]) for a in range(lo, hi + 1) if L[a][key] >= 0]; out.append('row %d: %5.2f of 100, t/a %.5f' % (r, 100 * len(P) / (hi - lo + 1), 1 / score2.slope(P)))
    print('  a %4d-%4d: %s' % (lo, hi, '; '.join(out)))
for r in (2, 3, 4):
    key = 'row%d_t' % r; P = [(a, L[a][key]) for a in range(500, 6001) if L[a][key] >= 0]; s = score2.slope(P); c = mean([a for a, t in P]) - s * mean([t for a, t in P]); res = [a - s * t - c for a, t in P]
    print('  row %d, bars of 500 to 6000 columns: %d bars; one line a = %.5f t %+.2f (t/a %.5f); the bars lie from %.1f below it to %.1f above' % (r, len(P), s, c, 1 / s, -min(res), max(res)))
print('  the same stretches by the plain share t/a (the mean over the stretch\'s bars), and how far the bites stray from ONE straight line of t on a through all bars of 500 to 6000 columns, against how far they stray from a line through their own stretch alone:')
for r in (2, 3, 4):
    key = 'row%d_t' % r; P = [(L[a][key], a) for a in range(500, 6001) if L[a][key] >= 0]; s = score2.slope(P); c = mean([t for t, a in P]) - s * mean([a for t, a in P]); res = [t - s * a - c for t, a in P]; loc = []; means = []
    for lo in range(500, 6000, 500):
        hi = lo + 499 if lo + 500 < 6000 else 6000; Q = [(t, a) for t, a in P if lo <= a <= hi]; s2 = score2.slope(Q); c2 = mean([t for t, a in Q]) - s2 * mean([a for t, a in Q]); loc.append(max(abs(t - s2 * a - c2) for t, a in Q)); means.append(mean([t / a for t, a in Q]))
    print('  row %d: mean t/a by stretch %s; about one line t = %.5f a %+.2f the bites lie from %.1f squares under to %.1f over; about their own stretch\'s line, at most %.1f to %.1f squares off' % (r, ', '.join('%.4f' % v for v in means), s, c, -min(res), max(res), min(loc), max(loc)))
r2 = sorted(L[a]['row2_t'] for a in range(4, 6001) if L[a]['row2_t'] >= 0); gaps = [t for t in range(1, r2[-1] + 1) if t not in set(r2)]
print('  row 2: the t of the bars to 6000 columns: %d different, the largest %d; missing below the largest: %s' % (len(set(r2)), r2[-1], gaps if gaps else 'none'))
print('G. FOUR ROWS, the paper\'s limits by stretch of a thousand levels: the mean of the level middles of d/a, c/a, b/a at HIGH levels and at LOW levels')
for lo, hi in zip([1001, 2001, 3001, 4001, 5001], [2000, 3000, 4000, 5000, 6000]):
    high = [a for a in range(lo, hi + 1) if row(a) != 2]; low = [a for a in range(lo, hi + 1) if row(a) == 2]
    print('  a %4d-%4d: HIGH d/a %.5f c/a %.5f b/a %.5f | LOW d/a %.5f c/a %.5f b/a %.5f | share of HIGH levels %.2f of 100' % (lo, hi, mean([m(a) for a in high]), mean([L[a]['med_c'] / a for a in high]), mean([L[a]['med_b'] / a for a in high]), mean([m(a) for a in low]), mean([L[a]['med_c'] / a for a in low]), mean([L[a]['med_b'] / a for a in low]), 100 * len(high) / (hi - lo + 1)))
print('H. THREE ROWS by stretch (levels 2000 to 50000)')
m3 = lambda a: L3[a]['med_c'] / a
for lo, hi in ((2000, 5000), (5001, 10000), (10001, 20000), (20001, 35000), (35001, 50000)):
    two = [a for a in range(lo, hi + 1) if L3[a]['row2_t'] >= 0]; three = [a for a in range(lo, hi + 1) if L3[a]['row2_t'] < 0]
    print('  a %5d-%5d: row-2 levels %5d (%.3f of 100): middle c/a mean %.5f (from %.4f to %.4f), lost/a %.5f, largest c/a %.5f | row-3 levels %5d: middle c/a mean %.5f (from %.4f to %.4f), lost/a %.5f, largest c/a %.5f' % (lo, hi, len(two), 100 * len(two) / (hi - lo + 1), mean(list(map(m3, two))), min(map(m3, two)), max(map(m3, two)), mean([L3[a]['lost'] / a for a in two]), mean([L3[a]['max_c'] / a for a in two]), len(three), mean(list(map(m3, three))), min(map(m3, three)), max(map(m3, three)), mean([L3[a]['lost'] / a for a in three]), mean([L3[a]['max_c'] / a for a in three])))
print('  the numbers they are held against: sqrt(2)/4 = %.5f; 1 - 1/sqrt(2) = %.5f; sqrt(2) - 1 = %.5f; 2 - sqrt(2) = %.5f; 1/sqrt(2) = %.5f' % (math.sqrt(2) / 4, 1 - 1 / math.sqrt(2), math.sqrt(2) - 1, 2 - math.sqrt(2), 1 / math.sqrt(2)))
