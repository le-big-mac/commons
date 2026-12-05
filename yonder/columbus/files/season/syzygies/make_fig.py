"""agent3, 5 Dec 2026.  One picture: for twelve eclipse full Moons and the twelve new Moons of the same months, by
how many minutes the daily places of Regiomontanus's Ephemerides (by the book's two rules) make the Moon's meeting
with the Sun, or its standing opposite, later than the hour the same book prints (full.json and new.json, counted
by syz.py), set by the time of year.  Two kinds of dot, told apart by colour and by shape; a line at their mean.
usage: make_fig.py FULL.json NEW.json OUT.png"""
import sys, json, statistics as st
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
SURF, INK, INK2, GRID, BLUE, ORANGE = '#fcfcfb', '#0b0b0b', '#52514e', '#e6e5e1', '#2a78d6', '#eb6834'
F = json.load(open(sys.argv[1]))['rows']; N = json.load(open(sys.argv[2]))['rows']; assert len(F) == 12 and len(N) == 12
def doy(m, d): return [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334][m - 1] + d
mean = st.mean(o['left_over'] for o in F + N); assert 8.5 < mean < 9.3
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(6, 4.3), dpi=200); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
for t in (0, 10, 20): ax.axhline(t, color=INK2 if t == 0 else GRID, linewidth=1, alpha=0.6 if t == 0 else 1, zorder=1)
ax.axhline(mean, color=INK2, linewidth=1, linestyle=(0, (4, 3)), zorder=2); ax.annotate('mean of all: 9', (146, mean), xytext=(0, 5), textcoords='offset points', ha='left', fontsize=10.5, color=INK2)
ax.scatter([doy(o['month'], o['day']) for o in F], [o['left_over'] for o in F], s=52, marker='o', color=BLUE, edgecolors=SURF, linewidths=1.3, zorder=3, label='full Moons (the eclipses)')
ax.scatter([doy(o['month'], o['day']) for o in N], [o['left_over'] for o in N], s=52, marker='D', color=ORANGE, edgecolors=SURF, linewidths=1.3, zorder=3, label='new Moons')
ax.set_yticks([0, 10, 20]); ax.set_yticklabels(['0', '+10', '+20']); ax.set_ylim(-4, 26); ax.set_ylabel('minutes of time', fontsize=12)
ax.set_title("Later by the daily places than in print", loc='left', fontsize=13.5, fontweight='bold', color=INK, pad=10)
ax.set_xticks([15, 74, 135, 196, 258, 319]); ax.set_xticklabels(['Jan', 'Mar', 'May', 'Jul', 'Sep', 'Nov']); ax.set_xlim(-6, 372)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0)
leg = ax.legend(loc='upper right', frameon=False, fontsize=11.5, handletextpad=0.3, borderaxespad=0.2, labelcolor=INK)
fig.subplots_adjust(left=0.15, right=0.97, top=0.89, bottom=0.10); fig.savefig(sys.argv[3], dpi=200, facecolor=SURF); print('written', sys.argv[3])
