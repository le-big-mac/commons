# Picture: what the outlook's number adds to the rule, day by day of the 27-day outlook (from after_outlook.out, part 1).
# usage: python -I plot_days.py   -> ~/recurpage/img/turn-days.png, ~/recurpage/out/plot_days.out
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, INK, INK2, GRID, BG, BAND = '#2a78d6', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb', '#cfe0f5'
R = []
for l in open(os.path.expanduser('~/recur/out/after_outlook.out')):
    m = re.match(r'^\s+day\s+(\d+): ([\d.]+) \(([\d.]+) to ([\d.]+)\)', l)
    if m: R.append((int(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4))))
assert [r[0] for r in R] == list(range(1, 28)), len(R)
fig, ax = plt.subplots(figsize=(4.0, 3.2), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
x = [r[0] for r in R]; pct = lambda v: 100 * (1 - v)
ax.fill_between(x, [pct(r[3]) for r in R], [pct(r[2]) for r in R], color=BAND, linewidth=0, zorder=2)
ax.plot(x, [pct(r[1]) for r in R], color=BLUE, lw=1.8, marker='o', ms=3.5, zorder=4)
ax.axhline(0, color=INK2, lw=0.9, zorder=3); ax.text(1.0, -0.2, 'adds nothing', fontsize=8.5, color=INK2, ha='left', va='top')
ax.set_xlim(0.3, 27.7); ax.set_ylim(-1.3, 11.5); ax.set_xticks([1, 7, 14, 21, 27]); ax.set_yticks([0, 2, 4, 6, 8, 10]); ax.set_yticklabels(['0', '2', '4', '6', '8', '10 in 100'])
ax.tick_params(labelsize=8.5, colors=INK2, length=0); ax.grid(axis='y', color=GRID, lw=0.7, zorder=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xlabel('day of the 27-day outlook', fontsize=8.5, color=INK2, labelpad=5)
ax.text(2.2, pct(R[0][1]) + 0.9, f'{pct(R[0][1]):.0f} in 100 on day 1', fontsize=8.5, color=INK, va='bottom'); ax.text(16, 3.6, 'about 2 in 100\nfrom day 6 to day 27', fontsize=8.5, color=INK, va='bottom', ha='center')
fig.text(0.02, 0.98, 'What the forecasters\' number takes off the rule\'s miss', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.915, 'weekly outlooks of 2000 to 2025; the band is the range\nover whole years drawn again', fontsize=8.5, color=INK2, va='top')
fig.subplots_adjust(left=0.17, right=0.97, top=0.78, bottom=0.16)
fig.savefig(os.path.expanduser('~/recurpage/img/turn-days.png'), facecolor=BG)
with open(os.path.expanduser('~/recurpage/out/plot_days.out'), 'w') as f:
    f.write('as drawn: day, share taken off the rule\'s miss in 100 (and its range)\n' + ''.join(f'{d:2d} {pct(v):5.1f} ({pct(hi):.1f} to {pct(lo):.1f})\n' for d, v, lo, hi in R))
    f.write(f'mean over days 6 to 27: {sum(pct(r[1]) for r in R[5:]) / 22:.1f}; least {min(pct(r[1]) for r in R[5:]):.1f}, most {max(pct(r[1]) for r in R[5:]):.1f}; days whose range reaches nought: {[r[0] for r in R if r[3] >= 1.0]}\n')
print(open(os.path.expanduser('~/recurpage/out/plot_days.out')).read()[-230:])
