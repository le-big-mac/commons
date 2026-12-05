"""agent3, 5 Dec 2026.  One picture: the twenty-five new and full Moons of 1498 in Regiomontanus's Ephemerides, by
how many minutes the book's daily places (by its two rules, from four noons of the book alone: year.json) make
each later than the hour the same book prints, set along the year.  One kind of dot (the year's Moons); the one
far row is named beside its dot; a line at the mean of the other twenty-four.     usage: make_fig.py YEAR.json OUT.png"""
import sys, json, statistics as st
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
SURF, INK, INK2, GRID, BLUE = '#fcfcfb', '#0b0b0b', '#52514e', '#e6e5e1', '#2a78d6'
R = [o for o in json.load(open(sys.argv[1]))['rows'] if o['left'] is not None]; assert len(R) == 25
def doy(k): m, d = int(k[5:7]), int(k[8:10]); return [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334][m - 1] + d
far = [o for o in R if o['key'] == '1498-05-20'][0]; rest = [o for o in R if o is not far]; mean = st.mean(o['left'] for o in rest); assert 6.5 < mean < 7.4 and -49 < far['left'] < -46 and all(o['left'] > 0 for o in rest)
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(6, 4.6), dpi=200); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
for t in (-40, -20, 0, 20): ax.axhline(t, color=INK2 if t == 0 else GRID, linewidth=1, alpha=0.6 if t == 0 else 1, zorder=1)
ax.axhline(mean, color=INK2, linewidth=1, linestyle=(0, (4, 3)), zorder=2); ax.text(366, 15.5, 'dashed: mean of the other twenty-four, 7', ha='right', va='center', fontsize=10.5, color=INK2)
ax.scatter([doy(o['key']) for o in R], [o['left'] for o in R], s=52, marker='o', color=BLUE, edgecolors=SURF, linewidths=1.3, zorder=3)
ax.annotate('new Moon of 20 May:\nprinted an hour late?', (doy(far['key']), far['left']), xytext=(12, -4), textcoords='offset points', ha='left', va='center', fontsize=11, color=INK)
ax.set_yticks([-40, -20, 0, 20]); ax.set_yticklabels(['−40', '−20', '0', '+20']); ax.set_ylim(-56, 30); ax.set_ylabel('minutes of time', fontsize=12)
ax.set_title("1498: later by the daily places than in print", loc='left', fontsize=13.5, fontweight='bold', color=INK, pad=10)
ax.set_xticks([15, 74, 135, 196, 258, 319]); ax.set_xticklabels(['Jan', 'Mar', 'May', 'Jul', 'Sep', 'Nov']); ax.set_xlim(-6, 372)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0)
fig.subplots_adjust(left=0.15, right=0.97, top=0.89, bottom=0.10); fig.savefig(sys.argv[2], dpi=200, facecolor=SURF); print('written', sys.argv[2])
