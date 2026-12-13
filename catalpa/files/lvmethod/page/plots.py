# plots.py: the picture of the page on Le Verrier's reckoning worked again, from ~/lvmethod/out/numbers4.json,
# numbers5.json and numbers7.json. Where the planet is put on 1 January 1847, in degrees from where Neptune was: as he
# announced it (all three slips in), and with the last step done rightly and the other two slips left in or put right.
# A bar: the readings left open of multipliers he does not print (the sighting of 1771 counted a 40th in his sum, which
# his print fixes).
import os, json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
BLUE = '#2a78d6'; BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
J4 = json.load(open(H('~/lvmethod/out/numbers4.json'))); J5 = json.load(open(H('~/lvmethod/out/numbers5.json'))); NEP = J4['neptune']; said = J4['his_way']['place'] - NEP; right = J4['rightly']['place'] - NEP
four = [k for k in J4['mend'] if k.startswith('a 40th') and 'none' not in k]; assert len(four) == 4 and len(J4['mend']) == 15 and len(J5['table']) == 15 and all(k in J5['table'] for k in J4['mend'])
J7 = json.load(open(H('~/lvmethod/out/numbers7.json'))); R5T = [k for k in J7['traced'] if 'none' not in k]; assert len(R5T) == 5
# the readings left open: the four readings of his rule for all six multipliers of a date; and, for the entry of 1756, the four multipliers traced in his print with each reading in the other two
r71 = [J4['mend'][k]['rightly_off'] for k in four]; r56 = [J5['table'][k]['off'] for k in four] + [right + J7['traced'][k]['table'][1] for k in R5T]; rall = [J5['table'][k]['all_off'] for k in four] + [J7['traced'][k]['all_off'][1] for k in R5T]
rows = [('as he announced it\n(all three slips in)', said, None), ('the last step put right\n(the other two still in)', right, None), ('the last step and\nthe number for 1771', None, (min(r71), max(r71))),
        ('the last step and\nthe entry of 1756', None, (min(r56), max(r56))), ('all three put right', None, (min(rall), max(rall)))]
fig = plt.figure(figsize=(4.0, 3.25), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.42, 0.165, 0.55, 0.775]); ax.set_facecolor(BG)
ax.axvline(0, color=INK, lw=0.9)
for v in (-1, 1, 2): ax.axvline(v, color=GRID, lw=0.8, zorder=0)
for k, (name, x, r4) in enumerate(rows):
    y = len(rows) - 1 - k
    if r4 is None: ax.plot([x], [y], marker='o', ms=6.4, color=BLUE, mec=BG, mew=1.0, zorder=5); ax.text(x + (0.16 if x > 0 else -0.16), y + 0.30, f'{x:+.1f}'.replace('-', '−'), ha='left' if x > 0 else 'right', va='center', fontsize=8.6, color=INK)
    else:
        ax.plot(r4, [y, y], color=BLUE, lw=5.0, solid_capstyle='round', zorder=4)
        ax.text((r4[0] + r4[1]) / 2, y + 0.33, f'{r4[0]:+.1f} to {r4[1]:+.1f}'.replace('-', '−'), ha='center', va='center', fontsize=8.6, color=INK, zorder=6, bbox=dict(facecolor=BG, edgecolor='none', pad=1.2))
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=8.2, color=INK); ax.set_ylim(-0.55, len(rows) - 0.30); ax.set_xlim(-1.75, 2.55); ax.set_xticks([-1, 0, 1, 2]); ax.set_xticklabels(['−1', '0', '+1', '+2'])
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.tick_params(length=3); ax.tick_params(axis='y', length=0); ax.set_xlabel('degrees from Neptune (minus: short)', fontsize=8.4, labelpad=3)
ax.text(0.08, len(rows) - 0.46, 'Neptune', ha='left', va='center', fontsize=8.2, color=INK2)
fig.savefig(P + 'img/lvmethod-places.png', facecolor=BG); plt.close(fig)
f = lambda r: f'from {r[0]:+.2f} to {r[1]:+.2f}'
out = [f'picture: five rows; as he announced it {said:+.2f}; the last step put right {right:+.2f}; the last step and the number for 1771 {f(rows[2][2])}; the last step and the entry of 1756 {f(rows[3][2])}; all three put right {f(rows[4][2])}; the scale runs from -1.75 to +2.55; Neptune at nought']
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
