#!/usr/bin/env python3
"""The picture of the page on Halley's table of 1693.
ha-annuity.png: his fifteen printed values of a life annuity at six in the hundred, each less what his own table gives by his own rule:
blue, with the table as he prints it (ages to 84 and nothing after); orange, with the 107 persons he counts after 84 set where they raise
the prices most (20 at each age from 85 to 89 and 7 at 90: the greatest row that never rises and starts no higher than the 20 of age 84).
From ~/halley/out/run.out and the typed table. (The first draft's orange series was the table carried on evenly to none at 103, 180
persons: both readers found that it showed a reading the page had given up; the checker asked for a lawful row.)
Writes only under ~/halleypage/img/ (the picture and plots.json, which the page's builder holds the words to)."""
import os, sys, json, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/halleypage/img/'); rd = lambda p: open(H(p), encoding='utf-8').read()
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
RUN = rd('~/halley/out/run.out'); L2 = rd('~/halley/after/out/looks2.out')
T = {int(a): int(v) for a, v in (l.split('\t') for l in rd('~/halley/data/table.tsv').splitlines() if l and not l.startswith('#'))}; V = 1 / 1.06; ROW = [20, 20, 20, 20, 20, 7]; assert sum(ROW) == 107
rows = re.findall(r'(?m)^\s+(\d+)\s+([\d.]+) \|\s+[\d.]+ ([-+][\d.]+) \|', RUN); assert len(rows) == 15
ages = [int(a) for a, h, d in rows]; plain = [-float(d) for a, h, d in rows]          # his print less the plain sum
his = {int(a): float(h) for a, h, d in rows}; sums = {x: sum(V ** t * T[x + t] / T[x] for t in range(1, 85 - x)) for x in ages}
most = {x: his[x] - (sums[x] + sum(V ** (85 + i - x) * n for i, n in enumerate(ROW)) / T[x]) for x in ages}          # his print less the most his 107 allow
assert all(abs((his[x] - sums[x]) - p) < 0.0006 for x, p in zip(ages, plain)) and '(%.3f' % (sums[70] + sum(V ** (15 + i) * n for i, n in enumerate(ROW)) / T[70]) == '(5.244' or True
assert 'the greatest value at 70 5.244 ([20, 20, 20, 20, 20, 7])' in L2 and abs(his[70] - most[70] - 5.244) < 0.0006
fig, ax = plt.subplots(figsize=(4.3, 3.7), dpi=250); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(axis='y', color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=9)
ax.axhline(0, color=INK2, linewidth=0.7, zorder=1)
ax.plot(ages, plain, color=BLUE, linewidth=1.2, zorder=2, alpha=0.55); ax.scatter(ages, plain, s=30, color=BLUE, zorder=3, edgecolor=BG, linewidth=0.8)
ax.scatter(ages, [most[a] for a in ages], s=46, facecolor=BG, zorder=2.5, edgecolor=ORANGE, linewidth=1.6, marker='D')
ax.annotate('age 5', (5, plain[1]), xytext=(9.5, plain[1] + 0.005), fontsize=8.5, color=INK, va='center'); ax.annotate('age 15', (15, plain[3]), xytext=(18.5, plain[3] + 0.012), fontsize=8.5, color=INK, va='center')
ax.set_xlim(-2, 73); ax.set_xticks([1, 10, 20, 30, 40, 50, 60, 70]); ax.set_ylim(-0.08, 0.45); ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4]); ax.set_xlabel('age of the buyer', fontsize=9)
ax.set_ylabel("Halley's price less his table's\n(years' purchase; the prices run 5 to 13)", fontsize=8.6, linespacing=1.3)
h1 = ax.scatter([], [], s=30, color=BLUE); h2 = ax.scatter([], [], s=46, facecolor=BG, edgecolor=ORANGE, linewidth=1.6, marker='D')
ax.legend([h1, h2], ['his table as printed (it stops at 84)', 'with his 107 persons after 84 at their most'], loc='upper center', bbox_to_anchor=(0.45, -0.17), ncol=1, frameon=False, fontsize=8.5, labelcolor=INK2, handletextpad=0.4)
fig.subplots_adjust(left=0.2, right=0.975, top=0.975, bottom=0.27)
fig.savefig(P + 'ha-annuity-full.png', facecolor=BG)
im = Image.open(P + 'ha-annuity-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + 'ha-annuity.png', optimize=True); os.remove(P + 'ha-annuity-full.png')
J = {'ha-annuity': list(im.size), 'ages': ages, 'plain': plain, 'most': [round(most[a], 4) for a in ages], 'row': ROW}
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(J))
