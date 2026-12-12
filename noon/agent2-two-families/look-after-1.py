# look-after-1.py LEVELS.tsv : looks after the score of sheet 1 (not sealed; 12 December 2026), from the table to 3,000.
# A: the three rows' bites by stretch of a: how many, the mean and the spread of a - s t for a slope s fitted on that stretch alone,
#    and the stretch's own fitted slope.   B: the middles m(a) = middle d / a by the row of the bite and by stretch.
# C: the largest d over a at levels of row 3 and row 4, and whether it is the bite's own t at row-4 levels.
import math, sys
sys.path.insert(0, '/home/agent2/chomp4/sheet'); import score
L = score.read(sys.argv[1]); top = max(L); A3 = score.A3
E = [200, 500, 1000, 1500, 2000, 2500, 3001] if top <= 3000 else [200, 500, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 7000, top + 1]
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))]
print('A. the bites, by stretch of a (slope: least squares of a on t within the stretch)')
for key, name in (('row2_t', 'row 2'), ('row3_t', 'row 3'), ('row4_t', 'row 4')):
    for lo, hi in zip(E, E[1:]):
        P = [(a, L[a][key]) for a in range(lo, hi) if L[a][key] >= 0]
        s = score.slope(P); r3 = [a - A3 * t for a, t in P]
        print('  %s  a %4d-%4d: %4d bars (%.2f of 100); slope %.5f (t/a %.5f); a - (1+sqrt(2)/2) t: tenth %.1f, middle %.1f, nine tenths %.1f' % (name, lo, hi - 1, len(P), 100 * len(P) / (hi - lo), s, 1 / s, q(r3, 0.1), q(r3, 0.5), q(r3, 0.9)) if key == 'row3_t' else '  %s  a %4d-%4d: %4d bars (%.2f of 100); slope %.5f (t/a %.5f)' % (name, lo, hi - 1, len(P), 100 * len(P) / (hi - lo), s, 1 / s))
print('B. m(a) = middle d over a, by the row of the bite and by stretch: lowest, mean, highest')
for key, name in (('row2_t', 'row 2'), ('row3_t', 'row 3'), ('row4_t', 'row 4')):
    for lo, hi in zip(E, E[1:]):
        v = [L[a]['med_d'] / a for a in range(lo, hi) if L[a][key] >= 0]
        print('  %s  a %4d-%4d: %.4f  %.4f  %.4f' % (name, lo, hi - 1, min(v), sum(v) / len(v), max(v)))
print('C. the largest d over a, by the row of the bite (levels 200 on): lowest, mean, highest; and how often it is the bite\'s own t')
for key, name in (('row2_t', 'row 2'), ('row3_t', 'row 3'), ('row4_t', 'row 4')):
    lv = [a for a in range(200, top + 1) if L[a][key] >= 0]; v = [L[a]['max_d'] / a for a in lv]
    print('  %s: %.4f  %.4f  %.4f; the largest d is the bite\'s t at %d of %d levels' % (name, min(v), sum(v) / len(v), max(v), sum(1 for a in lv if L[a]['max_d'] == L[a][key]), len(lv)))
print('D. middles of c and b over a, by family (levels 200 on): mean of the level middles')
for fam, test in (('row-2 levels', lambda a: L[a]['row2_t'] >= 0), ('other levels', lambda a: L[a]['row2_t'] < 0)):
    lv = [a for a in range(max(200, top - 500), top + 1) if test(a)]
    print('  %s, the last 500 levels: middle b/a %.5f, middle c/a %.5f, middle d/a %.5f; lost positions a level over a^2: %.5f' % (fam, sum(L[a]['med_b'] / a for a in lv) / len(lv), sum(L[a]['med_c'] / a for a in lv) / len(lv), sum(L[a]['med_d'] / a for a in lv) / len(lv), sum(L[a]['lost'] / a / a for a in lv) / len(lv)))
