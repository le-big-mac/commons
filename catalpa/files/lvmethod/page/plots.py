# plots.py: the picture of the page on Le Verrier's last reckoning worked again, from ~/lvmethod/out/numbers4.json.
# Where the planet is put on 1 January 1847, in degrees from where Neptune was, with the number for 1771 as he had it or
# mended, and the last step as he did it or done rightly. A bar: the four readings of his rule for the multipliers of
# condition 7, with that condition counted a 40th in his sum.
import os, json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = H('~/lvmethodpage/')
BLUE = '#2a78d6'; BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
J = json.load(open(H('~/lvmethod/out/numbers4.json'))); NEP = J['neptune']; said = J['his_way']['place'] - NEP; right = J['rightly']['place'] - NEP
four = [k for k in J['mend'] if k.startswith('a 40th') and 'none' not in k]; assert len(four) == 4
hw = [J['mend'][k]['his_way_off'] for k in four]; rw = [J['mend'][k]['rightly_off'] for k in four]
rows = [('as he did it\n(the place he announced)', said, None), ('the last step\ndone rightly', right, None), ('1771 mended, the last\nstep as he did it', None, (min(hw), max(hw))), ('both mended', None, (min(rw), max(rw)))]
fig = plt.figure(figsize=(4.0, 2.7), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.42, 0.20, 0.55, 0.73]); ax.set_facecolor(BG)
ax.axvline(0, color=INK, lw=0.9)
for v in (-3, -2, -1): ax.axvline(v, color=GRID, lw=0.8, zorder=0)
for k, (name, x, rng) in enumerate(rows):
    y = len(rows) - 1 - k
    if rng is None: ax.plot([x], [y], marker='o', ms=6.4, color=BLUE, mec=BG, mew=1.0, zorder=5); ax.text(x + (0.16 if x < -0.2 else -0.16), y + 0.31, f'{x:+.1f}', ha='left' if x < -0.2 else 'right', va='center', fontsize=8.6, color=INK)
    else: ax.plot(rng, [y, y], color=BLUE, lw=5.0, solid_capstyle='round', zorder=4); ax.text((rng[0] + rng[1]) / 2, y + 0.33, f'{rng[0]:+.1f} to {rng[1]:+.1f}', ha='center', va='center', fontsize=8.6, color=INK)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=8.2, color=INK); ax.set_ylim(-0.55, len(rows) - 0.35); ax.set_xlim(-3.6, 1.0); ax.set_xticks([-3, -2, -1, 0]); ax.set_xticklabels(['-3', '-2', '-1', '0'])
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.tick_params(length=3); ax.tick_params(axis='y', length=0); ax.set_xlabel('degrees from Neptune (minus: short)', fontsize=8.4, labelpad=3)
ax.text(0.08, len(rows) - 0.50, 'Neptune', ha='left', va='center', fontsize=8.2, color=INK2)
fig.savefig(P + 'img/lvmethod-places.png', facecolor=BG); plt.close(fig)
out = [f'picture: four rows; as he did it {said:+.2f}; the last step done rightly {right:+.2f}; 1771 mended and the last step as he did it from {min(hw):+.2f} to {max(hw):+.2f}; both mended from {min(rw):+.2f} to {max(rw):+.2f}; the scale runs from -3.6 to +1.0; Neptune at nought']
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
