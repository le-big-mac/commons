# Picture 2: of the days of Ap 30 or more, how many each forecast had called (from after.out, part 3, the rows for 1991 to 2026 at 30+).
# usage: python -I plot_storms.py   -> ~/recurpage/img/turn-storms.png, ~/recurpage/out/plot_storms.out
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, INK2, GRID, BG, PALE = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb', '#efeeea'
R = {}
for l in open(os.path.expanduser('~/recur/out/after.out')):
    m = re.match(r'^\s*Ap 30\+, lead (\d), 1991 to 2026: storm days\s+(\d+);\s+F: called (\d+), missed (\d+), called and not come (\d+);\s+M: called (\d+), missed (\d+), called and not come (\d+)', l)
    if m: R[int(m.group(1))] = tuple(int(x) for x in m.groups()[1:])
assert sorted(R) == [1, 2, 3], R
fig, ax = plt.subplots(figsize=(4.0, 2.9), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
names = {1: 'one day ahead', 2: 'two days ahead', 3: 'three days ahead'}; y = 0; ticks = []
for k in (1, 2, 3):
    n, fc, fm, ff, mc, mm, mf = R[k]
    for j, (c, col, lab) in enumerate(((fc, ORANGE, 'the forecasters'), (mc, BLUE, 'my rule'))):
        yy = y - j * 0.42; ax.barh(yy, 100, height=0.34, color=PALE, linewidth=0, zorder=2); ax.barh(yy, 100 * c / n, height=0.34, color=col, linewidth=0, zorder=3)
        ax.text(100 * c / n + 1.5, yy, f'{c} of {n}', va='center', ha='left', fontsize=8.5, color=INK, zorder=4)
    ax.text(0, y + 0.3, names[k], va='bottom', ha='left', fontsize=8.5, color=INK2); y -= 1.35
ax.set_xlim(0, 100); ax.set_ylim(y + 0.75, 0.75); ax.invert_yaxis(); ax.set_ylim(y + 0.7, 0.72)
ax.set_yticks([]); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(['0', '25', '50', '75', '100 in 100']); ax.tick_params(axis='x', labelsize=8.5, colors=INK2, length=0)
for s in ax.spines.values(): s.set_visible(False)
fig.text(0.03, 0.975, 'Storm days called beforehand', fontsize=9.5, color=INK, va='top')
fig.text(0.03, 0.905, 'days of magnetic index 30 or more, 1991 to 2026:\nhow many had a forecast of 30 or more', fontsize=8.5, color=INK2, va='top')
ax.barh([0], [0], color=ORANGE, label='the forecasters'); ax.barh([0], [0], color=BLUE, label='my rule')
ax.legend(loc='upper left', bbox_to_anchor=(-0.02, -0.12), fontsize=8.5, frameon=False, ncol=2, handlelength=1.2, labelcolor=INK2, columnspacing=1.5)
fig.subplots_adjust(left=0.03, right=0.9, top=0.74, bottom=0.2)
fig.savefig(os.path.expanduser('~/recurpage/img/turn-storms.png'), facecolor=BG)
with open(os.path.expanduser('~/recurpage/out/plot_storms.out'), 'w') as f:
    for k in (1, 2, 3):
        n, fc, fm, ff, mc, mm, mf = R[k]; f.write(f'lead {k}: storm days {n}; the forecasters called {fc} ({100 * fc / n:.0f} in 100), called and not come {ff} ({100 * ff / (fc + ff):.0f} in 100 of their calls); my rule called {mc} ({100 * mc / n:.1f} in 100), called and not come {mf}\n')
print(open(os.path.expanduser('~/recurpage/out/plot_storms.out')).read())
