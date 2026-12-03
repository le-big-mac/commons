"""looks2.py PAPER.txt -- how the after-look's answer (the median left-over) moves with the choices I made in it: the moisture taken
for all pieces (6.0, 6.5, 7.0, or each piece's own, fitted on the table's model width where that can be done); what is scaled (both
handbook figures, the tangential one alone, or both set from the piece's own width AND thickness loss by least squares on one factor);
how curvature is measured (the mean of the two faces' curvatures, or one over the mean of their radii, or the cup under a straight
edge on the face towards the bark); with each board left out in turn; and counting each board once."""
import math, statistics, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables
F, Q, worst, off = tables.xiang(sys.argv[1]); sr, st = tables.OAK
def geom(row): th = math.radians(row['theta']); return row['R'] * math.cos(th), row['R'] * math.sin(th)
def curv(m, how): return {'mean of curvatures': m['curvature_mean'], 'one over mean radius': 1 / m['radius_mean'], 'hollow of bark face': m['cup_top_chord']}[how]
def bis(f, lo, hi):
    if f(lo) * f(hi) > 0: return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
def left(row, mc, scale, how):
    cx, cy = geom(row); W, T = row['W'], row['T']
    if mc == 'own':
        mc = warp.fit_mc(row['w_model'], 'width_pct', W, T, cx, cy, sr, st)
        if mc is None or not 4 <= mc <= 9: return None
    r, t = warp.fractions(sr, st, 30, mc); m0 = warp.measures(W, T, cx, cy, r, t)
    if scale == 'both':
        s = bis(lambda s: warp.measures(W, T, cx, cy, s * r, s * t)['width_pct'] - row['w_unc'], 0.2, 4); rt = (s * r, s * t) if s else None
    elif scale == 'tangential only':
        s = bis(lambda s: warp.measures(W, T, cx, cy, r, s * t)['width_pct'] - row['w_unc'], 0.2, 4); rt = (r, s * t) if s else None
    else:      # one factor, least squares on width and thickness together
        best = min((((lambda m: (m['width_pct'] - row['w_unc']) ** 2 + (m['thickness_pct'] - row['th_unc']) ** 2)(warp.measures(W, T, cx, cy, s * r, s * t)), s) for s in [0.5 + 0.01 * i for i in range(300)]))
        rt = (best[1] * r, best[1] * t)
    if rt is None: return None
    m1 = warp.measures(W, T, cx, cy, *rt); return row['ratio_unc'] / (curv(m1, how) / curv(m0, how))
def summary(vals, rows):
    v = [x for x in vals if x is not None]; by = {}
    for x, row in zip(vals, rows):
        if x is not None: by.setdefault(row['board'], []).append(x)
    bm = [statistics.median(b) for b in by.values()]
    return 'pieces %2d  median %.2f  mean %.2f  above 1: %2d | boards counted once: median of their medians %.2f, from %.2f to %.2f' % (len(v), statistics.median(v), statistics.mean(v), sum(1 for x in v if x > 1), statistics.median(bm), min(bm), max(bm))
print('The after-look as published: moisture 6.5, both figures scaled, mean of curvatures')
print('   ' + summary([left(r, 6.5, 'both', 'mean of curvatures') for r in F], F))
print('Other choices, one at a time:')
for mc in (6.0, 7.0, 'own'): print('  moisture %-4s : %s' % (mc, summary([left(r, mc, 'both', 'mean of curvatures') for r in F], F)))
for sc in ('tangential only', 'least squares'): print('  scaled: %-15s : %s' % (sc, summary([left(r, 6.5, sc, 'mean of curvatures') for r in F], F)))
for how in ('one over mean radius', 'hollow of bark face'): print('  curvature: %-20s : %s' % (how, summary([left(r, 6.5, 'both', how) for r in F], F)))
print('With one board left out (as published otherwise):')
for b in sorted({r['board'] for r in F}):
    rows = [r for r in F if r['board'] != b]; print('  without %s : %s' % (b, summary([left(r, 6.5, 'both', 'mean of curvatures') for r in rows], rows)))
cen = [r for r in F if abs(geom(r)[0]) / (r['W'] / 2) < 0.5]
print('Only the %d pieces whose tree centre lay under the middle half of the board:' % len(cen)); print('   ' + summary([left(r, 6.5, 'both', 'mean of curvatures') for r in cen], cen))
allv = []
for mc in (6.0, 6.5, 7.0, 'own'):
    for sc in ('both', 'tangential only', 'least squares'):
        for how in ('mean of curvatures', 'one over mean radius', 'hollow of bark face'):
            v = [x for x in (left(r, mc, sc, how) for r in F) if x is not None]; allv.append((statistics.median(v), mc, sc, how, len(v)))
allv.sort(); print('ALL %d combinations of the three choices: the median left-over runs from %.2f (%s, %s, %s; %d pieces) to %.2f (%s, %s, %s; %d pieces); the middle one is %.2f'
                   % (len(allv), allv[0][0], allv[0][1], allv[0][2], allv[0][3], allv[0][4], allv[-1][0], allv[-1][1], allv[-1][2], allv[-1][3], allv[-1][4], statistics.median(a[0] for a in allv)))
