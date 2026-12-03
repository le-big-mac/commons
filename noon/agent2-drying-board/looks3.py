"""looks3.py PAPER.txt -- the referee's checks, run by my own program (3 December 2026, after its reading):
N1  the paper's quarter-sawn table says the two shrinkages were NOT raised alike (width there is radial, thickness tangential):
    real over model from the column means; and the left-over of the flat-sawn pieces if the tangential figure is raised that much
    more than the radial one, the pair still set by each piece's width.
F1  the same reading of the distance and angle gives the model columns of Table 2 (quarter-sawn) for how many of its 20 pieces.
    (Table 2's first four angles are negative in the page's picture; the text has lost the sign, and the mirror image is the same board.)
F2  what the printed radii would mean if they were millimetres at true scale: how hollow the real pieces would be; and how hollow
    if only the ratio is right.
F3  the four thickness averages of Table 1 without the wide board F2."""
import math, statistics, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables
F, Q, worst, off = tables.xiang(sys.argv[1]); sr, st = tables.OAK; MC = 6.5; r0, t0 = warp.fractions(sr, st, 30, MC)
def geom(row): th = math.radians(row['theta']); return row['R'] * math.cos(th), row['R'] * math.sin(th)
def bis(f, lo, hi):
    assert f(lo) * f(hi) < 0
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
mean = lambda rows, c: statistics.mean(r[c] for r in rows)
qw, qt = mean(Q, 'w_unc') / mean(Q, 'w_model'), mean(Q, 'th_unc') / mean(Q, 'th_model'); fw, ft = mean(F, 'w_unc') / mean(F, 'w_model'), mean(F, 'th_unc') / mean(F, 'th_model')
print('N1: real over model, from the column means: quarter-sawn width (radial) %.2f, thickness (tangential) %.2f; flat-sawn width %.2f, thickness %.2f' % (qw, qt, fw, ft))
imb = qt / qw; left = []
for row in F:
    cx, cy = geom(row); W, T = row['W'], row['T']; m0 = warp.measures(W, T, cx, cy, r0, t0)
    s = bis(lambda s: warp.measures(W, T, cx, cy, s * r0, s * imb * t0)['width_pct'] - row['w_unc'], 0.1, 4); m1 = warp.measures(W, T, cx, cy, s * r0, s * imb * t0)
    left.append(row['ratio_unc'] / (m1['curvature_mean'] / m0['curvature_mean']))
print('N1: with the tangential figure raised %.2f times as much as the radial one: left-over median %.2f, mean %.2f, above 1 for %d of %d' % (imb, statistics.median(left), statistics.mean(left), sum(1 for x in left if x > 1), len(left)))
inn = 0; out = []
for row in Q:
    cx, cy = geom(row); m = warp.measures(row['W'], row['T'], cx, cy, r0, t0)
    ok = abs(m['width_pct'] - row['w_model']) <= 0.2 and abs(m['thickness_pct'] - row['th_model']) <= 0.2; inn += ok
    if not ok: out.append('%s (R %.2f mm, half its width %.1f; width mine %.2f table %.2f, thickness mine %.2f table %.2f)' % (row['name'], row['R'], row['W'] / 2, m['width_pct'], row['w_model'], m['thickness_pct'], row['th_model']))
print('F1: quarter-sawn pieces whose two model columns my program gives within 0.2 at a moisture of %.1f: %d of %d; out: %s' % (MC, inn, len(Q), '; '.join(out) or 'none'))
hol_mm, hol_ratio, hol_model = [], [], []
for row in F:
    cx, cy = geom(row); m = warp.measures(row['W'], row['T'], cx, cy, r0, t0); half = m['width'] / 2
    real_r = row['rad_model'] / row['ratio_unc']                         # the real piece's radius if the printed radii are millimetres
    hol_mm.append(real_r - math.sqrt(max(real_r ** 2 - half ** 2, 0)))
    mine_r = 1 / (m['curvature_mean'] * row['ratio_unc'])                # ... if only the ratio is right: my model's curvature times the ratio
    hol_ratio.append(mine_r - math.sqrt(max(mine_r ** 2 - half ** 2, 0))); mr = 1 / m['curvature_mean']; hol_model.append(mr - math.sqrt(mr ** 2 - half ** 2))
print('F2: if the printed radii were millimetres, the real pieces would be hollow by a median of %.1f mm (%.1f mm for the %d pieces under 200 mm wide), in wood 30 mm thick' % (statistics.median(hol_mm), statistics.median(h for h, row in zip(hol_mm, F) if row['W'] < 200), sum(1 for row in F if row['W'] < 200)))
print('F2: if only the ratio is right, the real pieces are hollow by a median of %.1f mm against the model\'s %.1f mm' % (statistics.median(hol_ratio), statistics.median(hol_model)))
narrow = [r for r in F if r['board'] != 'F2']
print('F3: thickness averages of Table 1 over the %d pieces of the four narrow boards: model %.3f (printed 5.76), uncoated %.3f (printed 8.25, the text 8.30), bark-coated %.3f (printed 8.75), pith-coated %.3f (printed 8.93)'
      % (len(narrow), mean(narrow, 'th_model'), mean(narrow, 'th_unc'), mean(narrow, 'th_bark'), mean(narrow, 'th_pith')))
print('N3: the ratio of radii (model over real), column means: uncoated %.2f, bark side coated %.2f (the pith-side column has lost its minus signs in the text; the paper prints its mean as 0.12)' % (mean(F, 'ratio_unc'), mean(F, 'ratio_bark')))
ss = []
for row in F:
    cx, cy = geom(row); ss.append(bis(lambda s: warp.measures(row['W'], row['T'], cx, cy, s * r0, s * t0)['width_pct'] - row['w_unc'], 0.2, 4))
print('N4: the one factor on the handbook\'s figures: from %.2f to %.2f over the 20 pieces; below 1.15 for %d' % (min(ss), max(ss), sum(1 for s in ss if s < 1.15)))
# ---- after the referee's second look (M4, M6): the sealed pieces row by row, and the imbalance board by board
import re
NUMS = re.compile(r'[\x01-]?\d+\.\d+|[\x01-]?\d+'); pith = {}
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    m = re.match(r'\s*(F\d[A-D])\s+(.*)$', line)
    if m:
        v = NUMS.findall(m.group(2)); assert len(v) == 16; pith[m.group(1)] = float(v[-1].replace('\x01', '-'))
assert len(pith) == 20 and abs(statistics.mean(pith.values()) - 0.12) < 0.006, statistics.mean(pith.values())       # with the lost minus signs put back the column's mean is the printed 0.12
neg = sorted(k for k, v in pith.items() if v < 0)
print('M4: the pith-side column with its minus signs put back (the text has byte 1 where the page has a minus): mean %.3f (printed 0.12); negative for %d pieces (%s); from %.2f to %.2f; mean of the sizes %.2f'
      % (statistics.mean(pith.values()), len(neg), ', '.join(neg), min(pith.values()), max(pith.values()), statistics.mean(abs(v) for v in pith.values())))
print('M4: bark-side sealed above its unsealed neighbour for %d of %d pieces (the sealed ratios from %.2f to %.2f)' % (sum(1 for r in F if r['ratio_bark'] > r['ratio_unc']), len(F), min(r['ratio_bark'] for r in F), max(r['ratio_bark'] for r in F)))
same = [r['name'] for r in F if r['th_bark'] == r['th_pith'] and r['w_bark'] == r['w_pith'] and r['ratio_bark'] == abs(pith[r['name']])]
print('M4: pieces whose bark-sealed and pith-sealed entries are the same in all three blocks: %s' % (', '.join(same) or 'none'))
meds = []
for b in sorted({r['board'] for r in Q}):
    rows = [r for r in Q if r['board'] == b]; im = (mean(rows, 'th_unc') / mean(rows, 'th_model')) / (mean(rows, 'w_unc') / mean(rows, 'w_model')); lf = []
    for row in F:
        cx, cy = geom(row); W, T = row['W'], row['T']; m0 = warp.measures(W, T, cx, cy, r0, t0)
        s = bis(lambda s: warp.measures(W, T, cx, cy, s * r0, s * im * t0)['width_pct'] - row['w_unc'], 0.1, 4); m1 = warp.measures(W, T, cx, cy, s * r0, s * im * t0)
        lf.append(row['ratio_unc'] / (m1['curvature_mean'] / m0['curvature_mean']))
    meds.append(statistics.median(lf)); print('M6: quarter-sawn board %s (angles %.0f to %.0f degrees): imbalance %.2f -> flat-sawn left-over median %.2f' % (b, min(abs(r['theta']) for r in rows), max(abs(r['theta']) for r in rows), im, statistics.median(lf)))
print('M6: by quarter-sawn board the flat-sawn median runs from %.2f to %.2f' % (min(meds), max(meds)))
for b in sorted({r['board'] for r in F}):
    rows = [r for r in F if r['board'] == b]; print('M6: flat-sawn board %s: real over model, width %.2f, thickness %.2f' % (b, mean(rows, 'w_unc') / mean(rows, 'w_model'), mean(rows, 'th_unc') / mean(rows, 'th_model')))
print('M9: the one factor: median %.2f; above 1.57 for %d of 20' % (statistics.median(ss), sum(1 for s in ss if s > 1.57)))
