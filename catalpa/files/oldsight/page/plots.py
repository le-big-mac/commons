# plots.py: the picture of the page on the old sightings of Uranus, from ~/oldsight/out/compare.tsv.
# Each sighting's longitude (reckoned from its right ascension) less the modern ephemeris, in order of date.
import os, csv, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = H('~/oldsightpage/')
BLUE, ORANGE, AQUA = '#2a78d6', '#eb6834', '#1baf7a'
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
C = list(csv.DictReader(open(H('~/oldsight/out/compare.tsv')), delimiter='\t')); e = np.array([float(c['longitude_by_ra']) for c in C]); who = [c['observer'] for c in C]; yr = [int(c['year']) for c in C]
COL = {'Flamsteed': BLUE, 'Lemonnier': ORANGE, 'Bradley': AQUA, 'Mayer': AQUA}
# places along the bottom: one step a sighting, a wider step between groups of years
GROUPS = [('1690', [0]), ('1712', [1]), ('1715', [2, 3, 4]), ('1750', [5, 6]), ('1753', [7]), ('1756', [8]), ('1764', [9]), ('1768-69', [10, 11, 12, 13, 14, 15, 16, 17]), ('1771', [18])]
x = np.zeros(19); pos = 0.0; mids = []
for name, idx in GROUPS:
    for i in idx: x[i] = pos; pos += 1.0
    mids.append((name, np.mean([x[i] for i in idx]))); pos += 0.9
fig = plt.figure(figsize=(4.0, 3.5), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.13, 0.17, 0.85, 0.70]); ax.set_facecolor(BG)
ax.axhspan(-7, 7, color=GRID, alpha=0.55, lw=0); ax.axhline(0, color=INK, lw=0.8)
for i in range(19):
    ax.plot([x[i], x[i]], [0, e[i]], color=COL[who[i]], lw=1.6, solid_capstyle='round'); ax.plot([x[i]], [e[i]], marker='o', ms=6.2, color=COL[who[i]], mec=BG, mew=1.1, zorder=5)
ax.set_xlim(-0.9, x.max() + 0.9); ax.set_ylim(-17, 19.5); ax.set_yticks([-15, -10, -5, 0, 5, 10, 15]); ax.set_yticklabels(['-15', '-10', '-5', '0', '+5', '+10', '+15'])
ax.set_xticks([m for _, m in mids]); ax.set_xticklabels([n for n, _ in mids], fontsize=7.6, rotation=45, ha='right', rotation_mode='anchor')
for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
ax.tick_params(length=3); ax.set_ylabel('seconds of arc from the ephemeris', fontsize=8.6, labelpad=2)
def key(xx, yy, name, col, ha='left'):
    ax.plot([xx], [yy], marker='o', ms=5.2, color=col, mec=BG, mew=0.8, zorder=5, clip_on=False); ax.text(xx + 0.55, yy, name, ha='left', va='center', fontsize=8.8, color=INK, linespacing=1.1)
key(x[0] - 0.3, 16.9, 'Flamsteed', BLUE); key(x[10] + 0.2, 17.6, 'Lemonnier', ORANGE); key(x[5] + 0.9, -3.7, 'Bradley, Mayer', AQUA)
ax.text(x.max() + 0.7, -9.4, 'the band: 7 seconds either way', ha='right', va='top', fontsize=7.6, color=INK2)
fig.savefig(P + 'img/oldsight-errors.png', facecolor=BG); plt.close(fig)
rms = float(np.sqrt((e**2).mean())); out = [f'picture: nineteen marks in order of date, in nine groups ({", ".join(n for n, _ in mids)}); the band is from -7 to +7; inside the band {int((np.abs(e) <= 7).sum())} of 19; the largest {e[np.abs(e).argmax()]:+.1f} ({yr[int(np.abs(e).argmax())]}); the lowest {e.min():+.1f} ({yr[int(e.argmin())]}); root mean square {rms:.1f}; above nought {int((e > 0).sum())}, below {int((e < 0).sum())}']
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
