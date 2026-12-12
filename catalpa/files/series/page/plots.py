# plots.py: the picture of the page on Adams's formulas, from ~/series/out/valley2.tsv (his second distance; the fit with
# Uranus's two tied terms in; the planet's eccentricity up to 0.20 for both curves). Writes img/series-valley.png and plots.out.
import os, csv, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = H('~/seriespage/')
BLUE, ORANGE = '#2a78d6', '#eb6834'
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
R = [r for r in csv.DictReader(open(H('~/series/out/valley2.tsv')), delimiter='\t') if r['hypothesis'] == '2']
x = np.array([float(r['place']) for r in R]); out = []; HIS = 2.41
fig = plt.figure(figsize=(4.0, 5.3), dpi=180); fig.patch.set_facecolor(BG)
for k, (title, cs, ce) in enumerate((("on Adams's own figures", 'formulas20_his', 'exact20_his'), ('on made-up figures with no errors', 'formulas20_made', 'exact20_made'))):
    ax = fig.add_axes([0.14, 0.565 - 0.495 * k, 0.83, 0.315]); ax.set_facecolor(BG)
    ys = np.array([float(r[cs]) for r in R]); ye = np.array([float(r[ce]) for r in R]); ys0, ye0 = ys - ys.min(), ye - ye.min()
    ax.axvline(0, color=INK, lw=0.8); ax.axhline(0, color=GRID, lw=0.8); ax.axhline(1.0, color=INK2, lw=0.7, ls=(0, (2, 3)))
    ax.plot(x, ye0, color=ORANGE, lw=2.0, solid_capstyle='round'); ax.plot(x, ys0, color=BLUE, lw=2.0, solid_capstyle='round')
    ax.plot([x[ys.argmin()]], [0], marker='o', ms=6, color=BLUE, mec=BG, mew=1.2, zorder=5, clip_on=False); ax.plot([x[ye.argmin()]], [0], marker='o', ms=6, color=ORANGE, mec=BG, mew=1.2, zorder=5, clip_on=False)
    ax.set_xlim(-24, 24); ax.set_ylim(-0.6, 14); ax.set_yticks([0, 4, 8, 12]); ax.set_xticks([-20, -10, 0, 10, 20]); ax.set_xticklabels(['20° behind', '10°', 'Neptune', '10°', '20° ahead'], fontsize=8.6)
    for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    ax.tick_params(length=3); ax.set_ylabel('misfit above the lowest', fontsize=9.0, labelpad=2)
    ax.text(-24, 17.3 if k == 0 else 15.0, title, ha='left', va='bottom', fontsize=9.0, color=INK, fontweight='bold', clip_on=False)
    ax.text(23.6, 1.25, 'one unit', ha='right', va='bottom', fontsize=7.8, color=INK2)
    if k == 0:
        ax.plot([HIS, HIS], [0, 14.4], color=INK2, lw=0.8, ls=(0, (1, 2)), clip_on=False); ax.plot([HIS], [14.9], marker='v', ms=6.5, color=INK, mec=BG, mew=0.8, zorder=5, clip_on=False)
        ax.text(HIS + 1.4, 15.0, 'the place he printed', ha='left', va='center', fontsize=8.6, color=INK2, clip_on=False)
        ax.text(23.8, 5.6, 'his formulas', ha='right', va='bottom', fontsize=8.8, color=INK); ax.text(-12.6, 5.0, 'exact gravity', ha='right', va='center', fontsize=8.8, color=INK)
    else:
        ax.text(23.8, 5.6, 'his formulas', ha='right', va='bottom', fontsize=8.8, color=INK); ax.text(-1.6, 11.3, 'exact gravity', ha='right', va='center', fontsize=8.8, color=INK)
    w = lambda y0: (x[y0 <= 1.0].min(), x[y0 <= 1.0].max())
    out.append(f'picture, {title}: his formulas lowest at {x[ys.argmin()]:+.0f} (misfit {ys.min():.2f}), within 1 of it from {w(ys0)[0]:+.0f} to {w(ys0)[1]:+.0f}; exact gravity lowest at {x[ye.argmin()]:+.0f} ({ye.min():.2f}), within 1 from {w(ye0)[0]:+.0f} to {w(ye0)[1]:+.0f}; '
               f'at the left edge (-24) the formulas stand {ys0[0]:.1f} and exact gravity {ye0[0]:.1f} above their lowest, at the right edge (+24) {ys0[-1]:.1f} and {ye0[-1]:.1f}; at +2 (nearest his printed place, {HIS}) the formulas stand {ys0[list(x).index(2.0)]:.2f} above their lowest and exact gravity {ye0[list(x).index(2.0)]:.1f}')
fig.savefig(P + 'img/series-valley.png', facecolor=BG); plt.close(fig)
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
