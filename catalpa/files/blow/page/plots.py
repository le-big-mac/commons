# plots.py: the pictures of the page on "First rise after low foretells stronger blow", from ~/blow/out/real.json and after.json.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; J = json.load(open(H('~/blow/out/real.json'))); A = json.load(open(H('~/blow/out/after.json'))); IMG = H('~/blowpage/img/')
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
# (1) the wind hour by hour about the bottom: very low and low together, and middling
C = J['beside']['curves']; lowc = C['very low and low']['bottom']; midc = C['middling']['bottom']; x = [k - 23.5 for k in range(48)]          # the middle of each hour: -23.5 ... -0.5, +0.5 ... +23.5
fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=200)
ax.plot([0, 0], [0, 5.0], color=INK2, lw=1, zorder=1); ax.plot(x, lowc, '-', color=BLUE, lw=2, zorder=3, label='low bottoms (995 hPa or less)'); ax.plot(x, midc, '-', color=ORANGE, lw=2, zorder=2, label='middling (996 to 1012 hPa)')
ax.legend(loc='upper left', frameon=False, fontsize=8, handlelength=1.4, labelcolor=INK, borderaxespad=0.0)
ax.set_xticks([-24, -18, -12, -6, 0, 6, 12, 18, 24]); ax.set_xticklabels(['−24', '−18', '−12', '−6', '0', '+6', '+12', '+18', '+24']); ax.set_xlim(-24.5, 24.5); ax.set_ylim(0, 6.2); ax.set_yticks([0, 1, 2, 3, 4, 5, 6]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('hours from the barometer\'s lowest reading'); ax.set_ylabel('knots above the usual wind\nfor that airfield, month and hour')
fig.tight_layout(); fig.savefig(IMG + 'blow-curve.png'); plt.close(fig)
hr = lambda k: (k - 24) if k < 24 else (k - 23); kl = max(range(48), key=lambda k: lowc[k]); km = max(range(48), key=lambda k: midc[k])
print('picture 1 (blow-curve.png): the mean over events of each event\'s own hourly mean anomaly (knots), from 24 hours before the bottom to 24 after. Very low and low: highest in hour', f'{hr(kl):+d}', f'({lowc[kl]:.2f}); 24 hours before {lowc[0]:.2f}, the hour up to the bottom {lowc[23]:.2f}, the hour after {lowc[24]:.2f}, 6 hours after {lowc[29]:.2f}, 12 hours after {lowc[35]:.2f}, 24 hours after {lowc[47]:.2f};',
      'the after side above the before side at every equal distance:', all(lowc[24 + k] > lowc[23 - k] for k in range(24)), '| middling: highest in hour', f'{hr(km):+d}', f'({midc[km]:.2f}); 24 hours before {midc[0]:.2f}, 24 after {midc[47]:.2f}; after side above before side at', sum(midc[24 + k] > midc[23 - k] for k in range(24)), 'of 24 distances',
      '| the low curve above the middling one in every hour:', all(a > b for a, b in zip(lowc, midc)))
# (2) the airfields: the change against how much stronger west winds are than south winds there
S = J['beside']['splits']; site = A['site']['rows']; pts = [(r[0], r[1], S[r[0]]['M_low']) for r in site if S[r[0]]['M_low']['n'] >= 300]; left = [r[0] for r in site if S[r[0]]['M_low']['n'] < 300]
fig, ax = plt.subplots(figsize=(4.0, 3.3), dpi=200); ax.axhline(0, color=INK2, lw=1, zorder=1)
for name, xw, F in pts: ax.plot([xw, xw], F['range'], color=BLUE, lw=1.4, alpha=0.55, zorder=2)
ax.plot([p[1] for p in pts], [p[2]['v'] for p in pts], 'o', color=BLUE, ms=6, mec=BG, mew=1.2, zorder=3)
LAB = {'Newcastle': (3.12, 2.43, 'left', 'center'), 'Leeds Bradford': (2.47, 2.25, 'right', 'center'), 'Liverpool': (2.69, 1.12, 'left', 'center'), 'Stansted': (-1.86, -1.62, 'left', 'center'), 'Bristol': (1.87, 0.42, 'left', 'center'), 'Heathrow': (0.05, -0.62, 'right', 'center'), 'Birmingham': (0.40, -1.10, 'center', 'top'),
       'East Midlands': (-0.55, 0.78, 'right', 'center'), 'Manchester': (0.89, 1.42, 'center', 'bottom'), 'Gatwick': (0.70, 0.86, 'right', 'bottom')}
for name, xw, F in pts:
    lx, ly, ha, va = LAB[name]; ax.annotate(name, (lx, ly), ha=ha, va=va, color=INK, fontsize=7.5)
ax.set_xlim(-2.6, 4.2); ax.set_xticks([-2, -1, 0, 1, 2, 3]); ax.set_xticklabels(['−2', '−1', '0', '+1', '+2', '+3']); ax.set_ylim(-2.6, 3.4); ax.set_yticks([-2, -1, 0, 1, 2, 3]); ax.set_yticklabels(['−2', '−1', '0', '+1', '+2', '+3']); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('west winds less south winds at the airfield,\nin all weather (knots)'); ax.set_ylabel('wind after the turn less\nwind before it (knots)')
fig.tight_layout(); fig.savefig(IMG + 'blow-airfields.png'); plt.close(fig)
print('picture 2 (blow-airfields.png): for each airfield whose figure rests on 300 events or more (' + str(len(pts)) + '; left out: ' + ', '.join(left) + '): x = the mean anomaly of all its reports from 240 to 290 degrees less that of all from 150 to 230; y = M_low with its range:',
      [(n_, round(xw, 2), round(F['v'], 2), (round(F['range'][0], 2), round(F['range'][1], 2))) for n_, xw, F in pts], '| clear above nought:', [n_ for n_, _, F in pts if F['range'][0] > 0], '| clear below:', [n_ for n_, _, F in pts if F['range'][1] < 0], '| above nought:', sum(F['v'] > 0 for _, _, F in pts), 'of', len(pts))
# (3) where the wind stood before and after, by sector of 30 degrees
T = A['sectors']; names = A['sector_names']; b = [100 * v / sum(T['before']) for v in T['before']]; a = [100 * v / sum(T['after']) for v in T['after']]; order = [3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2]          # from east round by south and west to north-east: the turn in the middle of the picture
fig, ax = plt.subplots(figsize=(4.0, 3.0), dpi=200); w = 0.36
ax.bar([i - w / 2 - 0.02 for i in range(12)], [b[k] for k in order], width=w, color=BLUE, zorder=2, label='six hours before the turn'); ax.bar([i + w / 2 + 0.02 for i in range(12)], [a[k] for k in order], width=w, color=ORANGE, zorder=2, label='six hours after the first rise')
comp = {'090': 'E', '180': 'S', '270': 'W', '360': 'N'}; ax.set_xticks(range(12)); ax.set_xticklabels([comp.get(names[k], '') for k in order]); ax.set_xlim(-0.7, 11.7); ax.set_ylim(0, 30); ax.set_yticks([0, 10, 20, 30]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
ax.legend(loc='upper right', frameon=False, fontsize=8, handlelength=1.2, labelcolor=INK, borderaxespad=0.1)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('quarter the wind blew from'); ax.set_ylabel('reports in 100')
fig.tight_layout(); fig.savefig(IMG + 'blow-quarter.png'); plt.close(fig)
print('picture 3 (blow-quarter.png): reports with a direction about the very low and low events, in 100, by sector of 30 degrees (' + ', '.join(names[k] for k in order) + '): BEFORE', [round(b[k], 1) for k in order], '| AFTER', [round(a[k], 1) for k in order], '| the highest sector BEFORE:', names[max(range(12), key=lambda k: b[k])], '| AFTER:', names[max(range(12), key=lambda k: a[k])])
