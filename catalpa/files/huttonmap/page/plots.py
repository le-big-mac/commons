#!/usr/bin/env python3
"""The picture of the page (made after the run): Hutton's patches about each observatory, each coloured by his height less the model's
(feet), from after/where.json (the fitted places of the sealed run). North up; the rings and sectors are his."""
import os, json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Patch
H = os.path.expanduser('~/huttonmap/')
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
# a diverging scale: blue (his lower than the ground) to red (his higher), a neutral grey between; four steps an arm
EDGES = [-1e9, -200, -100, -50, -25, 25, 50, 100, 200, 1e9]
COLS = ['#1c5cab', '#2a78d6', '#7fb0e8', '#c4daf3', '#d6d5cf', '#f6c9c8', '#ee8f8e', '#e34948', '#b52a2a']
LAB = ['over 200 lower', '100 to 200 lower', '50 to 100 lower', '25 to 50 lower', 'within 25 feet', '25 to 50 higher', '50 to 100 higher', '100 to 200 higher', 'over 200 higher']
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK})
R = json.load(open(H + 'after/where.json')); QUADS = ('NW', 'NE', 'SW', 'SE'); ang = [math.degrees(math.asin(j / 12.0)) for j in range(13)]
fig, axes = plt.subplots(2, 1, figsize=(4.0, 9.1), dpi=200); fig.patch.set_facecolor(BG); counts = {}
for ax, o, name in zip(axes, 'OP', ('The southern observatory', 'The northern observatory')):
    ax.set_facecolor(BG); n = [0] * 9; blank = 0
    for qi, q in enumerate(QUADS):
        d = np.array([np.nan if v is None else v for v in R[o]['d'][qi]], float).reshape(20, 12)
        for k in range(20):
            for j in range(12):
                a0, a1 = ang[j], ang[j + 1]
                if q == 'NE': b0, b1 = a0, a1
                elif q == 'SE': b0, b1 = 180 - a1, 180 - a0
                elif q == 'SW': b0, b1 = 180 + a0, 180 + a1
                else: b0, b1 = 360 - a1, 360 - a0
                v = d[k, j]
                if np.isnan(v):
                    blank += 1; ax.add_patch(Wedge((0, 0), k + 1, 90 - b1, 90 - b0, width=1, facecolor='#ffffff', edgecolor='#b9b8b2', linewidth=0.25)); continue
                c = [i for i in range(9) if EDGES[i] <= v < EDGES[i + 1]][0]; n[c] += 1
                ax.add_patch(Wedge((0, 0), k + 1, 90 - b1, 90 - b0, width=1, facecolor=COLS[c], edgecolor=BG, linewidth=0.15))
    for k in (10, 20):
        ax.add_patch(plt.Circle((0, 0), k, fill=False, edgecolor=INK2, linewidth=0.5))
    ax.text(0, 20.9, 'north', ha='center', va='bottom', fontsize=9.5, color=INK); ax.plot([0], [0], 'o', color=INK, markersize=2.8)
    ax.annotate('2 km', xy=(10 * 0.7071, -10 * 0.7071), xytext=(16.2, -19.2), fontsize=8.5, color=INK, ha='left', va='top', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.5)); ax.text(15.2, -15.6, '4 km', fontsize=8.5, color=INK, ha='left', va='top')
    other = (0.4215, 6.575) if o == 'O' else (-0.4215, -6.575)        # the other observatory, in rings: 86 m east and 1,336 m north of the southern one
    ax.plot([other[0]], [other[1]], 'o', markerfacecolor='none', markeredgecolor=INK, markersize=5.5, markeredgewidth=0.9)
    ax.set_xlim(-21, 21); ax.set_ylim(-21.5, 23); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(name, fontsize=10.5, color=INK, loc='left', pad=2)
    counts[o] = dict(n=n, blank=blank)
order = [0, 1, 2, 3, 4, 8, 7, 6, 5]
fig.legend(handles=[Patch(facecolor=COLS[i], edgecolor='#b9b8b2', linewidth=0.3, label=LAB[i]) for i in order] + [Patch(facecolor='#ffffff', edgecolor='#b9b8b2', linewidth=0.5, label='left blank by him')], loc='lower center', ncol=2, fontsize=7.6, frameon=False, handlelength=1.0, columnspacing=1.2, title='his height less today\'s ground, in feet', title_fontsize=8.2)
fig.subplots_adjust(left=0.02, right=0.98, top=0.977, bottom=0.165, hspace=0.06)
P = os.path.expanduser('~/huttonmappage/img/')
fig.savefig(P + 'hm-map-full.png', facecolor=BG)
from PIL import Image
im = Image.open(P + 'hm-map-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + 'hm-map.png', optimize=True); os.remove(P + 'hm-map-full.png')
counts['bins'] = LAB; json.dump(counts, open(P + 'hm-map.json', 'w')); print(counts, os.path.getsize(P + 'hm-map.png'))


# ---------- the second picture: a cut from south to north through both observatories ----------
def profile():
    import sys
    sys.path.insert(0, os.path.expanduser('~/huttonmap/src'))
    import hutton as HT
    J = json.load(open(H + 'out/real.json')); G = HT.Ground(); alt, dep, seen = HT.read_tables()
    fO, fP = J['O']['fit'], J['P']['fit']; BLUE, ORANGE = '#2a78d6', '#eb6834'
    fig, ax = plt.subplots(figsize=(4.0, 3.3), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    # today's ground along the meridian of the southern observatory (true north), every 20 m, a strip 200 m wide averaged
    yy = np.arange(-4300.0, 5500.0, 20.0); strip = np.mean([G.height(np.full(yy.shape, fO['x'] + dx), fO['y'] + yy) for dx in (-100, -50, 0, 50, 100)], axis=0)
    ax.plot(yy / 1000.0, strip, color=INK2, linewidth=1.2, zorder=2)
    out = {}
    for o, f, col, name in (('O', fO, BLUE, 'southern'), ('P', fP, ORANGE, 'northern')):
        hs = HT.his_signed(alt, dep, o); pts = []
        for k in range(20):
            r = (k + 0.5) * HT.B
            for side, (qa, qb) in ((1.0, (0, 1)), (-1.0, (2, 3))):
                v = [hs[q, k, 0] for q in (qa, qb) if not np.isnan(hs[q, k, 0])]
                if v:
                    pts.append(((f['y'] - fO['y'] + side * r) / 1000.0, f['level'] + float(np.mean(v))))
        pts.sort(); ax.plot([p[0] for p in pts], [p[1] for p in pts], 'o', color=col, markersize=3.2, markeredgecolor=BG, markeredgewidth=0.4, zorder=3 if o == 'O' else 4)
        ax.plot([(f['y'] - fO['y']) / 1000.0], [f['level']], marker='v', color=col, markersize=6, markeredgecolor=INK, markeredgewidth=0.5, zorder=5); out[o] = pts
    ax.text(-0.22, fO['level'] + 10, 'southern\nobservatory', ha='right', va='bottom', fontsize=7, color=INK, linespacing=0.95)
    ax.text((fP['y'] - fO['y']) / 1000.0 + 0.25, fP['level'] + 25, 'northern\nobservatory', ha='left', va='bottom', fontsize=7, color=INK, linespacing=0.95)
    ax.plot([-4.2], [318], 'o', color=BLUE, markersize=3.6); ax.text(-4.0, 318, 'his heights, from the southern tables', color=INK, fontsize=7.2, ha='left', va='center')
    ax.plot([-4.2], [258], 'o', color=ORANGE, markersize=3.6); ax.text(-4.0, 258, 'his heights, from the northern tables', color=INK, fontsize=7.2, ha='left', va='center')
    ax.plot([-4.32, -4.08], [198, 198], color=INK2, linewidth=1.2); ax.text(-4.0, 198, 'today\'s ground', color=INK, fontsize=7.2, ha='left', va='center')
    ax.set_xlim(-4.4, 5.6); ax.set_ylim(150, 1110); ax.set_xticks([-4, -2, 0, 2, 4]); ax.tick_params(length=2, width=0.5, labelsize=8)
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
    ax.spines['bottom'].set_linewidth(0.5); ax.spines['left'].set_linewidth(0.5); ax.grid(color=GRID, linewidth=0.5); ax.set_axisbelow(True)
    ax.set_xlabel('kilometres north of the southern observatory', fontsize=8); ax.set_ylabel('metres above the sea', fontsize=8)
    ax.set_title('A cut from south to north', fontsize=10.5, color=INK, loc='left', pad=5)
    fig.subplots_adjust(left=0.16, right=0.98, top=0.9, bottom=0.15)
    fig.savefig(P + 'hm-cut-full.png', facecolor=BG)
    from PIL import Image
    im = Image.open(P + 'hm-cut-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + 'hm-cut.png', optimize=True); os.remove(P + 'hm-cut-full.png')
    json.dump(dict(points=out, crest=float(strip.max()), crest_at=float(yy[strip.argmax()] / 1000.0), south_end=float(strip[0]), n_end=float(strip[-1])), open(P + 'hm-cut.json', 'w'))
    print('cut', os.path.getsize(P + 'hm-cut.png'), 'crest %.0f m at %.2f km' % (strip.max(), yy[strip.argmax()] / 1000.0))


profile()
