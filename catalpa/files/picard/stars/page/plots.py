#!/usr/bin/env python3
"""The picture of the page on Picard's star: for each of his three places and every day of September and October
1670, what the constant error of his sector would have to be if he observed there that day (his zenith distance +
refraction - (the star's apparent declination that day - today's latitude)). Three falling lines; on each, the
months his table prints for that place are drawn thick. One level line shows the single error that fits all three
if the order is turned round. Writes only under ~/picardstar/img/ (and plots.json)."""
import os, sys, json, math, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/picardstar/img/'); P0 = H('~/picard/')
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, H('~/maskelyne/src'))
import stars
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
AS = math.pi / 648000.0
a1 = open(P0 + 'stars/out/arc.out', encoding='utf-8').read()
def lat(name):
    m = re.search(r'%s\s+where he observed: (\d+) d (\d+)\' ([\d.]+)' % name, a1); return int(m.group(1)) + int(m.group(2)) / 60 + float(m.group(3)) / 3600
Z = {'Malvoisine': 9 + 59 / 60 + 5 / 3600, 'Sourdon': 8 + 47 / 60 + 8 / 3600, 'Amiens': 8 + 36 / 60 + 10 / 3600}
S = stars.load_bsc(); st = stars.find(S, 'delta', 'Cas')[0]
DAYS = [(9, d) for d in range(1, 31)] + [(10, d) for d in range(1, 32)]; x = np.arange(len(DAYS))
dec = np.array([sum(stars.apparent(st, stars.jd_of(1670, m, d) + 22 / 24.0, parts=True)[k] for k in ('mean_dec', 'nut', 'aber')) / AS for m, d in DAYS])
left = {p: Z[p] * 3600 + 58.2 * math.tan(math.radians(Z[p])) - (dec - lat(p) * 3600) for p in Z}
PRINTED = {'Malvoisine': (0, 29), 'Sourdon': (0, 60), 'Amiens': (30, 60)}          # the months his table prints for each place
COL = {'Malvoisine': BLUE, 'Sourdon': INK2, 'Amiens': ORANGE}
level = float(np.mean([left['Amiens'][14], left['Sourdon'][29], left['Malvoisine'][44]]))      # 15 September, 30 September, 15 October
fig, ax = plt.subplots(figsize=(4.3, 4.5), dpi=250); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for p in ('Malvoisine', 'Sourdon', 'Amiens'):
    ax.plot(x, left[p], color=COL[p], linewidth=1.7, alpha=0.9, zorder=2)
    a, b = PRINTED[p]; ax.plot(x[a:b + 1], left[p][a:b + 1], color=COL[p], linewidth=4.0, solid_capstyle='round', zorder=3)
ax.axhline(level, color=INK, linewidth=1.0, linestyle=(0, (4, 3)), zorder=1)
cross = {}
for p in ('Amiens', 'Sourdon', 'Malvoisine'):
    i = int(np.argmin(np.abs(left[p] - level))); cross[p] = i
    ax.plot([x[i]], [left[p][i]], 'o', color=COL[p], markersize=9, markeredgecolor=BG, markeredgewidth=1.6, zorder=5)
ax.set_xticks([0, 14, 30, 44, 60]); ax.set_xticklabels(['1 Sept', '15 Sept', '1 Oct', '15 Oct', '31 Oct'], fontsize=9)
ax.set_xlim(-1.5, 61.5); ax.set_ylim(-36, 1.5)
ax.set_ylabel('the sector\'s error, if he observed\nthat day (seconds of arc)', fontsize=9)
for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
ax.grid(axis='y', color=GRID, linewidth=0.8, zorder=0); ax.set_axisbelow(True)
fig.subplots_adjust(left=0.19, right=0.95, top=0.98, bottom=0.09)
# the names run along their lines (the lines are too near one another for level labels)
fig.canvas.draw()
def ang(pv, i0, i1):
    a = ax.transData.transform((x[i0], pv[i0])); b = ax.transData.transform((x[i1], pv[i1])); return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
def along(pv, i0, text, dy, va, weight='normal', size=8.5, color=INK):
    ax.text(x[i0], pv[i0] + dy, text, rotation=ang(pv, i0, min(i0 + 12, 60)), rotation_mode='anchor', ha='left', va=va, fontsize=size, color=color, fontweight=weight, zorder=6)
along(left['Malvoisine'], 2, 'Malvoisine (his table: September)', 0.9, 'bottom')
along(left['Sourdon'], 31, 'Sourdon (both months)', 0.9, 'bottom')
along(left['Amiens'], 31, 'Amiens (his table: October)', -1.0, 'top')
ax.text(0.0, level - 0.8, 'one error at all three:\n%.0f seconds' % level, color=INK, fontsize=8.5, ha='left', va='top', zorder=6)
fig.savefig(P + 'ps-lines-full.png', facecolor=BG)
im = Image.open(P + 'ps-lines-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + 'ps-lines.png', optimize=True); os.remove(P + 'ps-lines-full.png')
name = lambda i: '%d %s' % (DAYS[i][1], 'September' if DAYS[i][0] == 9 else 'October')
info = dict(size=(os.path.getsize(P + 'ps-lines.png'), im.size), level=level, cross={p: name(i) for p, i in cross.items()},
            ends={p: [float(left[p][PRINTED[p][0]]), float(left[p][PRINTED[p][1]])] for p in Z}, slope=float((dec[-1] - dec[0]) / 60.0))
json.dump(info, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(info))
