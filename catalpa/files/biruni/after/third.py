#!/usr/bin/env python3
"""third.py (AFTER-LOOK 3, after my checker's report 85): its figures made again by the sealed program's own functions.
   (1) what air (which k) makes the plain's horizon dip 34 and 35 minutes from each top; the whole range of this top's dip
   (2) the cubit by each standpoint, for both tops of the hill
   (3) the knoll: its pass, the ground north, east and south of it (Stein's marks)
   (4) his cosine; (5) the method with the eye's height above the plain where the horizon is
   Writes after/out/third.out."""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/biruni/src')); sys.dont_write_bytecode = True
import horizon as hz
import numpy as np
G = hz.Tiles(); out = open(hz.HOME + 'after/out/third.out', 'w'); P = lambda *a: print(*a, file=out)
FINE = tuple(round(-0.30 + 0.01 * i, 2) for i in range(71)); assert 0.13 in FINE
hz.KS = FINE
def cell(lat, lon):
    la, lo, z = G.cells_near(lat, lon, 20.0); x, y = hz.offset(lat, lon, la, lo); k = np.argmin(np.hypot(x, y)); i, j = np.unravel_index(k, z.shape)
    return float(z[i, j]), float(la[i, j]), float(lo[i, j])
TOPS = [('the top of 554.2 m (the rule\'s)', 32.72111, 73.21889), ('the top of 549.0 m (the hill\'s end nearer the fort)', 32.72056, 73.22472), ('the knoll of 462.3 m', 32.72694, 73.23000),
        ('the top of 668.4 m to the south-east', 32.72250, 73.24389), ('the top of 579.5 m, 2 km west-north-west', 32.73361, 73.20889)]
P('AFTER-LOOK 3 (1): which k makes the middle dip of the plain bearings 34 and 35 minutes (k tried from -0.30 to +0.40 by hundredths, read between)')
store = {}
for name, la, lo in TOPS:
    h, a, b = cell(la, lo); so = hz.southern(hz.horizon(G, a, b, h + hz.EYE, bearings=hz.SOUTH)); d = np.array([so[hz.kk(k)] for k in FINE]); ks = np.array(FINE)
    def at(v):
        if not (d.min() <= v <= d.max()): return None
        return float(np.interp(v, d[::-1], ks[::-1]))
    store[name] = (h, a, b, so)
    f = lambda v: 'none in the range' if at(v) is None else '%+.3f' % at(v)
    P('  %s: plain in %.1f of 60 degrees; 34 minutes at k = %s; 35 at k = %s; the dip at k = -0.03: %.2f, +0.38: %.2f, +0.13: %.2f, +0.07: %.2f' % (name, so['plain_degrees'], f(34.0), f(35.0), so[hz.kk(-0.03)], so[hz.kk(0.38)], so[hz.kk(0.13)], so[hz.kk(0.07)]))
P('(2) the cubit by standpoint (the top\'s height above each, over 652.055)')
for name, la, lo in TOPS[:2]:
    h, a, b, so = store[name]; line = []
    for w in ((3000.0, 8000.0), (2000.0, 4000.0), (5000.0, 10000.0)):
        f = hz.foot(G, a, b, *w); line.append('plain %d-%d km %.1f m: %.4f' % (w[0] / 1000, w[1] / 1000, h - f[0], (h - f[0]) / hz.HIS_H))
    for r1 in (2000.0, 1000.0, 500.0):
        lw = hz.lowest_south(G, a, b, r1); line.append('lowest within %.1f km %.1f m: %.4f' % (r1 / 1000, h - lw, (h - lw) / hz.HIS_H))
    P('  %s: ' % name + '; '.join(line))
P('(3) the knoll')
h, a, b = cell(32.72694, 73.23000); dy, dx = hz.cellsize(a)
P('  the cell %.1f m at %.5f N, %.5f E' % (h, a, b))
for nm, (sy, sx) in (('north', (1, 0)), ('south', (-1, 0)), ('east', (0, 1)), ('west', (0, -1))):
    zs = [float(G.height(np.array([a + sy * i / 3600.0]), np.array([b + sx * i / 3600.0]))[0]) for i in range(0, 13)]
    P('  going %s by cells (%.0f m each): ' % (nm, dy if sy else dx) + ' '.join('%.0f' % v for v in zs))
P('(4) his cosine: the cosine of 34 minutes is %s in sixtieths; his first account has 59;59,49, his second (by Baloch) 59;59,49,2' % (lambda c: '%d;%d,%d,%d' % (int(c), int(c * 60 % 60), int(c * 3600 % 60), round(c * 216000 % 60)))(60 * math.cos(math.radians(34 / 60))))
c = math.cos(math.radians(34 / 60)); P('   the defect: true %.6f of a sixtieth-part (0;0,10,34); 0;0,11 is %.1f in 100 over it; 0;0,10,57,32 is %.1f in 100 over it' % ((1 - c) * 60 * 3600, ((11 / 3600) / ((1 - c) * 60) - 1) * 100, ((10 / 3600 + 57 / 216000 + 32 / 12960000) / ((1 - c) * 60) - 1) * 100))
P('(5) the method on the rule\'s top with the eye\'s height above the plain where the horizon is')
h, a, b, so = store[TOPS[0][0]]; rows = hz.horizon(G, a, b, h + hz.EYE, bearings=hz.SOUTH); ph = hz.plain_at_horizon(G, a, b, rows, so['far']); f0 = hz.foot(G, a, b, 3000.0, 8000.0)[0]; M = hz.radii(a)[0]
for k in (0.0, 0.13):
    th = math.radians(so[hz.kk(k)] / 60); P('  k = %+.2f: with the eye above the foot (%.1f m) %.0f km; with the eye above the plain at the horizon (%.1f m) %.0f km; a level globe through such air %.0f km' % (k, h + hz.EYE - f0, (h + hz.EYE - f0) * math.cos(th) / (1 - math.cos(th)) / 1000, h + hz.EYE - ph, (h + hz.EYE - ph) * math.cos(th) / (1 - math.cos(th)) / 1000, M / 1000 / (1 - k)))
out.close(); print(open(hz.HOME + 'after/out/third.out').read())
