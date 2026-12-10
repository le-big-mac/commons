"""radar_look.py FRAME.png NAME -- how near a bee's radar track comes to each flower, on the last frame of one of the paper's videos of radar tracks
(Lihoreau and others 2012, Videos S2 to S13; an untrusted picture file: its pixels are read, nothing is run).  The frame shows the field from above:
a black ring round each flower with its number inside, a ring at the nest box, and the track as a thin blue line.  The rings' places are given
by eye (SEEDS, for the videos' frame of 993 by 570) and set right by the program: the middle of the dark pixels within 27 pixels, twice.  The
picture is not drawn to one scale, so one scale across and one up are fitted to the pentagon's five sides of 50 m.  Prints, for each ring, the least distance from its middle to a pixel of the track,
and whether the track enters the ring.  Lines beginning FIG are read by make-numbers.py."""
import math, sys
from PIL import Image
import numpy as np
SEEDS = {'1': (543, 347), '2': (464, 303), '3': (493, 236), '4': (585, 234), '5': (616, 303), 'nest': (630, 377)}
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); name = sys.argv[2]; assert a.shape[:2] == (570, 993), a.shape
dark = (a.max(axis=2) < 90); blue = (a[:, :, 2] > 150) & (a[:, :, 0] < 90) & (a[:, :, 1] < 90); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
C = {}; R = {}
for k, (cx, cy) in SEEDS.items():
    for _ in range(2):
        m = dark & ((xx - cx) ** 2 + (yy - cy) ** 2 <= 27 ** 2); assert m.sum() > 150, (k, m.sum()); cx, cy = xx[m].mean(), yy[m].mean()
    C[k] = (cx, cy); d = np.sqrt((xx[m] - cx) ** 2 + (yy[m] - cy) ** 2); R[k] = float(np.percentile(d, 90))          # the ring's outer edge, about
    assert math.hypot(cx - SEEDS[k][0], cy - SEEDS[k][1]) < 6, (k, cx, cy)
pairs = (('1', '2'), ('2', '3'), ('3', '4'), ('4', '5'), ('5', '1')); dxy = [(C[p][0] - C[q][0], C[p][1] - C[q][1]) for p, q in pairs]; sides = [math.hypot(dx, dy) for dx, dy in dxy]
# the picture is not drawn to one scale (a level side of the pentagon is longer on it than a steep one): one scale across and one scale up, fitted so
# that the five sides come as near 50 m as they can
best = min(((sum((math.hypot(sx * dx, sy * dy) - 50) ** 2 for dx, dy in dxy), sx, sy) for sx in [0.40 + 0.002 * i for i in range(250)] for sy in [0.40 + 0.002 * i for i in range(250)]))
err, sx, sy = best; fitted = [math.hypot(sx * dx, sy * dy) for dx, dy in dxy]; assert all(abs(f - 50) < 4 for f in fitted), fitted
print('%s: the five sides of the pentagon on the picture: %s pixels; with %.2f m a pixel across and %.2f m a pixel up they are %s m (in the field: 50 m each)' % (name, ', '.join('%.0f' % x for x in sides), sx, sy, ', '.join('%.0f' % f for f in fitted)))
print('FIG %s_side_fit_worst_m %.0f' % (name, max(abs(f - 50) for f in fitted)))
mid = (sum(C[k][0] for k in '12345') / 5, sum(C[k][1] for k in '12345') / 5); field = blue & ((xx - mid[0]) ** 2 + (yy - mid[1]) ** 2 <= 160 ** 2); n = int(field.sum()); assert n > 300, n
print('%s: pixels of the track within 160 pixels of the pentagon\'s middle: %d' % (name, n)); print('FIG %s_track_pixels %d' % (name, n))
for k in ('nest', '1', '2', '3', '4', '5'):
    dpx = np.sqrt((xx[field] - C[k][0]) ** 2 + (yy[field] - C[k][1]) ** 2); i = int(dpx.argmin()); d = float(dpx[i]); inside = d <= R[k]
    dm = float(np.sqrt((sx * (xx[field] - C[k][0])) ** 2 + (sy * (yy[field] - C[k][1])) ** 2).min())
    print('%s: nearest the track comes to the middle of %s: %.0f pixels, %.0f m; %s (the ring\'s outer edge: %.0f pixels)' % (name, 'the nest\'s ring' if k == 'nest' else 'flower %s\'s ring' % k, d, dm, 'inside the ring' if inside else 'outside the ring', R[k]))
    print('FIG %s_nearest_m_%s %.0f' % (name, k, dm)); print('FIG %s_inside_%s %s' % (name, k, 'yes' if inside else 'no'))
