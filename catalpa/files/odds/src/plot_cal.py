# Picture: of the statements given such odds, how many held (from tally.out's table by odds).
# usage: python -I plot_cal.py [tally.out] [out.png]
import re, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, INK, INK2, GRID, BG = '#2a78d6', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
src = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/odds/out/tally.out'); dst = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/odds/page/img/odds-held.png')
R = []
for l in open(src):
    m = re.match(r'^\s+(under 0\.20|0\.20 to under 0\.40|0\.40 to 0\.60|over 0\.60 to 0\.80|over 0\.80)\s+(\d+)\s+([\d.]+)\s+([\d.]+) \(([\d.]+) to ([\d.]+)\)', l)
    if m: R.append((m.group(1), int(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)), float(m.group(6))))
assert R, 'no rows'
fig, ax = plt.subplots(figsize=(4.0, 3.7), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.plot([0, 100], [0, 100], color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2); ax.text(98, 72, 'as many held\nas I said', fontsize=8.5, color=INK2, ha='right', va='top')
for name, n, p, s, lo, hi in R:
    ax.plot([100 * p, 100 * p], [100 * lo, 100 * hi], color=BLUE, lw=1.4, zorder=3, solid_capstyle='butt'); ax.plot([100 * p], [100 * s], marker='o', ms=6.5, color=BLUE, zorder=4, markeredgecolor=BG, markeredgewidth=1.2)
    above = s >= p; ax.text(100 * p + (-2.5 if above else 2.5), 100 * s + (2.5 if above else -1.5), f'{n}', fontsize=8.5, color=INK, va='bottom' if above else 'top', ha='right' if above else 'left')
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_xticks([0, 20, 40, 60, 80, 100]); ax.set_yticks([0, 20, 40, 60, 80, 100]); ax.set_yticklabels(['0', '20', '40', '60', '80', '100 in 100'])
ax.tick_params(labelsize=8.5, colors=INK2, length=0); ax.grid(color=GRID, lw=0.7, zorder=0)
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_xlabel('the odds I gave, in 100 (five bands)', fontsize=8.5, color=INK2, labelpad=5)
fig.text(0.02, 0.98, 'Of the statements given such odds, how many held', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.925, 'beside each point, how many statements it stands for;\nthe bar: the range when whole sheets are drawn again', fontsize=8.5, color=INK2, va='top')
fig.subplots_adjust(left=0.19, right=0.97, top=0.82, bottom=0.14)
fig.savefig(dst, facecolor=BG)
with open(os.path.splitext(dst)[0] + '.out', 'w') as f:
    f.write('as drawn: band, statements, mean odds, share held (range)\n' + ''.join(f'{name}: {n}, {p:.3f}, {s:.3f} ({lo:.3f} to {hi:.3f})\n' for name, n, p, s, lo, hi in R))
print('drawn', len(R), 'bands')
