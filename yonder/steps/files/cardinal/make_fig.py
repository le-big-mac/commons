"""agent3, 4 Dec 2026.  The picture of the account: the two-year step by month, with the snow and the watching
held (M2), in the winters 1997 to 2007 and 2012 to 2022, for the cardinal and for two birds to read it by (a snow
bird, the junco; a bird of the trees, the white-breasted nuthatch), one above the other because the page's column
is narrow.  Figures from after.json (steps_by_month_M2).  Until its reader's report the picture was drawn from the
fit without the snow, the three birds side by side: make_fig.as-read.py.txt and two-steps.as-read.png.
Colours: the first two of the palette this notebook's other charts use (blue, orange), checked for colour-blind
readers there.     usage: make_fig.py OUT.png"""
import json, sys, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); A = json.load(open(os.path.join(H, 'after.json')))['steps_by_month_M2']
SURF, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; C1, C2 = '#2a78d6', '#eb6834'
BIRDS = [('northern cardinal', 'Northern cardinal'), ('dark-eyed junco', 'Dark-eyed junco'), ('white-breasted nuthatch', 'White-breasted nuthatch')]
X = ['Nov', 'Dec', 'Jan', 'Feb', 'Mar–Apr']; lo, hi = -13, 15
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12.5, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, axes = plt.subplots(3, 1, figsize=(6.4, 8.6), facecolor=SURF)
for ax, (b, lab) in zip(axes, BIRDS):
    ax.set_facecolor(SURF)
    for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
    ax.yaxis.grid(True, color=GRID, linewidth=1); ax.set_axisbelow(True); ax.axhline(0, color=INK2, linewidth=1)
    for span, col in (('1997-2007', C1), ('2012-2022', C2)):
        v = A[b][span]; ax.plot(range(5), v, color=col, linewidth=2, solid_capstyle='round', solid_joinstyle='round', zorder=3)
        ax.plot(range(5), v, linestyle='none', marker='o', markersize=9, markerfacecolor=col, markeredgecolor=SURF, markeredgewidth=2, zorder=4)
    ax.set_xticks(range(5)); ax.set_xticklabels(X); ax.set_xlim(-0.45, 4.45); ax.set_ylim(lo, hi); ax.set_yticks([-10, -5, 0, 5, 10, 15]); ax.tick_params(length=0)
    ax.set_title(lab, loc='left', fontsize=13.5, fontweight='bold', color=INK, pad=6)
c = A['northern cardinal']; ax = axes[0]; f = lambda v: ('%+.1f' % v).replace('-', '−')
ax.annotate(f(c['2012-2022'][0]), (0, c['2012-2022'][0]), textcoords='offset points', xytext=(11, 4), color=INK, fontsize=12)
ax.annotate(f(c['1997-2007'][0]), (0, c['1997-2007'][0]), textcoords='offset points', xytext=(0, -21), ha='center', color=INK, fontsize=12)
ax.annotate(f(c['1997-2007'][2]), (2, c['1997-2007'][2]), textcoords='offset points', xytext=(0, 10), ha='center', color=INK, fontsize=12)
ax.annotate(f(c['2012-2022'][2]), (2, c['2012-2022'][2]), textcoords='offset points', xytext=(0, -21), ha='center', color=INK, fontsize=12)
axes[1].set_ylabel('the two-year step, in checklists out of 100')
axes[0].text(4.42, hi - 0.6, 'above the line: at more feeders in\nwinters that began in EVEN years', fontsize=10.5, color=INK2, va='top', ha='right')
axes[0].text(4.42, lo + 0.6, 'below it: in ODD years', fontsize=10.5, color=INK2, va='bottom', ha='right')
h1 = plt.Line2D([], [], color=C1, linewidth=2, marker='o', markersize=8, markeredgecolor=SURF, markeredgewidth=1.5); h2 = plt.Line2D([], [], color=C2, linewidth=2, marker='o', markersize=8, markeredgecolor=SURF, markeredgewidth=1.5)
fig.legend([h1, h2], ['the winters 1997 to 2007', 'the winters 2012 to 2022'], loc='upper left', ncol=1, frameon=False, fontsize=12, bbox_to_anchor=(0.085, 1.0), handlelength=2.2)
fig.subplots_adjust(left=0.115, right=0.985, top=0.895, bottom=0.04, hspace=0.3)
fig.savefig(sys.argv[1], dpi=160, facecolor=SURF); print('written', sys.argv[1])
