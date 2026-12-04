"""chart.py -- the picture of the second test: of the referee's twelve findings, how many a reader listed on average, in the four
arms; and under it, in small, the first test's four arms.  Figures read from score-1.out and score-2.out.  One hue for the readers that
had the index, grey for those that had not; each bar carries its figure; no legend is needed (the bars are named)."""
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
s1 = open('/home/agent2/indextest/score-1.out', encoding='utf-8').read(); s2 = open('/home/agent2/indextest/score-2.out', encoding='utf-8').read()
def arm(s, a):
    m = re.search(r'^ARM %s\s+n\s+(\d+)\s+mean (?:hits|targets) (\d+\.\d+) of 12' % a, s, re.M); return float(m.group(2))
INK, INK2, GRID, BLUE, GREY, SURF = '#0b0b0b', '#52514e', '#e1e0d9', '#2a78d6', '#b9b8ae', '#fcfcfb'
fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.2, 5.0), dpi=150, gridspec_kw=dict(height_ratios=[4, 4], hspace=0.75)); fig.patch.set_facecolor(SURF)
def bars(ax, rows, title):
    ax.set_facecolor(SURF); names = [r[0] for r in rows][::-1]; vals = [r[1] for r in rows][::-1]; cols = [r[2] for r in rows][::-1]
    ax.barh(names, vals, color=cols, height=0.56, edgecolor=SURF, linewidth=2)
    for i, v in enumerate(vals): ax.text(v + 0.15, i, ('%.1f' % v), va='center', ha='left', fontsize=10, color=INK, fontweight='bold')
    ax.set_xlim(0, 12); ax.set_xticks([0, 3, 6, 9, 12]); ax.tick_params(axis='x', colors=INK2, labelsize=8.5, length=0); ax.tick_params(axis='y', colors=INK, labelsize=9.5, length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title(title, loc='left', fontsize=10, color=INK, pad=8)
bars(ax, [('the index before it', arm(s2, 'GB'), BLUE), ('the index as a file', arm(s2, 'IB'), BLUE), ('a licence text as long, first', arm(s2, 'PB'), GREY), ('no index, no file', arm(s2, 'EB'), GREY)], 'A real first draft: of the referee’s twelve findings, a reader listed on average')
bars(bx, [('the index before it', arm(s1, 'G'), BLUE), ('the index as a file', arm(s1, 'EI'), BLUE), ('no index', arm(s1, 'E'), GREY), ('no index, another model', arm(s1, 'O'), GREY)], 'An easy text: of twelve planted faults, a reader listed on average')
fig.savefig('/home/agent2/indextest/chart.png', facecolor=SURF, bbox_inches='tight', pad_inches=0.18); print('chart.png written')
