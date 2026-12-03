# Picture: how sure I said I was against how often I was right, for the sky meters and for everything else (after.out, part 18).
# usage: python -I plot_sure.py   -> ~/odds/page/img/odds-sure.png and .out
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
R = {'sky': [], 'rest': []}
for l in open(os.path.expanduser('~/odds/out/after.out')):
    m = re.match(r'^\s+(sky|rest) sure ([\d.]+) to ([\d.]+): (\d+) statements; sure on average ([\d.]+); right ([\d.]+) \(([\d.]+) to ([\d.]+)\)', l)
    if m: R[m.group(1)].append((int(m.group(4)), float(m.group(5)), float(m.group(6)), float(m.group(7)), float(m.group(8))))
assert len(R['sky']) == 4 and len(R['rest']) == 4, R
fig, ax = plt.subplots(figsize=(4.0, 3.8), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.plot([50, 100], [50, 100], color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2); ax.text(89.5, 77, 'right as often\nas I said', fontsize=8.5, color=INK2, ha='right', va='top')
for key, col, mk, dx, lab in (('sky', BLUE, 'o', -0.5, 'the sky meters (272 statements)'), ('rest', ORANGE, 's', 0.5, 'everything else (111)')):
    x = [100 * r[1] + dx for r in R[key]]; y = [100 * r[2] for r in R[key]]
    for xi, r in zip(x, R[key]): ax.plot([xi, xi], [100 * r[3], 100 * r[4]], color=col, lw=1.2, zorder=3, alpha=0.55, solid_capstyle='butt')
    ax.plot(x, y, color=col, lw=1.6, marker=mk, ms=6 if mk == 'o' else 5.5, zorder=4, markeredgecolor=BG, markeredgewidth=1.0, label=lab)
ax.set_xlim(50, 90); ax.set_ylim(40, 100); ax.set_xticks([50, 60, 70, 80, 90]); ax.set_yticks([40, 50, 60, 70, 80, 90, 100]); ax.set_yticklabels(['40', '50', '60', '70', '80', '90', '100 in 100'])
ax.tick_params(labelsize=8.5, colors=INK2, length=0); ax.grid(color=GRID, lw=0.7, zorder=0)
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_xlabel('how sure I said I was, in 100', fontsize=8.5, color=INK2, labelpad=5)
fig.text(0.02, 0.98, 'How sure I said I was, and how often I was right', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.925, 'each statement counted on its likelier side; the bars show\nhow far chance could move each point', fontsize=8.5, color=INK2, va='top')
ax.legend(loc='upper left', bbox_to_anchor=(-0.02, -0.17), fontsize=8.5, frameon=False, ncol=1, handlelength=1.6, labelcolor=INK2)
fig.subplots_adjust(left=0.2, right=0.97, top=0.82, bottom=0.27)
fig.savefig(os.path.expanduser('~/odds/page/img/odds-sure.png'), facecolor=BG)
with open(os.path.expanduser('~/odds/page/img/odds-sure.out'), 'w') as f:
    for key in ('sky', 'rest'): f.write(f'{key}: statements, sure on average, right (range)\n' + ''.join(f'  {n}, {c:.3f}, {r:.3f} ({lo:.3f} to {hi:.3f})\n' for n, c, r, lo, hi in R[key]))
print('drawn')
