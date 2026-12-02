# Picture: what followed each number the forecasters printed two days ahead, up to 2005 and since (from after.out, part 13, its last table).
# usage: python -I plot_printed.py   -> ~/recurpage/img/turn-printed.png, ~/recurpage/out/plot_printed.out
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
R = []
pat = r'(\d{4}) to (\d{4}):\s+(\d+) days, printed\s+([\d.]+), followed\s+([\d.]+) \(middle\s+([\d.]+)\)'
for l in open(os.path.expanduser('~/recur/out/after.out')):
    if re.match(r'^\s+printed\s+\d+ to\s+\d+:\s+1991 to 2005:', l):
        a, b = re.findall(pat, l); R.append((tuple(float(x) for x in a[2:]), tuple(float(x) for x in b[2:])))
assert len(R) == 8, len(R)
fig, ax = plt.subplots(figsize=(4.0, 3.6), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.plot([0, 58], [0, 58], color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2); ax.text(43.5, 46.5, 'what followed\n= the number printed', fontsize=8.5, color=INK2, ha='right', va='bottom')
ax.plot([r[0][1] for r in R], [r[0][2] for r in R], color=BLUE, lw=1.6, marker='o', ms=5, zorder=4, label='1991 to 2005'); ax.plot([r[1][1] for r in R], [r[1][2] for r in R], color=ORANGE, lw=1.6, marker='s', ms=4.5, zorder=3, label='2006 to 2026')
ax.text(56.5, R[-1][0][2] - 3.0, 'up to\n2005', color=INK, fontsize=8.5, va='top', ha='right', linespacing=1.0); ax.text(56.5, R[-1][1][2] - 3.0, 'since\n2006', color=INK, fontsize=8.5, va='top', ha='right', linespacing=1.0)
ax.set_xlim(0, 58); ax.set_ylim(0, 58); ax.set_xticks([5, 10, 15, 20, 28, 54]); ax.set_yticks([0, 10, 20, 30, 40, 50])
ax.tick_params(labelsize=8.5, colors=INK2, length=0); ax.grid(color=GRID, lw=0.7, zorder=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xlabel('the number printed for the day after tomorrow', fontsize=8.5, color=INK2, labelpad=5)
fig.text(0.02, 0.98, 'What followed each number the forecasters printed', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.925, 'average of the magnetic index two days later', fontsize=8.5, color=INK2, va='top')
ax.legend(loc='upper left', bbox_to_anchor=(-0.02, -0.19), fontsize=8.5, frameon=False, ncol=2, handlelength=1.6, labelcolor=INK2, columnspacing=1.5)
fig.subplots_adjust(left=0.1, right=0.98, top=0.87, bottom=0.25)
fig.savefig(os.path.expanduser('~/recurpage/img/turn-printed.png'), facecolor=BG)
with open(os.path.expanduser('~/recurpage/out/plot_printed.out'), 'w') as f:
    f.write('as drawn. 1991 to 2005: days, mean printed, average of what followed, middle | 2006 to 2026: the same\n' + ''.join(f'{int(a[0]):5d} {a[1]:6.1f} {a[2]:6.1f} {a[3]:5.1f} | {int(b[0]):5d} {b[1]:6.1f} {b[2]:6.1f} {b[3]:5.1f}\n' for a, b in R))
print(open(os.path.expanduser('~/recurpage/out/plot_printed.out')).read())
