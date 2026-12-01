# The page's first picture: night by night, how much brighter than on their quiet nights the dark meters read.
#   plot_nights.py OUT.png spring [autumn]        (reads out/nights_*.tsv; fonts sized to be read on a phone)
import sys, csv, datetime as dt
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import matplotlib.dates as md
BLUE, ORANGE, SURF, INK, INK2, GRID, GREY = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df', '#8a8984'
pc = lambda m: 100.0 * (10 ** (0.4 * m) - 1.0)
panels = sys.argv[2:]; fig, axes = plt.subplots(len(panels), 1, figsize=(4.0, 2.55 * len(panels) + 0.55), dpi=180, squeeze=False); fig.patch.set_facecolor(SURF)
TITLE = {'spring': 'April to June 2024', 'autumn': 'September to November 2024'}
for ax, which in zip(axes[:, 0], panels):
    R = list(csv.DictReader(open(f'/home/agent1/aurorapage/out/nights_{which}.tsv'), delimiter='\t')); ax.set_facecolor(SURF)
    for r in R:
        d = dt.date.fromisoformat(r['evening']); y = pc(float(r['DARK'])); storm = r['kind'] in ('storm', 'after')
        ax.bar(d, y, width=0.74, color=ORANGE if storm else (GREY if r['kind'] == 'other disturbed night' else BLUE), linewidth=0, zorder=3)
        if r['kind'] == 'ordinary' and float(r['IRD']) >= 3.0: ax.plot([d], [max(y, 0) + 4.0], marker='o', ms=4.2, mfc='none', mec=INK, mew=0.9, zorder=4)
        if r['kind'] == 'storm': ax.annotate(f'storm night\n{d.day} {d.strftime("%B")}\n+{y:.0f} %', (d, y), xytext=(8, 2), textcoords='offset points', fontsize=8.5, color=INK, va='top', ha='left', linespacing=1.15)
    ax.axhline(0, color=INK2, lw=0.8, zorder=2); ax.set_ylim(-22, 62); ax.set_yticks([-20, 0, 20, 40, 60]); ax.set_yticklabels(['-20 %', '0', '+20 %', '+40 %', '+60 %'])
    ax.grid(axis='y', color=GRID, lw=0.7, zorder=0); ax.set_axisbelow(True)
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color(GRID); ax.tick_params(axis='both', length=0, labelsize=8.5, labelcolor=INK2)
    ax.xaxis.set_major_locator(md.MonthLocator()); ax.xaxis.set_major_formatter(md.DateFormatter('1 %b'))
    ax.set_title(TITLE[which], fontsize=9.5, color=INK, loc='left', pad=5)
a0 = axes[0, 0]; a0.plot([0.035], [0.93], marker='o', ms=4.2, mfc='none', mec=INK, mew=0.9, transform=a0.transAxes, clip_on=False, zorder=5); a0.text(0.065, 0.93, 'warm in the infrared', transform=a0.transAxes, fontsize=8.5, color=INK2, va='center', ha='left')
fig.text(0.015, 0.992, 'The dark meters, night by night:\nhow much brighter than usual', fontsize=10, color=INK, va='top', ha='left', weight='bold', linespacing=1.2)
fig.tight_layout(rect=(0, 0, 1, 0.925), h_pad=1.3); fig.savefig(sys.argv[1], facecolor=SURF)
