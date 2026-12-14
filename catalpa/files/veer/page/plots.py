# plots.py: the pictures of the page on "A veering wind indicates fair weather, a backing wind foul weather", from ~/veer/out/real.json.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; J = json.load(open(H('~/veer/out/real.json'))); IMG = H('~/veerpage/img/')
BLUE, BG, INK, INK2, GRID = '#2a78d6', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
SZ = J['beside']['size']; LAB = ['-90 or beyond', 'beyond -50 to above -90', '-30 to -50', 'slight backing', 'steady', 'slight veering', '+30 to +50', 'beyond +50 to below +90', '+90 or beyond']
TICK = ['90+', '60–80', '30–50', '20', 'steady', '20', '30–50', '60–80', '90+']
def by_size(vals, fname, ylab, ymax, yticks, fmt_):
    fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=200); x = list(range(9))
    ax.plot(x, vals, '-', color=BLUE, lw=2, zorder=2); ax.plot(x, vals, 'o', color=BLUE, ms=6, mec=BG, mew=1.2, zorder=3); ax.plot([4], [vals[4]], 'o', color=INK2, ms=7, mec=BG, mew=1.2, zorder=4)
    for i, v in enumerate(vals): ax.annotate(fmt_(v), (i, v), textcoords='offset points', xytext=(0, 7), ha='center', color=INK, fontsize=8.5)
    ax.set_xticks(x); ax.set_xticklabels(TICK, fontsize=7.6); ax.set_xlim(-0.6, 8.6); ax.set_ylim(0, ymax); ax.set_yticks(yticks); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    ax.tick_params(length=0); ax.set_ylabel(ylab); ax.text(1.5, -0.17, 'backed, by degrees', transform=ax.get_xaxis_transform(), ha='center', va='top', color=INK, fontsize=8.5); ax.text(6.5, -0.17, 'veered, by degrees', transform=ax.get_xaxis_transform(), ha='center', va='top', color=INK, fontsize=8.5)
    fig.subplots_adjust(left=0.17, right=0.98, top=0.96, bottom=0.21); fig.savefig(IMG + fname); plt.close(fig)
dry = [100 * SZ[k]['dry'][1] for k in LAB]; by_size(dry, 'veer-dry.png', 'rain within 12 hours, looks in 100', 50, [0, 10, 20, 30, 40, 50], lambda v: f'{v:.0f}')
print('picture 1 (veer-dry.png): after three dry hours, the share with rain within 12 hours, in 100, by the size of the turn from the strongest backing to the strongest veer:', [round(v, 1) for v in dry], '| looks', [SZ[k]['dry'][0] for k in LAB])
wet = [SZ[k]['wet'][1] for k in LAB]; by_size(wet, 'veer-wet.png', 'wet hours in the next 12', 7, [0, 1, 2, 3, 4, 5, 6, 7], lambda v: f'{v:.1f}')
print('picture 2 (veer-wet.png): in rain, the wet hours of the next 12, by the size of the turn:', [round(v, 2) for v in wet], '| looks', [SZ[k]['wet'][0] for k in LAB])
# (3) the difference backed less veered in each stretch of the day, with its range
S = J['stretches']; v = [100 * f['v'] for f in S]; lo = [100 * f['range'][0] for f in S]; hi = [100 * f['range'][1] for f in S]
fig, ax = plt.subplots(figsize=(4.0, 2.9), dpi=200)
for i in range(8): ax.plot([i, i], [lo[i], hi[i]], color=BLUE, lw=1.6)
ax.plot(range(8), v, 'o', color=BLUE, ms=6, mec=BG, mew=1.2)
for i in range(8): ax.annotate(f'{v[i]:.0f}', (i, hi[i]), textcoords='offset points', xytext=(0, 4), ha='center', color=INK, fontsize=8.5)
ax.axhline(0, color=INK2, lw=1); ax.set_xticks(range(8)); ax.set_xticklabels(['0–2', '3–5', '6–8', '9–11', '12–14', '15–17', '18–20', '21–23'], fontsize=8); ax.set_xlim(-0.6, 7.6); ax.set_ylim(-5, 20); ax.set_yticks([-5, 0, 5, 10, 15, 20]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('hour of the look (universal time)'); ax.set_ylabel('more looks in 100 with rain\nafter a backing than after a veer')
fig.tight_layout(); fig.savefig(IMG + 'veer-hours.png'); plt.close(fig)
print('picture 3 (veer-hours.png): backed less veered, in looks of 100, by stretch from 00 h:', [round(x, 1) for x in v], '| ranges', [(round(a, 1), round(b, 1)) for a, b in zip(lo, hi)], '| all above nought:', all(a > 0 for a in lo))
