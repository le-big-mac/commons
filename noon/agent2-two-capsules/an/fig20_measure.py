"""fig20_measure.py PAGE.png : Chapman's figure 20(a) (NACA TN 4276, the scan's page 88: the greatest deceleration of bodies without lift
against the angle at which they enter, from the speed of a circular orbit, in his even air), measured on a picture of the page (pdftoppm,
200 dots to the inch) by this program.  The ruled lines are faint in this scan and are found at a paler level than the curve.  It finds the frame's ruled lines (0 to 6 degrees across, 0 to 18 g upward), then FOLLOWS the
solid curve from its flat left end: in each column of the picture that is not a ruled line it takes the dark run (two pixels or more, and not
a ruled line) nearest to where the curve stood in the column before.  It starts at the only thick run between 7.5 and 9.5 g a quarter of a degree
in (the report's text puts the curve at 8.3 g there).  Printed with "CURVE" for the look that flies the same angles."""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L'), float); dark = im < 110; ink = im < 130; grey = im < 190; H, W = dark.shape
def groups(idx):
    g = []
    for i in idx:
        if g and i - g[-1][-1] <= 4: g[-1].append(i)
        else: g.append([i])
    return [sum(x) / float(len(x)) for x in g]
m = 60; ys = groups(np.where(grey[:, m:W - m].sum(1) > 0.25 * (W - 2 * m))[0]); xs = groups(np.where(grey[m:H - m, :].sum(0) > 0.25 * (H - 2 * m))[0]); xs = [x for x in xs if m < x < W - m]; ys = [y for y in ys if m < y < H - m]
top, bot, left, right = int(min(ys)), int(max(ys)), int(min(xs)), int(max(xs))
ys = [y for y in groups(np.where(grey[:, left:right].sum(1) > 0.33 * (right - left))[0]) if top - 5 <= y <= bot + 5]; xs = [x for x in groups(np.where(grey[top:bot, :].sum(0) > 0.33 * (bot - top))[0]) if left - 5 <= x <= right + 5]
print('ruled lines across (y): ' + ' '.join('%.1f' % y for y in ys)); print('ruled lines upright (x): ' + ' '.join('%.1f' % x for x in xs))
# the frame: 0 g at the lowest line across, 0 degrees at the first upright line, 6 degrees at the last; a line across for every g (not all are
# found: some are too faint or broken by the drawing), an upright one for every half degree.  The step of a g is fitted to the lines found.
y0, x0, x6 = ys[-1], xs[0], xs[-1]; pd = (x6 - x0) / 6.0; d = np.diff(ys); small = d[d < 1.5 * np.min(d)]; pg = float(np.median(small))
k = [round((y0 - y) / pg) for y in ys]; pg = float(np.sum([(y0 - y) * n for y, n in zip(ys, k)]) / np.sum([n * n for n in k])); y18 = y0 - 18 * pg
on = lambda v, a, st: abs((v - a) / st - round((v - a) / st)) < 0.08
assert all(on(y, y0, pg) for y in ys) and all(on(x, x0, pd / 2) for x in xs) and len(ys) >= 9 and len(xs) >= 7, ([round((y0 - y) / pg, 2) for y in ys], [round((x - x0) / pd, 2) for x in xs])
print('FRAME 0 g at y %.1f, a g is %.2f pixels (so 18 g at y %.1f); 0 degrees at x %.1f, 6 at x %.1f (%.2f pixels a degree); lines found: %d across at g = %s; %d upright at degrees = %s' % (y0, pg, y18, x0, x6, pd, len(ys), ' '.join(str(round((y0 - y) / pg)) for y in ys), len(xs), ' '.join('%.1f' % ((x - x0) / pd) for x in xs)))
G = lambda y: (y0 - y) / pg; XD = lambda x: (x - x0) / pd
def runs(col):
    out = []; r = None
    for y in range(int(y18) + 3, int(y0) - 3):
        if ink[y, col]:
            r = [y, y] if r is None else [r[0], y]
        elif r is not None: out.append(r); r = None
    if r is not None: out.append(r)
    # (a run of one or two pixels on a ruled line across is that line, not the curve)
    return [(a, b) for a, b in out if b - a + 1 >= 3 or (b - a + 1 == 2 and not on(0.5 * (a + b), y0, pg / 1.0) )]
ruled = set(int(round(x0 + n * pd / 2)) + d for n in range(13) for d in (-3, -2, -1, 0, 1, 2, 3))
c0 = int(round(x0 + 0.25 * pd)); start = [r for r in runs(c0) if 7.5 <= G(0.5 * (r[0] + r[1])) <= 9.5]; assert len(start) == 1, start
y = 0.5 * (start[0][0] + start[0][1]); trace = {}; lost = 0; last = c0
for col in range(c0, int(x6) - 4):
    if col in ruled: continue
    # where the curve should stand in this column: the last place, carried on by its slope over the last columns found (it runs
    # through a band of hatching and past a label, where columns are lost)
    ks = sorted(trace)[-25:]; slope = (trace[ks[-1]] - trace[ks[0]]) / float(ks[-1] - ks[0]) if len(ks) >= 8 else 0.0; want = y + slope * (col - last)
    cand = [(abs(0.5 * (a + b) - want), 0.5 * (a + b), b - a + 1) for a, b in runs(col)]; cand = [c for c in cand if c[0] <= 5 + 0.15 * (col - last)]
    if not cand: lost += 1; continue
    d, y, th = min(cand); trace[col] = y; last = col
print('the curve followed through %d columns from %.2f to %.2f degrees; columns without it: %d' % (len(trace), XD(min(trace)), XD(max(trace)), lost))
for deg in (0.25, 0.75, 1.25, 1.5, 1.75, 2.25, 2.5, 2.75, 3.25, 3.5, 3.75, 4.25, 4.5, 4.75, 5.25, 5.5):
    c = x0 + deg * pd; near = [(abs(k - c), k) for k in trace if abs(k - c) <= 6]
    if deg * 2 == int(deg * 2):
        # at a ruled line the curve is read on both sides of it and the middle taken
        lft = [trace[k] for k in trace if -12 <= k - c < -3]; rgt = [trace[k] for k in trace if 3 < k - c <= 12]
        if lft and rgt: print('CURVE %.2f %.3f   (the middle of what stands a little to the left, %.3f g, and to the right, %.3f g, of the ruled line)' % (deg, G(0.5 * (np.mean(lft) + np.mean(rgt))), G(np.mean(lft)), G(np.mean(rgt))))
    elif near: k = min(near)[1]; print('CURVE %.2f %.3f' % (deg, G(trace[k])))
