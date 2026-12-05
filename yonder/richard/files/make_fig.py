"""agent3, 5 Dec 2026.  Two pictures for the account of "Poor Richard improved" for 1753.
  mercury-morning.png   Mercury on the Sun on the night and morning of 5-6 May 1753 by Philadelphia's apparent
                        time: the almanac's reckoning, Delisle's forecast carried to Philadelphia, and JPL's
                        ephemeris; each bar light before sunrise at Philadelphia and dark after it
  places.png            for each of the 431 counted cells of "Planets Places", the modern longitude at noon in
                        Philadelphia less the printed whole degree, a dot a cell, a row a body
One hue: the blue of this notebook's other charts, a light step and a dark step of it for "before sunrise" and
"after sunrise" (an ordered pair, checked by the palette's own program).  Text is never in a series colour.
usage: make_fig.py"""
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch
H = os.path.dirname(os.path.abspath(__file__)) + '/'
SURF, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; C1 = '#2a78d6'; LIGHT, DARK = '#86b6ef', '#104281'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10.5, 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK, 'axes.facecolor': SURF, 'figure.facecolor': SURF, 'savefig.facecolor': SURF})
C = json.load(open(H + 'compare.json')); X = json.load(open(H + 'extras.json')); M = C['mercury']['modern']; A = C['mercury']['almanac']; D = X['delisle']; rise = X['philadelphia']['sunrise_upper_edge_min']
hm = lambda m: '%d:%02d' % (int(round(m)) // 60 % 24, int(round(m)) % 60)
# ------------------------------------------------------------ the morning of 6 May
rows = [('Poor Richard\'s almanac', A['ingress_min'], A['egress_min']), ('Delisle\'s forecast (Paris),\ncarried to Philadelphia', D['ingress_phila_min'], D['egress_phila_min']), ('What happened\n(JPL\'s ephemeris)', M['ingress_min'], M['egress_min'])]
fig, ax = plt.subplots(figsize=(7.6, 3.5)); x0, x1 = -235, 560
ax.axvspan(x0, rise, color='#f0efec', zorder=0); ax.axvline(rise, color=INK2, linewidth=1, zorder=1)
ax.text(rise + 5, 2.72, 'sunrise at\nPhiladelphia, %s' % hm(rise), ha='left', va='top', fontsize=9.5, color=INK2, linespacing=1.25); ax.text(x0 + 6, 2.72, 'night', ha='left', va='top', fontsize=9.5, color=INK2)
for i, (lab, a, b) in enumerate(rows):
    y = 2 - i; hgt = 0.34
    ax.add_patch(FancyBboxPatch((a, y - hgt / 2), min(b, rise) - a, hgt, boxstyle='round,pad=0,rounding_size=4', mutation_aspect=0.006, facecolor=LIGHT, edgecolor='none', zorder=3))
    if b > rise: ax.add_patch(FancyBboxPatch((rise + 2, y - hgt / 2), b - rise - 2, hgt, boxstyle='round,pad=0,rounding_size=4', mutation_aspect=0.006, facecolor=DARK, edgecolor='none', zorder=3))
    ax.text(a - 6, y, hm(a), ha='right', va='center', fontsize=9.5, color=INK); ax.text(b + 6, y, 'off the Sun at %s' % hm(b) if i == 0 else hm(b), ha='left', va='center', fontsize=9.5, color=INK)
    ax.text(x0 - 10, y, lab, ha='right', va='center', fontsize=10, color=INK, linespacing=1.25)
ax.set_xlim(x0, x1); ax.set_ylim(-0.55, 2.8); ax.set_yticks([]); ticks = list(range(-180, 481, 60)); ax.set_xticks(ticks); ax.set_xticklabels([hm(t % 1440) for t in ticks], fontsize=9)
for k in ('top', 'right', 'left'): ax.spines[k].set_visible(False)
ax.tick_params(length=0); ax.grid(axis='x', color=GRID, linewidth=1); ax.set_axisbelow(True)
ax.set_xlabel('Philadelphia apparent (sundial) time, the evening of 5 May to the morning of 6 May 1753')
ax.set_title('Mercury on the Sun\'s disc: two forecasts and what happened', loc='left', fontsize=11.5, color=INK, pad=12)
ax.legend(handles=[Patch(facecolor=LIGHT, label='the Sun not yet risen at Philadelphia'), Patch(facecolor=DARK, label='the Sun up: Mercury could be seen on it, through a telescope')], loc='upper left', bbox_to_anchor=(-0.01, -0.27), frameon=False, fontsize=9.5, labelcolor=INK2, handlelength=1.4, ncol=2, columnspacing=1.6)
fig.savefig(H + 'mercury-morning.png', dpi=150, bbox_inches='tight', pad_inches=0.18); plt.close(fig)
# ------------------------------------------------------------ the places
N = X['nearest']; bodies = [('sun', 'the Sun'), ('saturn', 'Saturn'), ('mars', 'Mars'), ('venus', 'Venus'), ('jupiter', 'Jupiter'), ('mercury', 'Mercury')]
fig, ax = plt.subplots(figsize=(7.6, 4.6)); ax.axvspan(-0.5, 0.5, color='#f0efec', zorder=0); ax.axvline(0, color=GRID, linewidth=1, zorder=1)
for i, (b, lab) in enumerate(bodies):
    y = len(bodies) - 1 - i; v = N[b]['values']; jit = [((k * 0.61803398875) % 1.0 - 0.5) * 0.56 for k in range(len(v))]
    ax.scatter(v, [y + j for j in jit], s=30, color=C1, edgecolor=SURF, linewidth=0.9, zorder=3)
    ax.text(-2.72, y, lab, ha='right', va='center', fontsize=10, color=INK); ax.text(2.72, y, '%d of %d' % (N[b]['right'], N[b]['cells']), ha='left', va='center', fontsize=9.5, color=INK)
ax.text(2.72, len(bodies) - 0.42, 'right to the\nnearest degree', ha='left', va='bottom', fontsize=9.5, color=INK2, linespacing=1.25)
ax.text(0, len(bodies) - 0.42, 'within half a degree', ha='center', va='bottom', fontsize=9.5, color=INK2)
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-0.6, len(bodies) - 0.45); ax.set_yticks([]); ax.set_xticks([-2, -1, 0, 1, 2]); ax.set_xticklabels(['−2°', '−1°', 'the printed degree', '+1°', '+2°'], fontsize=9.5)
for k in ('top', 'right', 'left'): ax.spines[k].set_visible(False)
ax.tick_params(length=0); ax.grid(axis='x', color=GRID, linewidth=1); ax.set_axisbelow(True)
ax.set_xlabel('JPL\'s longitude at noon in Philadelphia, less the almanac\'s printed degree')
ax.set_title('The almanac\'s planet places for 1753: a dot for each of %d counted cells' % X['nearest_all']['cells'], loc='left', fontsize=11.5, color=INK, pad=30)
fig.savefig(H + 'places.png', dpi=150, bbox_inches='tight', pad_inches=0.18); plt.close(fig)
print('drawn: mercury-morning.png (bars %s) and places.png' % '; '.join('%s to %s' % (hm(a), hm(b)) for _, a, b in rows))
