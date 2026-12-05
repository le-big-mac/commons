"""agent3, 5 Dec 2026.  One picture in two parts, one above the other on the same months: above, how far the Sun of
Regiomontanus's Ephemerides stood ahead of the true Sun on the days of twelve eclipses (places.json: minutes of arc);
below, how late the Calendar's eclipse forecasts were (the Columbus study's reckon.json: minutes of time, the forty
that name the right night less the one that is hours out).  The eclipse of 1504 is ringed in both.
usage: make_fig.py PLACES.json COLUMBUS_RECKON.json OUT.png"""
import sys, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
SURF, INK, INK2, GRID, BLUE = '#fcfcfb', '#0b0b0b', '#52514e', '#e6e5e1', '#2a78d6'
P = json.load(open(sys.argv[1])); K = json.load(open(sys.argv[2]))
def doy(m, d): return [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334][m - 1] + d
top = [(doy(r['month'], r['day']), r['sun_err'], r['year'] == 1504) for r in P['rows']]; assert len(top) == 12
bot = [(doy(r['month'], r['day']), r['err_apparent'], (r['year'], r['month']) == (1504, 2)) for r in K['regiomontanus'] if r['umbral'] and abs(r['err_apparent']) < 100]; assert len(bot) == 39
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, axes = plt.subplots(2, 1, figsize=(6, 6.6), dpi=200, sharex=True); fig.patch.set_facecolor(SURF)
for ax, pts, ttl, unit, ticks in ((axes[0], top, "The book's Sun, ahead of the true Sun", 'minutes of arc', [-10, 0, 10, 20]), (axes[1], bot, "The Calendar's eclipses, late", 'minutes of time', [-30, 0, 30, 60])):
    ax.set_facecolor(SURF)
    for t in ticks: ax.axhline(t, color=INK2 if t == 0 else GRID, linewidth=1, alpha=0.6 if t == 0 else 1, zorder=1)
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=46, color=BLUE, edgecolors=SURF, linewidths=1.3, zorder=3)
    c = [p for p in pts if p[2]]; assert len(c) == 1; ax.scatter([c[0][0]], [c[0][1]], s=190, facecolors='none', edgecolors=INK, linewidths=1.4, zorder=4)
    ax.annotate('1504', (c[0][0], c[0][1]), xytext=((10, 9) if ax is axes[0] else (9, -24)), textcoords='offset points', fontsize=13, fontweight='bold', color=INK)
    ax.set_yticks(ticks); ax.set_yticklabels([('+%d' % t if t > 0 else ('−%d' % -t if t < 0 else '0')) for t in ticks]); ax.set_title(ttl, loc='left', fontsize=13.5, fontweight='bold', color=INK, pad=8); ax.set_ylabel(unit, fontsize=12)
    for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
axes[0].set_ylim(-13, 30); axes[1].set_ylim(-42, 78)
axes[1].set_xticks([15, 74, 135, 196, 258, 319]); axes[1].set_xticklabels(['Jan', 'Mar', 'May', 'Jul', 'Sep', 'Nov']); axes[1].set_xlim(-6, 372)
fig.subplots_adjust(left=0.16, right=0.97, top=0.94, bottom=0.07, hspace=0.28); fig.savefig(sys.argv[3], dpi=200, facecolor=SURF); print('written', sys.argv[3])
