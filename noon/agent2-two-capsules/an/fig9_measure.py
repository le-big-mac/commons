"""fig9_measure.py PAGE.png : Chapman's figure 9 (NACA TN 4276, the scan's page 77), measured on a picture of the page (pdftoppm, 200 dots
to the inch) by this program, not by eye.  It finds the frame's grid (the long ruled lines: twelve steps of 1 g upward, five decades of
W/CDA across, from 0.01 to 1000 lb/ft^2) and the round black marks (the machine's points and the one in the key), and prints each mark's
place on the two scales.  Printed with "MARK" for make-numbers.py and the look that flies the same bodies."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
im = np.asarray(Image.open(sys.argv[1]).convert('L'), float); dark = im < 110; grey = im < 150; H, W = dark.shape
# ruled lines: rows and columns of the page's inside (its edges left out) in which much dark stands; a first pass finds the frame, a second
# counts the dark inside the frame only
def groups(idx):
    g = []
    for i in idx:
        if g and i - g[-1][-1] <= 4: g[-1].append(i)
        else: g.append([i])
    return [sum(x) / float(len(x)) for x in g]
m = 60; ys = groups(np.where(grey[:, m:W - m].sum(1) > 0.3 * (W - 2 * m))[0]); xs = groups(np.where(grey[m:H - m, :].sum(0) > 0.3 * (H - 2 * m))[0]); xs = [x for x in xs if m < x < W - m]; ys = [y for y in ys if m < y < H - m]
top, bot, left, right = int(min(ys)), int(max(ys)), int(min(xs)), int(max(xs))
ys = groups(np.where(grey[:, left:right].sum(1) > 0.4 * (right - left))[0]); xs = groups(np.where(grey[top:bot, :].sum(0) > 0.4 * (bot - top))[0]); ys = [y for y in ys if top - 5 <= y <= bot + 5]; xs = [x for x in xs if left - 5 <= x <= right + 5]
print('ruled lines across (y, pixels): ' + ' '.join('%.1f' % y for y in ys)); print('ruled lines upright (x, pixels): ' + ' '.join('%.1f' % x for x in xs))
dy = np.diff(ys); dx = np.diff(xs); print('steps upward: %s; across the page: %s' % (' '.join('%.1f' % v for v in dy), ' '.join('%.1f' % v for v in dx)))
# the frame: 12 g at the top line, 0 at the bottom one; 0.01 lb/ft^2 at the left line, 1000 at the right one; the lines between must stand at even steps
y12, y0 = ys[0], ys[-1]; x0, x5 = xs[0], xs[-1]; step_y = (y0 - y12) / 12.0; step_x = (x5 - x0) / 10.0
on = lambda v, a, st: abs((v - a) / st - round((v - a) / st)) < 0.06
off_y = [y for y in ys if not on(y, y12, step_y)]; off_x = [x for x in xs if not on(x, x0, step_x)]; ny = sum(1 for y in ys if on(y, y12, step_y)); nx = sum(1 for x in xs if on(x, x0, step_x))
assert ny >= 9 and nx >= 8 and len(off_x) == 0 and len(off_y) <= 2, (ny, nx, off_y, off_x)
for y in off_y: print('LINE a line across that is not of the grid: y %.1f, which is %.3f g (above 4 g: the dashed line, the rule with one number for the whole air; below: a line of the key)' % (y, 12.0 * (y0 - y) / (y0 - y12)))
print('FRAME 12 g at y %.1f, 0 g at y %.1f (%.2f pixels a g); 0.01 lb/ft^2 at x %.1f, 1000 at x %.1f (%.2f pixels a decade); %d lines across found, %d upright' % (y12, y0, step_y, x0, x5, 2 * step_x, len(ys), len(xs)))
# round marks: what is left of the dark after thin things are worn away
core = ndimage.binary_opening(dark, structure=np.ones((9, 9), bool)); lab, n = ndimage.label(core); marks = []
for k in range(1, n + 1):
    yy, xx = np.where(lab == k); a = len(yy); h = yy.max() - yy.min() + 1; w = xx.max() - xx.min() + 1
    if 120 < a < 1200 and 0.75 < h / w < 1.33 and a > 0.6 * h * w: marks.append((xx.mean(), yy.mean(), a, w, h))
marks.sort()
for x, y, a, w, h in marks:
    g = 12.0 * (y0 - y) / (y0 - y12); lw = -2.0 + 5.0 * (x - x0) / (x5 - x0); inside = x0 - 2 <= x <= x5 + 2 and y12 - 2 <= y <= y0 + 2
    print('MARK x %.1f y %.1f (%d dark pixels, %d by %d): W/CDA 10^%.3f = %.4f lb/ft^2 = %.4f kg/m^2; %.3f g%s' % (x, y, a, w, h, lw, 10 ** lw, 10 ** lw * 4.88243, g, '' if inside else '  (outside the frame)'))
