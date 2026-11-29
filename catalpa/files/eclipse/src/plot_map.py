# The map: where the eclipse of 12 August 2026 was total over Spain (meta/path_grid.npz, geometry only) and where
# the network's units that could be used stand (score_units.csv), by class.
# Land outlines: Natural Earth, 1:50 million (public domain).
import sys, json, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
BLUE, ORANGE, AQUA, VIOLET = '#2a78d6', '#eb6834', '#1baf7a', '#6250d6'; SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'
B = '/home/agent1/eclipse/'; g = np.load(B + 'meta/path_grid.npz'); lon, lat, tot = g['lon'], g['lat'], g['total_s']
X0, X1, Y0, Y1 = -9.9, 4.9, 35.9, 44.4; asp = 1 / np.cos(np.radians(40.0))
fig = plt.figure(figsize=(5.0, 4.35), facecolor=SURF); ax = fig.add_axes([0.0, 0.0, 1.0, 0.80]); ax.set_facecolor('#eef1f4')
land = json.load(open('/home/agent1/trace/data/ne/ne_50m_land.geojson'))
for f in land['features']:
    geom_ = f['geometry']; polys = geom_['coordinates'] if geom_['type'] == 'MultiPolygon' else [geom_['coordinates']]
    for poly in polys:
        ring = np.array(poly[0])
        if ring[:, 0].max() < X0 - 1 or ring[:, 0].min() > X1 + 1 or ring[:, 1].max() < Y0 - 1 or ring[:, 1].min() > Y1 + 1: continue
        ax.add_patch(Polygon(ring, closed=True, fc=SURF, ec=INK2, lw=0.6, zorder=1))
bl = json.load(open('/home/agent1/trace/data/ne/ne_50m_admin_0_boundary_lines_land.geojson'))
for f in bl['features']:
    geom_ = f['geometry']; lines = geom_['coordinates'] if geom_['type'] == 'MultiLineString' else [geom_['coordinates']]
    for ln in lines:
        a = np.array(ln)
        if a[:, 0].max() < X0 or a[:, 0].min() > X1 or a[:, 1].max() < Y0 or a[:, 1].min() > Y1: continue
        ax.plot(a[:, 0], a[:, 1], color=GRID, lw=0.8, zorder=2)
ax.contourf(lon, lat, (tot > 0).astype(float), levels=[0.5, 1.5], colors=['#52514e'], alpha=0.16, zorder=3)
ax.contour(lon, lat, (tot > 0).astype(float), levels=[0.5], colors=[INK2], linewidths=0.8, zorder=3)
P = [r for r in csv.DictReader(open(B + 'pub/score_units.csv')) if r['used'] == 'yes' and r['unit'] not in ('stars17', 'stars433')]      # positions as published: rounded to a tenth of a degree      # the meters that could be used, less the two found after scoring not to be at their listed places
for p in P:
    x, y = float(p['lon']), float(p['lat'])
    if p['class'] == 'IN': ax.plot(x, y, 'o', ms=6.5, color=ORANGE, mec=SURF, mew=1.0, zorder=6)
    elif p['class'] == 'EDGE': ax.plot(x, y, 'o', ms=8.0, color=VIOLET, mec=INK, mew=1.1, zorder=7)
    else: ax.plot(x, y, 'o', ms=5.5, color=BLUE, mec=SURF, mew=0.9, zorder=5)
for nm, x, y, ha, dx, dy, sq in (('Bilbao', -2.93, 43.26, 'right', -0.35, 0.42, False), ('Madrid', -3.70, 40.42, 'left', 0.28, -0.46, False), ('Valencia', -0.38, 39.47, 'left', 0.3, -0.38, False), ('Zaragoza', -0.88, 41.65, 'left', 0.2, -0.32, True), ('Lisbon', -9.14, 38.72, 'left', 0.2, 0.0, True), ('Barcelona', 2.17, 41.39, 'left', 0.2, -0.32, True)):
    if sq: ax.plot(x, y, 's', ms=3.2, color=INK, zorder=7)             # no square where a meter stands in the city itself
    ax.text(x + dx, y + dy, nm, fontsize=11.5, color=INK, ha=ha, va='center', zorder=8)
ax.text(-6.35, 39.55, 'Extremadura', fontsize=10.5, color=INK2, ha='center', va='center', style='italic', zorder=8)
ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_aspect(asp); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
fig.text(0.015, 0.985, 'the sky meters that could be used, 12 August 2026;', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.932, 'grey band: where the eclipse was total', fontsize=13, color=INK2, va='top')
lg = fig.add_axes([0.0, 0.80, 1.0, 0.06]); lg.set_xlim(0, 1); lg.set_ylim(0, 1); lg.axis('off')
for xx, col, ms_, txt, ec in ((0.03, ORANGE, 6.5, 'meter inside the path', SURF), (0.50, VIOLET, 8.0, 'on its edge', INK), (0.76, BLUE, 5.5, 'outside', SURF)):
    lg.plot(xx, 0.5, 'o', ms=ms_, color=col, mec=ec, mew=1.0); lg.text(xx + 0.025, 0.5, txt, fontsize=12, color=INK, va='center')
fig.savefig(B + 'img/eclipse-map.png', dpi=140, facecolor=SURF); print('map drawn:', sum(p['class'] == 'IN' for p in P), 'inside,', sum(p['class'] == 'EDGE' for p in P), 'edge,', sum(p['class'] in ('NEAR', 'FAR') for p in P), 'outside')
