#!/usr/bin/env python3
"""The two pictures of the Schehallien page. Figures from ~/schehallien/out/real.json and the typed data only.
  sch-rings.png   Hutton's division of the ground about one observatory: 20 rings, 12 sectors to the quarter
  sch-parts.png   what each of the thirteen wrong figures adds to or takes from his sum of 158.611
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

H = os.path.expanduser; R = H('~/schehallien/'); P = H('~/schehallienpage/')
os.environ['SCH_DATA'] = R + 'data-mended/'          # the data with the one figure mended after the run (data-mended/MENDED.txt)
sys.path.insert(0, R + 'src'); import replay as RP
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8, 'axes.edgecolor': INK2, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
J = json.load(open(R + 'out-mended/rehearse.json')); OUT = []


def rings():
    fig, ax = plt.subplots(figsize=(4.0, 4.0), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    # angles from the meridian whose sines go up by twelfths
    ang = [math.degrees(math.asin(j / 12.0)) for j in range(13)]
    # the row of table 14 (below P, north-east quarter), ring 8: orange
    for k in range(1, 21):
        for q in range(4):
            for j in range(12):
                a0, a1 = ang[j], ang[j + 1]
                # compass bearing from north, clockwise: quarter 0 NE, 1 SE, 2 SW, 3 NW; matplotlib angles are from east, anticlockwise
                if q == 0: b0, b1 = a0, a1
                elif q == 1: b0, b1 = 180 - a1, 180 - a0
                elif q == 2: b0, b1 = 180 + a0, 180 + a1
                else: b0, b1 = 360 - a1, 360 - a0
                t0, t1 = 90 - b1, 90 - b0
                hot = (q == 0 and k == 8)
                ax.add_patch(Wedge((0, 0), k, t0, t1, width=1, facecolor=ORANGE if hot else BG, edgecolor=ORANGE if hot else GRID, linewidth=0.35))
    for k in (5, 10, 15, 20):
        ax.add_patch(plt.Circle((0, 0), k, fill=False, edgecolor=INK2, linewidth=0.5))
        ax.text(0.3, -k + 0.25, '%d' % k, fontsize=6, color=INK2, ha='left', va='bottom')
    ax.plot([0, 0], [-20.6, 20.6], color=INK2, linewidth=0.6); ax.plot([-20.6, 20.6], [0, 0], color=INK2, linewidth=0.6)
    ax.plot([0], [0], 'o', color=INK, markersize=3)
    ax.text(0, 21.4, 'north', ha='center', va='bottom', fontsize=7, color=INK2)
    ax.annotate('ring 8,\nnorth-east quarter:\ntwelve pillars,\none row of a table', xy=(3.3, 6.7), xytext=(11.0, 22.6), fontsize=7, color=INK, ha='left', va='top',
                arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, relpos=(0.0, 0.3)))
    ax.set_xlim(-22, 22); ax.set_ylim(-22, 23.5); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('The ground about an observatory, cut into pillars', fontsize=9, color=INK, loc='left', pad=4)
    fig.text(0.02, 0.012, '20 rings, each 666 2/3 feet broad; 12 sectors to the quarter, narrow near the meridian', fontsize=6.5, color=INK2)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.05)
    fig.savefig(P + 'img/sch-rings.png', facecolor=BG); plt.close(fig); OUT.append('sch-rings.png: 20 rings x 48 sectors; ring 8 of the north-east quarter marked')


def parts():
    C = J['a1778']; X = C['X']; chk = C['checks']
    Pd = RP.read_print('a1778'); col = Pd['collect']['rows']
    rows = []
    for e in chk:
        if e['cls'] != 'off':
            continue
        n, k = e['table'], e['ring']; s = 1 if col[n]['sign'] == 'A' else -1; r = RP.radius(k)
        if e['stage'] == 'A':
            rows.append(('table %d, ring %d: row sum %+d ft' % (n, k, e['gap']), s * e['gap'] / r))
        elif e['stage'] == 'B':
            rs = Pd['sum'][n]['rows'][k]; right = 1000.0 * rs['S'] / r
            rows.append(('table %d, ring %d: quotient %s for %.3f' % (n, k, ('%.3f' % (rs['T'] / 1000.0)).lstrip('0') if rs['T'] < 1000 else '%.3f' % (rs['T'] / 1000.0), right / 1000.0), s * (rs['T'] - right) / 1000.0))
    assert len(rows) == 13
    tot = sum(v for _, v in rows)
    assert abs(tot - (X['parts'][0] + X['parts'][1])) < 0.003, (tot, X['parts'][:2])      # the thirteen are his arithmetic and his rows, but for rounding and the seven "a unit off"
    rows.sort(key=lambda x: x[1])
    fig, ax = plt.subplots(figsize=(4.0, 3.7), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    y = np.arange(len(rows)); v = [x[1] for x in rows]
    ax.barh(y, v, color=[ORANGE if x > 0 else BLUE for x in v], height=0.62, zorder=3)
    ax.axvline(0, color=INK2, linewidth=0.6, zorder=4)
    for i, (lab, val) in enumerate(rows):
        ax.text(max(val, 0) + 0.008, i, '%s  (%+.3f)' % (lab, val), va='center', ha='left', fontsize=6.3, color=INK)
    ax.set_yticks([]); ax.set_xlim(-0.09, 1.0); ax.set_ylim(-0.7, len(rows) - 0.3)
    ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4]); ax.tick_params(axis='x', labelsize=6.5, length=2)
    for sp in ('top', 'right', 'left'):
        ax.spines[sp].set_visible(False)
    ax.grid(axis='x', color=GRID, linewidth=0.5, zorder=0)
    ax.set_title('What each wrong figure does to his sum of 158.611', fontsize=9, color=INK, loc='left', pad=4)
    ax.set_xlabel('added to his sum (orange) or taken from it (blue); all thirteen together %+.3f' % tot, fontsize=6.8)
    fig.subplots_adjust(left=0.03, right=0.985, top=0.925, bottom=0.115)
    fig.savefig(P + 'img/sch-parts.png', facecolor=BG); plt.close(fig)
    OUT.append('sch-parts.png: thirteen bars; largest %s %+.3f; smallest %s %+.3f; together %+.4f' % (rows[-1][0], rows[-1][1], rows[0][0], rows[0][1], tot))
    json.dump(dict(rows=rows, total=tot), open(P + 'img/parts.json', 'w'), indent=1)


rings(); parts()
open(P + 'src/plots.out', 'w').write('\n'.join(OUT) + '\n'); print('\n'.join(OUT))
