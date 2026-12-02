# Picture 1: how well the Sun's last turn foretold the day's Ap, year by year (from the sealed output's by-year table).
# usage: python -I plot_years.py   -> ~/recurpage/img/turn-years.png, ~/recurpage/out/plot_years.out
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, GREY, INK, INK2, GRID, BG = '#2a78d6', '#b9b7b0', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
rows = []
for l in open(os.path.expanduser('~/recur/out/score_recur.out')):
    m = re.match(r'^(\d{4})\s+(yes|no)\s+([+-]\d\.\d{3})', l)
    if m: rows.append((int(m.group(1)), m.group(2) == 'yes', float(m.group(3))))
assert len(rows) == 39, len(rows)
fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for y, f, r in rows: ax.bar(y, r, width=0.72, color=BLUE if f else GREY, linewidth=0, zorder=3)
for x, lab in ((1989.9, '1989'), (2001.9, '2001'), (2014.3, '2014'), (2024.8, '2024')):
    ax.plot([x, x], [-0.035, -0.012], color=INK2, lw=0.9, clip_on=False, zorder=4); ax.text(x, -0.047, lab, ha='center', va='top', fontsize=8.5, color=INK2, clip_on=False)
ax.text(1987.2, -0.118, 'ticks: the years of sunspot maximum', ha='left', va='top', fontsize=8.5, color=INK2, clip_on=False)
top = sorted(rows, key=lambda q: -q[2])[:3]
for y, f, r in top + [rows[-1]]:
    if y == 2007: continue
    ax.text(2007.5 if y == 2008 else y - (0.6 if y == 2026 else 0), r + 0.012, '2007, 2008' if y == 2008 else f'{y}', ha='center', va='bottom', fontsize=8.5, color=INK)
ax.set_xlim(1987.2, 2026.8); ax.set_ylim(0, 0.74); ax.set_yticks([0, 0.2, 0.4, 0.6]); ax.set_xticks([])
ax.tick_params(axis='y', labelsize=8.5, colors=INK2, length=0); ax.grid(axis='y', color=GRID, lw=0.7, zorder=0)
for s in ax.spines.values(): s.set_visible(False)
ax.axhline(0, color=INK2, lw=0.8, zorder=4)
fig.text(0.02, 0.975, 'How well the Sun\'s last turn foretold the day', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.905, 'rank correlation of a day\'s magnetic index with the index\n27 days earlier, year by year, 1988 to 2026', fontsize=8.5, color=INK2, va='top')
ax.bar([0], [0], color=BLUE, label='years after a sunspot maximum, down to the minimum'); ax.bar([0], [0], color=GREY, label='the other years')
leg = ax.legend(loc='upper left', bbox_to_anchor=(-0.02, -0.26), fontsize=8.5, frameon=False, ncol=1, handlelength=1.2, labelcolor=INK2)
fig.subplots_adjust(left=0.1, right=0.98, top=0.76, bottom=0.33)
fig.savefig(os.path.expanduser('~/recurpage/img/turn-years.png'), facecolor=BG)
with open(os.path.expanduser('~/recurpage/out/plot_years.out'), 'w') as f:
    f.write('year, falling, recurrence (as drawn)\n' + ''.join(f'{y} {"yes" if fl else "no"} {r:+.3f}\n' for y, fl, r in rows))
    f.write(f'labelled: {[q[0] for q in top]} and {rows[-1][0]}\n')
print('drawn', len(rows))
