# plots.py: the picture of the page on the slip at 1771, from ~/slip1771/out/replay77.tsv.
# For each of the nineteen old sightings: the computed place his table prints less the place his own ephemeris gives at the
# sighting's time, in right ascension and in declination, seconds of arc, in order of date.
import os, csv, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = H('~/slip1771page/')
BLUE, ORANGE = '#2a78d6', '#eb6834'
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
C = list(csv.DictReader(open(H('~/slip1771/out/replay77.tsv')), delimiter='\t')); ra = np.array([float(c['ra_printed_less_made_again']) for c in C]); dec = np.array([float(c['dec_printed_less_made_again']) if c['dec_printed_less_made_again'] else np.nan for c in C]); yr = [int(c['year']) for c in C]
assert len(C) == 19
GROUPS = [('1690', [0]), ('1712', [1]), ('1715', [2, 3, 4]), ('1750', [5, 6]), ('1753', [7]), ('1756', [8]), ('1764', [9]), ('1768-69', [10, 11, 12, 13, 14, 15, 16, 17]), ('1771', [18])]
x = np.zeros(19); pos = 0.0; mids = []
for name, idx in GROUPS:
    for i in idx: x[i] = pos; pos += 1.0
    mids.append((name, np.mean([x[i] for i in idx]))); pos += 0.9
fig = plt.figure(figsize=(4.0, 3.4), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.13, 0.17, 0.85, 0.74]); ax.set_facecolor(BG)
ax.axhline(0, color=INK, lw=0.8)
for v in (10, 20): ax.axhline(v, color=GRID, lw=0.8, zorder=0)
D = 0.25          # the two marks of a sighting stand side by side
for i in range(19):
    ax.plot([x[i] - D], [ra[i]], marker="o", ms=4.6, color=BLUE, mec=BG, mew=0.7, zorder=5)
    if not np.isnan(dec[i]): ax.plot([x[i] + D], [dec[i]], marker="D", ms=3.5, color=ORANGE, mec=BG, mew=0.6, zorder=4)
i71 = 18; ax.plot([x[i71] - D, x[i71] - D], [0, ra[i71]], color=BLUE, lw=1.4, zorder=3, solid_capstyle='round')
ax.text(x[i71] - D - 0.7, ra[i71], f'{ra[i71]:+.1f}', ha='right', va='center', fontsize=9.0, color=INK)
ax.set_xlim(-0.9, x.max() + 0.9); ax.set_ylim(-5, 31); ax.set_yticks([0, 10, 20, 30]); ax.set_yticklabels(['0', '+10', '+20', '+30'])
ax.set_xticks([m for _, m in mids]); ax.set_xticklabels([n for n, _ in mids], fontsize=7.6, rotation=45, ha='right', rotation_mode='anchor')
for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
ax.tick_params(length=3); ax.set_ylabel('printed less made again, seconds of arc', fontsize=8.4, labelpad=2)
ax.plot([x[0] - 0.3], [26.5], marker='o', ms=5.6, color=BLUE, mec=BG, mew=0.9, clip_on=False); ax.text(x[0] + 0.3, 26.5, 'right ascension', ha='left', va='center', fontsize=8.8, color=INK)
ax.plot([x[0] - 0.3], [22.6], marker='D', ms=4.2, color=ORANGE, mec=BG, mew=0.8, clip_on=False); ax.text(x[0] + 0.3, 22.6, 'declination', ha='left', va='center', fontsize=8.8, color=INK)
fig.savefig(P + 'img/slip-rows.png', facecolor=BG); plt.close(fig)
o = np.abs(np.delete(ra, i71)); dd = np.abs(dec[~np.isnan(dec)])
out = [f'picture: nineteen pairs of marks in order of date, in nine groups ({", ".join(n for n, _ in mids)}); right ascension: {int((o <= 0.15).sum())} of the 18 other than 1771 within 0.15, the largest of them {o.max():.1f} ({yr[int(np.abs(np.where(np.arange(19) == i71, 0, ra)).argmax())]}), the row of 1771 {ra[i71]:+.1f}; declination: {len(dd)} marks, {int((dd <= 0.15).sum())} within 0.15, the largest {dd.max():.1f} ({yr[int(np.nanargmax(np.abs(dec)))]}), the row of 1771 {dec[i71]:+.1f}; no mark below {min(ra.min(), np.nanmin(dec)):.1f}; the scale runs from -5 to +31']
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
