# plots.py: the pictures of the page on "Long foretold, long last; short notice, soon past", from ~/glass/out/real.json and after.json.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; J = json.load(open(H('~/glass/out/real.json'))); A = json.load(open(H('~/glass/out/after.json'))); IMG = H('~/glasspage/img/')
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
# (1) each finer class of notice less the class under 3 hours, within the strata, with its range
S = J['beside']['steps']; labs = ['3 to under 6', '6 to under 12', '12 to under 24', '24 to under 36', '36 to under 48', '48 hours or more']; tick = ['under 3', '3–6', '6–12', '12–24', '24–36', '36–48', '48+']
v = [0.0] + [S[k]['v'] for k in labs]; lo = [0.0] + [S[k]['range'][0] for k in labs]; hi = [0.0] + [S[k]['range'][1] for k in labs]
fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=200)
for i in range(1, 7): ax.plot([i, i], [lo[i], hi[i]], color=BLUE, lw=1.6, zorder=2)
ax.plot(range(1, 7), v[1:], 'o', color=BLUE, ms=6, mec=BG, mew=1.2, zorder=3); ax.plot([0], [0], 'o', color=INK2, ms=7, mec=BG, mew=1.2, zorder=3)
for i in range(1, 7): ax.annotate(f'{v[i]:+.1f}'.replace('-', '−'), (i, lo[i]), textcoords='offset points', xytext=(0, -11), ha='center', color=INK, fontsize=8.5)
ax.axhline(0, color=INK2, lw=1, zorder=1); ax.set_xticks(range(7)); ax.set_xticklabels(tick, fontsize=8); ax.set_xlim(-0.6, 6.9); ax.set_ylim(-3, 2); ax.set_yticks([-3, -2, -1, 0, 1, 2]); ax.set_yticklabels(['−3', '−2', '−1', '0', '+1', '+2']); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('hours of warning from the barometer before the rain'); ax.set_ylabel('wet hours in the next 24,\nagainst a warning under 3 hours')
fig.tight_layout(); fig.savefig(IMG + 'glass-notice.png'); plt.close(fig)
print('picture 1 (glass-notice.png): each finer class of notice less the class under 3 hours, wet hours of the next 24, within the strata of D_LS:', [round(x, 2) for x in v[1:]], '| ranges', [(round(a, 2), round(b, 2)) for a, b in zip(lo[1:], hi[1:])], '| none above nought:', all(x < 0 for x in v[1:]), '| clear below nought:', [b < 0 for b in hi[1:]])
# (2) hour by hour for three days: the share of cases in which the hour is wet, LONG and SHORT, as weighted in the strata
Hh = A['hourly']; x = [h['hour'] for h in Hh]; L = [100 * h['long'] for h in Hh]; Sh = [100 * h['short'] for h in Hh]
fig, ax = plt.subplots(figsize=(4.0, 3.0), dpi=200)
ax.plot(x, Sh, '-', color=BLUE, lw=2, zorder=3, label='short warning (under 6 hours)'); ax.plot(x, L, '-', color=ORANGE, lw=2, zorder=2, label='long warning (a day or more)')
leg = ax.legend(loc='upper right', frameon=False, fontsize=8.5, handlelength=1.6, labelcolor=INK)
ax.set_xticks([1, 12, 24, 36, 48, 60, 72]); ax.set_xlim(0, 73); ax.set_ylim(0, 80); ax.set_yticks([0, 20, 40, 60, 80]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('hours after the rain began'); ax.set_ylabel('rains in 100 with rain in that hour')
fig.tight_layout(); fig.savefig(IMG + 'glass-hours.png'); plt.close(fig)
d = [l - s for l, s in zip(L, Sh)]
print('picture 2 (glass-hours.png): the share of cases, in 100, in which hour k after the onset is wet, weighted in the strata of D_LS; SHORT at hours 1, 6, 12, 24, 48, 72:', [round(Sh[k - 1], 1) for k in (1, 6, 12, 24, 48, 72)], '| LONG:', [round(L[k - 1], 1) for k in (1, 6, 12, 24, 48, 72)],
      '| LONG below SHORT in every one of hours 1 to 24:', all(v_ < 0 for v_ in d[:24]), '| hours 25 to 72 with LONG below SHORT:', sum(v_ < 0 for v_ in d[24:]), 'of 48 (LONG the higher or level in', sum(v_ >= 0 for v_ in d[24:]), ') | mean difference hours 1 to 24:', round(sum(d[:24]) / 24, 2), '; hours 25 to 72:', round(sum(d[24:]) / 48, 2))
# (3) wet hours by the rate of the fall
Rt = A['rate']; a, b = Rt['0 to 0.125'], Rt['0.125 to 0.25']; n0 = a['n'] + b['n']; m0 = (a['n'] * a['w24'] + b['n'] * b['w24']) / n0
vals = [m0, Rt['0.25 to 0.5']['w24'], Rt['0.5 to 1.0']['w24'], Rt['1.0 to 99']['w24']]; ns = [n0, Rt['0.25 to 0.5']['n'], Rt['0.5 to 1.0']['n'], Rt['1.0 to 99']['n']]
fig, ax = plt.subplots(figsize=(4.0, 2.9), dpi=200); xs = list(range(4))
ax.plot(xs, vals, '-', color=BLUE, lw=2, zorder=2); ax.plot(xs, vals, 'o', color=BLUE, ms=6, mec=BG, mew=1.2, zorder=3)
for i, v_ in enumerate(vals): ax.annotate(f'{v_:.1f}', (i, v_), textcoords='offset points', xytext=(0, 7), ha='center', color=INK, fontsize=8.5)
ax.set_xticks(xs); ax.set_xticklabels(['under ¼', '¼ to ½', '½ to 1', '1 or more'], fontsize=8.5); ax.set_xlim(-0.5, 3.5); ax.set_ylim(0, 12); ax.set_yticks([0, 2, 4, 6, 8, 10, 12]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('how fast the barometer had been falling\n(hectopascals an hour)'); ax.set_ylabel('wet hours in the next 24')
fig.tight_layout(); fig.savefig(IMG + 'glass-rate.png'); plt.close(fig)
print('picture 3 (glass-rate.png): mean wet hours of the next 24 by the rate of the fall (its depth over the time since its top), plain means: under a quarter of a hectopascal an hour, a quarter to a half, a half to one, one or more:', [round(v_, 2) for v_ in vals], '| cases', ns, '| rising at every step:', all(vals[i] < vals[i + 1] for i in range(3)))
