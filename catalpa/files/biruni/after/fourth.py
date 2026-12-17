#!/usr/bin/env python3
"""fourth.py (AFTER-LOOK 4, for the page): small figures of the place made again by the sealed program's functions.
   (1) the ground about the encyclopedia's point; (2) how far the three places called the fort lie from one another, and the ground between;
   (3) the steepest fall from each top of the hill towards the knoll; (4) the southern bearings that are not plain, from the rule's top.
   Writes after/out/fourth.out."""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/biruni/src')); sys.dont_write_bytecode = True
import horizon as hz
import numpy as np
G = hz.Tiles(); out = open(hz.HOME + 'after/out/fourth.out', 'w'); P = lambda *a: print(*a, file=out)
EN = (32.728014, 73.235893); WD = (32 + 43 / 60 + 34.1764 / 3600, 73 + 13 / 60 + 42.0334 / 3600); KN = (32.72694444444444, 73.23); T554 = (32.72111, 73.21889); T549 = (32.72056, 73.22472)
def ft(a, b):
    x, y = hz.offset(a[0], a[1], b[0], b[1]); return float(np.hypot(x, y)), float(np.degrees(np.arctan2(x, y)) % 360)
def cell(p):
    la, lo, z = G.cells_near(p[0], p[1], 20.0); x, y = hz.offset(p[0], p[1], la, lo); k = np.argmin(np.hypot(x, y)); i, j = np.unravel_index(k, z.shape)
    return float(z[i, j]), (float(la[i, j]), float(lo[i, j]))
P('AFTER-LOOK 4 (1) the ground about the encyclopedia\'s point')
la, lo, z = G.cells_near(EN[0], EN[1], 320.0); x, y = hz.offset(EN[0], EN[1], la, lo); r = np.hypot(x, y); b = np.degrees(np.arctan2(x, y)) % 360; m = r <= 300.0
i = np.argmin(np.where(m, z, np.inf)); j = np.argmax(np.where(m, z, -np.inf))
P('  at the point %.1f m; within 300 m the lowest cell %.1f m (%.0f m off, bearing %.0f), the highest %.1f m (%.0f m off, bearing %.0f)' % (float(G.height(np.array([EN[0]]), np.array([EN[1]]))[0]), z.ravel()[i], r.ravel()[i], b.ravel()[i], z.ravel()[j], r.ravel()[j], b.ravel()[j]))
for nm, (sy, sx) in (('north', (1, 0)), ('south', (-1, 0)), ('east', (0, 1)), ('west', (0, -1))):
    dy, dx = hz.cellsize(EN[0]); zs = [float(G.height(np.array([EN[0] + sy * k / 3600.0]), np.array([EN[1] + sx * k / 3600.0]))[0]) for k in range(0, 11)]
    P('  going %s by cells (%.0f m each): ' % (nm, dy if sy else dx) + ' '.join('%.0f' % v for v in zs))
P('(2) the three places called the fort')
for na, a, nb, bb in (('the encyclopedia\'s point', EN, 'Wikidata\'s point', WD), ('the encyclopedia\'s point', EN, 'the knoll\'s top', KN), ('Wikidata\'s point', WD, 'the knoll\'s top', KN)):
    d, br = ft(a, bb); g, L = hz.lowest_between(G, a, bb)
    P('  from %s to %s: %.0f m on bearing %.0f; the lowest ground on the straight line %.1f m' % (na, nb, d, br, g))
P('  the model at Wikidata\'s point %.1f m; at the knoll\'s top %.1f m' % (float(G.height(np.array([WD[0]]), np.array([WD[1]]))[0]), cell(KN)[0]))
P('(3) the fall from each top of the hill along the straight line towards the knoll\'s top, every 10 m')
for nm, t in (('the top of 554.2 m', T554), ('the top of 549.0 m', T549)):
    h, c = cell(t); d, br = ft(c, KN); s = np.arange(0.0, d + 0.1, 10.0); zz = G.height(c[0] + (KN[0] - c[0]) * s / d, c[1] + (KN[1] - c[1]) * s / d)
    f60 = zz[:-6] - zz[6:]; k = int(np.argmax(f60)); f200 = zz[:-20] - zz[20:]; k2 = int(np.argmax(f200))
    P('  %s: %.0f m from the knoll; the greatest fall in 60 m is %.1f m (from %.0f to %.0f m along the line); in 200 m %.1f m (from %.0f m); in the first 300 m from the top %.1f m; the lowest ground on the line %.1f m at %.0f m' % (nm, d, f60[k], s[k], s[k] + 60, f200[k2], s[k2], zz[0] - zz[30], float(zz.min()), s[int(np.argmin(zz))]))
P('(4) the southern bearings whose horizon is not the plain, from the top of 554.2 m (k = +0.13)')
h, c = cell(T554); rows = hz.horizon(G, c[0], c[1], h + hz.EYE, bearings=hz.SOUTH); bad = [r for r in rows if not (r['far'] > 30000.0 and r['ground'] < 260.0)]
P('  %d of %d bearings, from %.2f to %.2f degrees; their horizon %.1f to %.1f km off, on ground of %.0f to %.0f m; its dip %.2f to %.2f minutes' % (len(bad), len(rows), min(r['az'] for r in bad), max(r['az'] for r in bad), min(r['far'] for r in bad) / 1000, max(r['far'] for r in bad) / 1000, min(r['ground'] for r in bad), max(r['ground'] for r in bad), min(r[hz.kk(0.13)] for r in bad), max(r[hz.kk(0.13)] for r in bad)))
good = [r for r in rows if r['far'] > 30000.0 and r['ground'] < 260.0]
P('  the plain bearings: %d; their horizon %.1f to %.1f km off' % (len(good), min(r['far'] for r in good) / 1000, max(r['far'] for r in good) / 1000))
out.close(); print(open(hz.HOME + 'after/out/fourth.out').read())
