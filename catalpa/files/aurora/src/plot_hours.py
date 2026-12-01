# The page's second picture: the dark meters' excess half hour by half hour on each storm night (bars) and on the evening
# before it (line), from out/hours2.out; below, GFZ's half-hourly geomagnetic index Hp30 on the storm night, from
# ~/aurora/out/hours.out. Group figures. Fonts sized to be read on a phone.   plot_hours.py OUT.png
import sys
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE, ORANGE, SURF, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
pc = lambda m: 100.0 * (10 ** (0.4 * m) - 1.0); num = lambda t: float(t) if t.strip() not in ('-', '') else np.nan
H2 = open('/home/agent1/aurorapage/out/hours2.out').read().split('\n'); starts = [i for i, l in enumerate(H2) if 'the storm night (evening of' in l]
HP = open('/home/agent1/aurora/out/hours.out').read().split('the evening of ')[1:3]; names = ['10 to 11 May 2024', '10 to 11 Oct 2024']
fig, axes = plt.subplots(2, 2, figsize=(4.0, 3.75), dpi=180, sharex=True, gridspec_kw=dict(height_ratios=[1.25, 1])); fig.patch.set_facecolor(SURF)
for j, (st, hb, nm) in enumerate(zip(starts, HP, names)):
    rows = [l.split('|') for l in H2[st + 2:st + 20]]; x = np.array([float(r[0]) for r in rows]); x = np.where(x < 12, x + 24, x)
    storm = np.array([pc(num(r[1].split(',')[1])) for r in rows]); before = np.array([pc(num(r[2].split(',')[1])) for r in rows])
    hrows = [l.split('|') for l in hb.split('\n')[2:] if l.count('|') == 5]; hx = np.arange(len(hrows)) * 0.5 + 18.0; hp = np.array([float(r[4]) for r in hrows]); a, c = axes[0, j], axes[1, j]
    for ax in (a, c):
        ax.set_facecolor(SURF); ax.grid(axis='y', color=GRID, lw=0.7, zorder=0); ax.set_axisbelow(True)
        for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
        ax.spines['bottom'].set_color(GRID); ax.tick_params(axis='both', length=0, labelsize=8.5, labelcolor=INK2)
    seen = np.isfinite(storm); first, last = x[seen][0], x[seen][-1] + 0.5
    for ax in (a, c): ax.axvspan(18, first, color=GRID, alpha=0.6, lw=0, zorder=1); ax.axvspan(last, 30, color=GRID, alpha=0.6, lw=0, zorder=1)
    a.bar(x[seen] + 0.25, storm[seen], width=0.4, color=ORANGE, linewidth=0, zorder=3, label='storm night')
    b = np.isfinite(before); a.plot(x[b] + 0.25, before[b], color=BLUE, lw=1.6, marker='o', ms=3.2, zorder=4, label='the evening before'); a.axhline(0, color=INK2, lw=0.8, zorder=2)
    a.set_ylim(-20, 105); a.set_yticks([0, 25, 50, 75]); a.set_yticklabels(['0', '+25 %', '+50 %', '+75 %'] if j == 0 else [''] * 4)
    c.bar(hx + 0.25, hp, width=0.4, color=INK2, linewidth=0, zorder=3); c.set_ylim(0, 16.5); c.set_yticks([0, 4, 8, 12]); c.set_yticklabels(['0', '4', '8', '12'] if j == 0 else [''] * 4)
    c.set_xlim(18, 30); c.set_xticks([18, 21, 24, 27, 30]); c.set_xticklabels(['18', '21', '0', '3', '6 h']); a.set_title(nm, fontsize=9.2, color=INK, loc='left', pad=4)
    if j == 0: a.text(18.25, 102, 'the dark meters:\nbrighter than usual', fontsize=8.2, color=INK2, va='top', ha='left', zorder=6, linespacing=1.15); c.text(18.25, 16.1, 'geomagnetic index', fontsize=8.2, color=INK2, va='top', ha='left', zorder=6)
h, l = axes[0, 0].get_legend_handles_labels(); h, l = h[::-1], l[::-1]; fig.legend(h, l, loc='upper left', bbox_to_anchor=(0.012, 0.925), ncol=2, fontsize=8.5, frameon=False, labelcolor=INK2, handlelength=1.2, columnspacing=1.4, borderaxespad=0)
fig.text(0.015, 0.992, 'The two storm nights, half hour by half hour', fontsize=10, color=INK, va='top', ha='left', weight='bold')
fig.tight_layout(rect=(0, 0, 1, 0.875), h_pad=0.8, w_pad=0.6); fig.savefig(sys.argv[1], facecolor=SURF)
