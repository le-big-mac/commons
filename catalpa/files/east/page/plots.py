# plots.py: the two pictures of the page on "When the rain is from the east", from ~/east/out/real.json.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; J = json.load(open(H('~/east/out/real.json'))); IMG = H('~/eastpage/img/')
BLUE, BG, INK, INK2, GRID = '#2a78d6', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
# (1) hour by hour after rain begins: in how many cases of 100 is that hour wet, east wind and every other wind
cur = J['beside']['curve']; ks = list(range(1, 37)); e = [100 * x for x in cur['east']]; r = [100 * x for x in cur['rest']]
fig, ax = plt.subplots(figsize=(4.0, 3.0), dpi=200)
ax.plot(ks, r, '-', color=INK2, lw=2); ax.plot(ks, e, '-', color=BLUE, lw=2)
for k in (1, 6, 12, 24, 36):
    ax.plot([k], [e[k - 1]], 'o', color=BLUE, ms=5, mec=BG, mew=1.2); ax.plot([k], [r[k - 1]], 'o', color=INK2, ms=5, mec=BG, mew=1.2)
    ax.annotate(f'{e[k - 1]:.0f}', (k, e[k - 1]), textcoords='offset points', xytext=(4 if k == 1 else 0, 7), ha='left' if k == 1 else 'center', color=INK, fontsize=8.5)
    ax.annotate(f'{r[k - 1]:.0f}', (k, r[k - 1]), textcoords='offset points', xytext=(-5 if k == 1 else 0, -14 if k > 1 else -3), ha='right' if k == 1 else 'center', color=INK, fontsize=8.5)
ax.text(8.6, 47, 'rain that began with\nthe wind in the east', color=INK, fontsize=8.5, va='center'); ax.text(2.6, 9, 'with any other wind', color=INK, fontsize=8.5, va='center')
ax.set_xticks([1, 6, 12, 18, 24, 30, 36]); ax.set_xlim(-0.8, 37.5); ax.set_ylim(0, 80); ax.set_yticks([0, 20, 40, 60, 80]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('hours after the rain began'); ax.set_ylabel('cases in 100 with that hour wet')
fig.tight_layout(); fig.savefig(IMG + 'east-curve.png'); plt.close(fig)
print('picture 1 (east-curve.png): east', [round(v, 1) for v in e]); print('   the rest', [round(v, 1) for v in r]); print('   east above the rest at every hour:', all(a > b for a, b in zip(e, r)), '| least gap', round(min(a - b for a, b in zip(e, r)), 1), 'at hour', min(ks, key=lambda k: e[k - 1] - r[k - 1]))
# (2) the eight points of the compass: mean wet hours of the next 24 by the wind when the rain began
PT = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']; m = [J['beside']['points'][p][1] for p in PT]; n = [J['beside']['points'][p][0] for p in PT]
fig, ax = plt.subplots(figsize=(4.0, 2.9), dpi=200)
ax.bar(range(8), m, width=0.62, color=BLUE, edgecolor=BG, linewidth=1.5)
for i, v in enumerate(m): ax.annotate(f'{v:.1f}', (i, v), textcoords='offset points', xytext=(0, 4), ha='center', color=INK, fontsize=8.5)
ax.set_xticks(range(8)); ax.set_xticklabels(PT); ax.set_xlim(-0.6, 7.6); ax.set_ylim(0, 10); ax.set_yticks([0, 2, 4, 6, 8, 10]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('the wind when the rain began, blowing from'); ax.set_ylabel('wet hours in the next 24')
fig.tight_layout(); fig.savefig(IMG + 'east-points.png'); plt.close(fig)
print('picture 2 (east-points.png): mean wet hours', dict(zip(PT, [round(v, 2) for v in m])), '| cases', dict(zip(PT, n))); print('   highest', PT[max(range(8), key=lambda i: m[i])], 'lowest', PT[min(range(8), key=lambda i: m[i])])
