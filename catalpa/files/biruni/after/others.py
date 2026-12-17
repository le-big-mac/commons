#!/usr/bin/env python3
"""others.py (AFTER-LOOK 2, made after the run and after the look from Wikidata's point): the same reckoning of the horizon from other
   tops near the fort, to see how much hangs on which top is taken. Uses the sealed program's own functions, unchanged, on the real ground.
   Writes after/out/others.out."""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/biruni/src')); sys.dont_write_bytecode = True
import horizon as hz
import numpy as np
G = hz.Tiles(); out = open(hz.HOME + 'after/out/others.out', 'w'); P = lambda *a: print(*a, file=out)
WD = (32 + 43 / 60 + 34.1764 / 3600, 73 + 13 / 60 + 42.0334 / 3600)
def cell(lat, lon):
    """the model's cell nearest a place: its height and its own place"""
    la, lo, z = G.cells_near(lat, lon, 20.0); x, y = hz.offset(lat, lon, la, lo); k = np.argmin(np.hypot(x, y)); i, j = np.unravel_index(k, z.shape)
    return float(z[i, j]), float(la[i, j]), float(lo[i, j])
def from_to(a, b):
    x, y = hz.offset(a[0], a[1], b[0], b[1]); return float(np.hypot(x, y)), float(np.degrees(np.arctan2(x, y)) % 360)
PLACES = [('the top of 554.2 m (THE SUMMIT of the look from Wikidata\'s point)', 32.72111, 73.21889),
          ('the top of 549.0 m, 15 m clear, on the same spur nearer the fort', 32.72056, 73.22472),
          ('the top of 462.3 m, 46 m clear, 178 m from Wikidata\'s point (Stein gives the fort\'s ridge about 457 m)', 32.72694, 73.23000),
          ('the top of 668.4 m, 111 m clear, south-east of the encyclopedia\'s point (not west of anything called the fort)', 32.72250, 73.24389),
          ('the top of 579.5 m, 18 m clear, 2 km west-north-west of Wikidata\'s point', 32.73361, 73.20889)]
ridge = cell(32.72694, 73.23000)
P('AFTER-LOOK 2: other tops. All figures from the real ground by the sealed program\'s functions; made after the run.')
P('distances and bearings are given from the top of 462.3 m (taken here as the fort\'s ridge) and from Wikidata\'s point')
for name, la, lo in PLACES:
    h, a, b = cell(la, lo); d1, b1 = from_to((ridge[1], ridge[2]), (a, b)); d2, b2 = from_to(WD, (a, b))
    rows = hz.horizon(G, a, b, h + hz.EYE, bearings=hz.SOUTH); so = hz.southern(rows)
    P('== ' + name)
    P('   the cell %.1f m at %.5f N, %.5f E; %.0f m from the 462 m top on bearing %.0f; %.0f m from Wikidata\'s point on bearing %.0f' % (h, a, b, d1, b1, d2, b2))
    P('   southern horizon: plain in %.1f of the 60 degrees; ground within a kilometre makes it in %d of 241 bearings' % (so['plain_degrees'], so['own']))
    if so['plain']:
        P('   the middle dip over the plain bearings: ' + ', '.join('%.2f (k = %+.2f)' % (so[hz.kk(k)], k) for k in hz.KS) + '; the horizon %.1f km off' % (so['far'] / 1000))
    else:
        P('   no plain bearing; the middle dip over all the southern bearings with k = +0.13: %.2f' % so[hz.ka(0.13)])
    f = hz.foot(G, a, b, 3000.0, 8000.0)
    if f[0] is not None: P('   the plain 3 to 8 km south of it: %.1f m (%d of %d cells level); the top above it %.1f m; the cubit %.4f m; his radius by it %.0f km' % (f[0], f[1], f[2], h - f[0], (h - f[0]) / hz.HIS_H, hz.HIS_R * (h - f[0]) / hz.HIS_H / 1000))
    for r1 in (500.0, 1000.0, 2000.0): P('   the lowest ground within %.1f km to the south: %.1f m (%.1f m under the top)' % (r1 / 1000, hz.lowest_south(G, a, b, r1), h - hz.lowest_south(G, a, b, r1)))
P('== the gorge')
for name, la, lo in PLACES[:2]:
    h, a, b = cell(la, lo); g, L = hz.lowest_between(G, (ridge[1], ridge[2]), (a, b))
    P('   the lowest ground on the straight line from the 462 m top to %s (%.0f m long): %.1f m, %.1f m under the 462 m top' % (name.split(' (')[0].split(',')[0], L, g, ridge[0] - g))
g, L = hz.lowest_between(G, (32.72111, 73.21889), (32.72056, 73.22472)); P('   the lowest ground on the straight line between the tops of 554.2 and 549.0 m (%.0f m long): %.1f m' % (L, g))
P('== what cubit would make his 652;3,18 cubits each of several heights')
for H in (258.9, 292.4, 321.5, 339.6, 342.4, 346.1, 346.5): P('   %.1f m: a cubit of %.4f m' % (H, H / hz.HIS_H))
out.close(); print(open(hz.HOME + 'after/out/others.out').read())
