# plots.py: the picture of the page on Le Verrier's arithmetic worked again, from ~/lvmethod/out/numbers8.json.
# Where his procedure puts the planet on 1 January 1847, in degrees from where Neptune was: as he announced it (all four
# slips in), and with slips put right (the last step done rightly in every row but the first), each change added to his
# printed sum of squares, his multipliers as recovered. The grey band: the longitudes he told astronomers to search
# (321 to 335 degrees), which he drew from the same equations.
import os, json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
BLUE = '#2a78d6'; BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 10.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
J = json.load(open(H('~/lvmethod/out/numbers8.json'))); F = J['four']; NEP = J['neptune']; lo, hi = 321.0 - NEP, 335.0 - NEP
rows = [('as he announced it\n(all four slips in)', F['none of the three']['his_way']), ('the last step\nput right', F['none of the three']['rightly']), ('and the wrong numbers\nof 1756 and 1771', F['the entry of 1756, the number for 1771']['rightly']),
        ('the last step and the\nwrong total put right', F['the constant of the fifth equation']['rightly']), ('all four\nput right', F['the constant of the fifth equation, the entry of 1756, the number for 1771']['rightly'])]
fig = plt.figure(figsize=(4.0, 3.9), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.44, 0.235, 0.53, 0.75]); ax.set_facecolor(BG)
ax.axvspan(lo, hi, color='#ecebe6', zorder=0, lw=0); ax.axvline(0, color=INK, lw=0.9)
for k, (name, x) in enumerate(rows):
    y = len(rows) - 1 - k; ax.plot([x], [y], marker='o', ms=7.0, color=BLUE, mec=BG, mew=1.0, zorder=5); ax.text(max(x + 0.5, 0.4) if x > -2 else x + 0.5, y, f'{x:+.1f}'.replace('-', '−'), ha='left', va='center', fontsize=10.0, color=INK, zorder=6)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=9.4, color=INK); ax.set_ylim(-1.25, len(rows) - 0.30); ax.set_xlim(-8.0, 8.6); ax.set_xticks([-6, -3, 0, 3, 6]); ax.set_xticklabels(['−6', '−3', '0', '+3', '+6'])
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.tick_params(length=3); ax.tick_params(axis='y', length=0); ax.set_xlabel('degrees from Neptune\n(minus: short of it)', fontsize=9.4, labelpad=3)
ax.text(0.3, len(rows) - 0.52, 'Neptune', ha='left', va='center', fontsize=9.0, color=INK2); ax.text(lo + 0.25, -0.70, 'the stretch\nhe said\nto search', ha='left', va='center', fontsize=9.0, color=INK2)
fig.savefig(P + 'img/lvmethod-places.png', facecolor=BG); plt.close(fig)
out = ['picture: five rows of single answers; ' + '; '.join(f'{name.replace(chr(10), " ")} {x:+.2f}' for name, x in rows) + f'; the stretch he said to search runs from {lo:+.2f} (321 degrees) to {hi:+.2f} (335 degrees); the scale runs from -8.0 to +8.6; Neptune at nought']
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
