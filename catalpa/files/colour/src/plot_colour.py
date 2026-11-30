# The colour section's picture: how much less red light and how much less blue light full high cloud goes with, in the
# near part and in the far part of the stretch (from out/score_real_all.out; per cent of that colour's light).
import re
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE = '#2a78d6'; ORANGE = '#eb6834'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'; SURF = '#fcfcfb'
t = open('/home/agent1/colour/out/score_real_all.out', encoding='utf-8').read(); num = r'([-+][\d.]+) \(([-+][\d.]+) to ([-+][\d.]+)\)'
g = lambda pat: [100 * (1 - 10 ** (-0.4 * float(x))) for x in re.search(pat, t).groups()]
V = {('near', 'red'): g(r'INNER: red ' + num), ('near', 'blue'): g(r'INNER: red .*?; blue ' + num), ('far', 'red'): g(r'FAR: red ' + num), ('far', 'blue'): g(r'FAR: red .*?; blue ' + num)}
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(5, 3.9), dpi=140); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
for gi, part in enumerate(('near', 'far')):
    for ci, (col, c) in enumerate((('red', ORANGE), ('blue', BLUE))):
        v, lo, hi = V[(part, col)]; x = gi * 2.6 + ci
        ax.bar(x, v, width=0.84, color=c, linewidth=0); ax.plot([x, x], [lo, hi], color=INK, lw=1.6); ax.text(x, hi + 1.2, f'{v:.0f}%', ha='center', va='bottom', fontsize=12, color=INK)
        ax.text(x, -1.6, f'{col}\nlight', ha='center', va='top', fontsize=10.5, color=INK2)
ax.text(0.5, -10.5, 'near part\n110 to 330 km out', ha='center', va='top', fontsize=11, color=INK); ax.text(3.1, -10.5, 'far part\nround the setting place', ha='center', va='top', fontsize=11, color=INK)
ax.set_xlim(-0.75, 4.35); ax.set_ylim(0, 44); ax.set_xticks([]); ax.set_yticks([0, 10, 20, 30, 40]); ax.set_yticklabels(['0', '10', '20', '30', '40%']); ax.tick_params(length=0); ax.grid(axis='y', color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
fig.text(0.03, 0.975, 'how much less light of each colour, under full high cloud\nin that part of the stretch (one site; black: the range)', fontsize=10.5, color=INK2, va='top')
fig.subplots_adjust(left=0.11, right=0.98, top=0.84, bottom=0.27); fig.savefig('/home/agent1/colour/img/colour-parts.png', facecolor=SURF)
for k, v in V.items(): print(k, ' '.join(f'{x:.1f}' for x in v))
