"""looks1.py PAPER.txt -- after the score of sheet 1 (not sealed): (a) what my model gives at a moisture of 6.5 for every flat-sawn piece,
beside the table's model columns, with how far the pith lies to the side of the board's middle; (b) a steadier way of giving the model
a piece's own shrinkage: ONE factor s on both handbook values, set so that the model's width shrinkage is the real (uncoated) one."""
import math, statistics, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables
F, Q, worst, off = tables.xiang(sys.argv[1]); sr, st = tables.OAK
def one_factor(row, cx, cy, mc):
    lo, hi = 0.2, 4.0
    f = lambda s: warp.measures(row['W'], row['T'], cx, cy, *[s * v for v in warp.fractions(sr, st, 30, mc)])['width_pct'] - row['w_unc']
    if f(lo) > 0 or f(hi) < 0: return None
    for _ in range(60):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    return (lo + hi) / 2
print('piece   side/halfwidth  width mine table   thick mine table   radius mine  table  table/mine |  s    thick(own) real   g    left-over')
rows = []
for row in F:
    th = math.radians(row['theta']); cx, cy = row['R'] * math.cos(th), row['R'] * math.sin(th)
    r, t = warp.fractions(sr, st, 30, 6.5); m = warp.measures(row['W'], row['T'], cx, cy, r, t)
    s = one_factor(row, cx, cy, 6.5); extra = ''
    if s:
        m2 = warp.measures(row['W'], row['T'], cx, cy, s * r, s * t); g = m2['curvature_mean'] / m['curvature_mean']; left = row['ratio_unc'] / g
        rows.append((row['name'], row['board'], abs(cx) / (row['W'] / 2), s, g, left, m2['thickness_pct'], row['th_unc']))
        extra = '| %.2f   %5.2f     %5.2f  %.2f   %.2f' % (s, m2['thickness_pct'], row['th_unc'], g, left)
    print('%s   %5.2f          %5.2f %5.2f      %5.2f %5.2f      %6.0f   %6.0f   %.3f     %s' % (row['name'], abs(cx) / (row['W'] / 2), m['width_pct'], row['w_model'], m['thickness_pct'], row['th_model'], m['radius_mean'], row['rad_model'], row['rad_model'] / m['radius_mean'], extra))
cen = [x for x in rows if x[2] < 0.5]
for label, sel in (('all pieces fitted', rows), ('pieces whose pith lies under the middle half of the board', cen)):
    L = [x[5] for x in sel]; print('%s: %d; factor s median %.2f; left-over median %.2f, mean %.2f, above 1 for %d' % (label, len(sel), statistics.median(x[3] for x in sel), statistics.median(L), statistics.mean(L), sum(1 for v in L if v > 1)))
by = {}
for x in cen: by.setdefault(x[1], []).append(x[5])
print('by board (pieces under the middle half): ' + '; '.join('%s %s' % (b, ', '.join('%.2f' % v for v in vs)) for b, vs in sorted(by.items())))
print('thickness with the one factor against the real: mean of (model - real) %.2f points over %d pieces' % (statistics.mean(x[6] - x[7] for x in cen), len(cen)))
