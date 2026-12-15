# plots.py: the pictures of the page on gust reports about the barometer's turn, from ~/squall/out/real.json and count.out.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os, re, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; J = json.load(open(H('~/squall/out/real.json'))); COUNT = open(H('~/squall/out/count.out')).read(); IMG = H('~/squallpage/img/')
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
# (1) gust reports in 100 reports, hour by hour about the barometer's lowest reading, the two halves of the year (turns from 995 hPa or lower); looked at afterwards
A = json.load(open(H('~/squall/out/after.json'))); PH = A['plain_half']; win = PH['October to March']['curve']; smr = PH['April to September']['curve']; x = [k - 11.5 for k in range(24)]
fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=200)
ax.plot([0, 0], [0, 21.5], color=INK2, lw=1, zorder=1); ax.plot(x, win, '-', color=BLUE, lw=2, zorder=3, label='October to March'); ax.plot(x, smr, '-', color=ORANGE, lw=2, zorder=2, label='April to September')
ax.legend(loc='upper left', frameon=False, fontsize=8, handlelength=1.4, labelcolor=INK, borderaxespad=0.0)
ax.set_xticks([-12, -9, -6, -3, 0, 3, 6, 9, 12]); ax.set_xticklabels(['−12', '−9', '−6', '−3', '0', '+3', '+6', '+9', '+12']); ax.set_xlim(-12.3, 12.3); ax.set_ylim(0, 25); ax.set_yticks([0, 5, 10, 15, 20, 25]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('hours from the barometer\'s lowest reading'); ax.set_ylabel('reports in 100 that carry a gust')
fig.tight_layout(); fig.savefig(IMG + 'squall-curve.png'); plt.close(fig)
hr = lambda k: (k - 12) if k < 12 else (k - 11); kw = max(range(24), key=lambda k: win[k]); ks = max(range(24), key=lambda k: smr[k])
print('picture 1 (squall-curve.png): of every 100 reports in that hour, how many carry a gust; hours from 12 before the lowest reading to 12 after; turns from 995 hPa or lower. October to March (' + str(PH['October to March']['events']) + ' turns):', [round(v, 1) for v in win], '| highest in hour', f'{hr(kw):+d}', f'({win[kw]:.1f})',
      '| April to September (' + str(PH['April to September']['events']) + ' turns):', [round(v, 1) for v in smr], '| highest in hour', f'{hr(ks):+d}', f'({smr[ks]:.1f})', '| the winter curve above the summer one in the hours up to the lowest reading:', all(a > b for a, b in zip(win[:12], smr[:12])), '| the summer curve from hour +3 to hour +10 between', f'{min(smr[14:22]):.1f}', 'and', f'{max(smr[14:22]):.1f}',
      '| the winter curve four hours after:', f'{win[15]:.1f}', '; twelve hours after:', f'{win[23]:.1f}')
# (2) in all weather: gust reports in 100 at a mean speed of 15 to 19 knots, from the west and from the south, airfield by airfield
m = re.search(r'from the west \(240 to 290 degrees\) and from the south \(150 to 230\): (.*)', COUNT); rows = [(n.strip(), float(w), int(nw), float(s), int(ns)) for n, w, nw, s, ns in re.findall(r'([A-Z][A-Za-z ]+?) (\d+\.\d) \((\d+)\) and (\d+\.\d) \((\d+)\)', m.group(1))]; assert len(rows) == 11, len(rows)
rows.sort(key=lambda r: r[3] - r[1]); fig, ax = plt.subplots(figsize=(4.0, 3.6), dpi=200)
for i, (n, w, nw, s, ns) in enumerate(rows): ax.plot([w, s], [i, i], color=GRID, lw=2.2, zorder=1, solid_capstyle='round')
ax.plot([r[1] for r in rows], range(11), 'o', color=BLUE, ms=6.5, mec=BG, mew=1.2, zorder=3, label='wind from the west'); ax.plot([r[3] for r in rows], range(11), 'o', color=ORANGE, ms=6.5, mec=BG, mew=1.2, zorder=3, label='wind from the south')
ax.set_yticks(range(11)); ax.set_yticklabels([r[0] for r in rows], fontsize=8, color=INK); ax.set_xlim(0, 70); ax.set_xticks([0, 10, 20, 30, 40, 50, 60, 70]); ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True); ax.set_ylim(-0.7, 12.4)
ax.legend(loc='upper left', frameon=False, fontsize=8, handlelength=1.0, labelcolor=INK, ncol=2, borderaxespad=0.0, columnspacing=1.2, handletextpad=0.3)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('reports in 100 that carry a gust,\nat a mean speed of 15 to 19 knots, in all weather')
fig.tight_layout(); fig.savefig(IMG + 'squall-directions.png'); plt.close(fig)
print('picture 2 (squall-directions.png): in all weather, gust reports in 100 at a mean speed of 15 to 19 knots, from the west (240 to 290 degrees) and from the south (150 to 230), with the number of such reports:', rows, '| the south wind the gustier at', sum(r[3] > r[1] for r in rows), 'of 11; by 10 in 100 or more at', sum(r[3] - r[1] >= 10 for r in rows), '; the west wind the gustier by 10 or more at', sum(r[1] - r[3] >= 10 for r in rows))
