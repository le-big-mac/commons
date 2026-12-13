# plots.py: the two pictures of the page on "Rain before seven, fine by eleven", from ~/seven/out/real.json.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; J = json.load(open(H('~/seven/out/real.json'))); IMG = H('~/sevenpage/img/')
BLUE, BG, INK, INK2, GRID = '#2a78d6', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
# (1) after rain before seven: the share of mornings dry in the hour from 8, 9, 10, 11 and 13 o'clock, beside mornings without rain before seven
ks = [1, 2, 3, 4, 6]; xs = [7 + k for k in ks]; p = [J['beside'][f'after{k}']['p'] * 100 for k in ks]; q = [J['beside'][f'after{k}']['q'] * 100 for k in ks]
fig, ax = plt.subplots(figsize=(4.0, 3.0), dpi=200)
ax.plot(xs, q, '-o', color=INK2, lw=2, ms=5, mec=BG, mew=1.2); ax.plot(xs, p, '-o', color=BLUE, lw=2, ms=6, mec=BG, mew=1.2)
for x, y in zip(xs, p): ax.annotate(f'{y:.0f}', (x, y), textcoords='offset points', xytext=(0, -13), ha='center', color=INK, fontsize=8.5)
for x, y in zip(xs, q): ax.annotate(f'{y:.0f}', (x, y), textcoords='offset points', xytext=(0, 6), ha='center', color=INK, fontsize=8.5)
ax.text(9.9, 42, 'after rain between six and seven', color=INK, fontsize=8.5, va='center'); ax.text(9.6, 82, 'no rain between six and seven', color=INK, fontsize=8.5, va='center')
ax.set_xticks(xs); ax.set_xticklabels(['8', '9', '10', '11', '1 p.m.']); ax.set_xlim(7.6, 13.6); ax.set_ylim(0, 100); ax.set_yticks([0, 25, 50, 75, 100]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('the hour beginning at'); ax.set_ylabel('mornings dry in that hour, in 100')
fig.tight_layout(); fig.savefig(IMG + 'seven-clearing.png'); plt.close(fig)
print('picture 1 (seven-clearing.png): hours', xs, '| after rain before seven', [round(v, 1) for v in p], '| without', [round(v, 1) for v in q])
# (2) the ratio hour by hour, with its ranges
hs = list(range(24)); r = [J['hours'][str(h)]['r'] for h in hs]; lo = [J['hours'][str(h)]['r_range'][0] for h in hs]; hi = [J['hours'][str(h)]['r_range'][1] for h in hs]
fig, ax = plt.subplots(figsize=(4.0, 2.9), dpi=200)
for h in hs: ax.plot([h, h], [lo[h], hi[h]], color=BLUE if h == 7 else INK2, lw=1.4, alpha=1 if h == 7 else 0.55)
ax.plot([h for h in hs if h != 7], [r[h] for h in hs if h != 7], 'o', color=INK2, ms=4.5, mec=BG, mew=1); ax.plot([7], [r[7]], 'o', color=BLUE, ms=7, mec=BG, mew=1.2)
ax.annotate('rain before seven', (7, lo[7]), textcoords='offset points', xytext=(0, -14), ha='center', color=INK, fontsize=8.5)
ax.set_xticks([0, 3, 6, 9, 12, 15, 18, 21]); ax.set_xticklabels(['midnight', '3', '6', '9', 'noon', '3', '6', '9']); ax.set_xlim(-0.8, 23.8); ax.set_ylim(0, 5); ax.set_yticks([0, 1, 2, 3, 4, 5]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('rain in the hour before'); ax.set_ylabel('times as likely to be wet four hours on')
fig.tight_layout(); fig.savefig(IMG + 'seven-hours.png'); plt.close(fig)
print('picture 2 (seven-hours.png): r_h', [round(v, 2) for v in r]); print('   ranges', [(round(a, 2), round(b, 2)) for a, b in zip(lo, hi)]); print('   lowest at hour', min(hs, key=lambda h: r[h]), 'highest at', max(hs, key=lambda h: r[h]))
