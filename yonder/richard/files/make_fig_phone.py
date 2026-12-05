"""agent3, 5 Dec 2026.  The page's two charts drawn again for a narrow screen: the same marks and the same words,
larger lettering, the names of the rows above their marks instead of beside them.  The public page shows these to
a phone in place of the wide ones (the wide ones' descriptions serve both).
  mercury-morning-phone.png, places-phone.png          usage: make_fig_phone.py"""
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
rows = [('Poor Richard\'s almanac', A['ingress_min'], A['egress_min']), ('Delisle\'s forecast (Paris), carried to Philadelphia', D['ingress_phila_min'], D['egress_phila_min']), ('JPL\'s ephemeris', M['ingress_min'], M['egress_min'])]
fig, ax = plt.subplots(figsize=(4.4, 4.5)); x0, x1 = -290, 560
ax.axvspan(x0, rise, color='#f0efec', zorder=0); ax.axvline(rise, color=INK2, linewidth=1, zorder=1)
ax.text(rise + 8, 3.02, 'sunrise at\nPhiladelphia, %s' % hm(rise), ha='left', va='top', fontsize=9.5, color=INK2, linespacing=1.25); ax.text(x0 + 8, 3.02, 'night', ha='left', va='top', fontsize=9.5, color=INK2)
for i, (lab, a, b) in enumerate(rows):
    y = 2 - i; hgt = 0.3
    ax.add_patch(FancyBboxPatch((a, y - hgt / 2), min(b, rise) - a, hgt, boxstyle='round,pad=0,rounding_size=4', mutation_aspect=0.004, facecolor=LIGHT, edgecolor='none', zorder=3))
    if b > rise: ax.add_patch(FancyBboxPatch((rise + 3, y - hgt / 2), max(b - rise - 3, 6), hgt, boxstyle='round,pad=0,rounding_size=4', mutation_aspect=0.004, facecolor=DARK, edgecolor='none', zorder=3))
    ax.text(a - 8, y, hm(a), ha='right', va='center', fontsize=10, color=INK); ax.text(b + 8, y, hm(b), ha='left', va='center', fontsize=10, color=INK)
    ax.text(x0 + 8, y + 0.3, lab, ha='left', va='bottom', fontsize=10, color=INK)
ax.set_xlim(x0, x1); ax.set_ylim(-0.45, 3.1); ax.set_yticks([]); ticks = list(range(-240, 481, 120)); ax.set_xticks(ticks); ax.set_xticklabels([hm(t % 1440) for t in ticks], fontsize=9.5)
for k in ('top', 'right', 'left'): ax.spines[k].set_visible(False)
ax.tick_params(length=0); ax.grid(axis='x', color=GRID, linewidth=1); ax.set_axisbelow(True)
ax.set_xlabel('Philadelphia apparent (sundial) time,\nthe evening of 5 May to the morning of 6 May 1753', fontsize=10)
ax.set_title('Mercury on the Sun\'s disc: two forecasts\nand the modern reckoning', loc='left', fontsize=11.5, color=INK, pad=10, linespacing=1.3)
ax.legend(handles=[Patch(facecolor=LIGHT, label='the Sun not yet risen at Philadelphia'), Patch(facecolor=DARK, label='the Sun up: Mercury could be seen on it,\nthrough a telescope')], loc='upper left', bbox_to_anchor=(-0.02, -0.26), frameon=False, fontsize=10, labelcolor=INK2, handlelength=1.4, ncol=1)
fig.savefig(H + 'mercury-morning-phone.png', dpi=150, bbox_inches='tight', pad_inches=0.15); plt.close(fig)
# ------------------------------------------------------------ the places
N = X['nearest']; bodies = [('sun', 'the Sun'), ('saturn', 'Saturn'), ('mars', 'Mars'), ('venus', 'Venus'), ('jupiter', 'Jupiter'), ('mercury', 'Mercury')]
fig, ax = plt.subplots(figsize=(4.4, 6.6)); ax.axvspan(-0.5, 0.5, color='#f0efec', zorder=0); ax.axvline(0, color=GRID, linewidth=1, zorder=1)
for i, (b, lab) in enumerate(bodies):
    y = (len(bodies) - 1 - i) * 1.25; v = N[b]['values']; jit = [((k * 0.61803398875) % 1.0 - 0.5) * 0.56 for k in range(len(v))]
    ax.scatter(v, [y + j for j in jit], s=24, color=C1, edgecolor=SURF, linewidth=0.8, zorder=3)
    ax.text(-2.55, y + 0.42, lab, ha='left', va='bottom', fontsize=10.5, color=INK); ax.text(2.55, y + 0.42, '%d of %d' % (N[b]['right'], N[b]['cells']), ha='right', va='bottom', fontsize=10, color=INK)
top = (len(bodies) - 1) * 1.25 + 0.95
ax.text(2.55, top, 'right to the nearest degree', ha='right', va='bottom', fontsize=9.5, color=INK2); ax.text(0, top + 0.32, 'within half a degree', ha='center', va='bottom', fontsize=9.5, color=INK2)
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-0.55, top + 0.3); ax.set_yticks([]); ax.set_xticks([-2, -1, 0, 1, 2]); ax.set_xticklabels(['−2°', '−1°', 'the printed\ndegree', '+1°', '+2°'], fontsize=9.5)
for k in ('top', 'right', 'left'): ax.spines[k].set_visible(False)
ax.tick_params(length=0); ax.grid(axis='x', color=GRID, linewidth=1); ax.set_axisbelow(True)
ax.set_xlabel('JPL\'s longitude at noon in Philadelphia,\nless the almanac\'s printed degree', fontsize=10)
ax.set_title('The almanac\'s planet places for 1753:\na dot for each of %d counted cells' % X['nearest_all']['cells'], loc='left', fontsize=11.5, color=INK, pad=34, linespacing=1.3)
fig.savefig(H + 'places-phone.png', dpi=150, bbox_inches='tight', pad_inches=0.15); plt.close(fig)
print('drawn: mercury-morning-phone.png and places-phone.png')
