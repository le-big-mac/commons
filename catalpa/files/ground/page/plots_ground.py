# The two pictures of the ground page, each with a record of what it draws.   python -I plots_ground.py  -> page/img/ground-squares.png, ground-fall.png and their .out files
import sys, os, io, csv, math, contextlib, collections
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
D = os.path.expanduser('~/orient/'); BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
# ---------------- 1. the 186 one-degree squares of line G13: churches on flat sites against churches on sloping sites
R = list(csv.DictReader(open(D + 'ground/after/squares-g13.tsv'), delimiter='\t')); x = np.array([float(r['flat']) for r in R]); y = np.array([float(r['sloping']) for r in R]); r_ = float(np.corrcoef(x, y)[0, 1]); assert len(R) == 186 and abs(r_ - 0.781) < 0.0006
X0, X1, Y0, Y1 = -47.0, 39.0, -15.0, 32.0; assert x.min() > X0 and x.max() < X1 and y.min() > Y0 and y.max() < Y1          # every dot is inside the frame
fig = plt.figure(figsize=(4.0, 3.2), dpi=180); fig.patch.set_facecolor(BG); wax = 0.80; hax = wax * 4.0 * (Y1 - Y0) / (X1 - X0) / 3.2; ax = fig.add_axes([0.185, 0.135, wax, hax]); ax.set_facecolor(BG)
ax.plot([Y0, Y1], [Y0, Y1], color=INK2, lw=0.8, ls=(0, (3, 2)), zorder=1); ax.axhline(0, color=GRID, lw=0.6, zorder=0); ax.axvline(0, color=GRID, lw=0.6, zorder=0)
ax.plot(x, y, 'o', color=BLUE, ms=3.6, markeredgecolor=BG, markeredgewidth=0.5, zorder=3)
ax.text(11.0, -8.6, 'dashed: the same\ndirection on both', fontsize=8.5, color=INK2, ha='left', va='top', linespacing=1.25)
ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_xticks([-40, -20, 0, 20]); ax.set_xticklabels(['40 south', '20 south', 'east', '20 north'], fontsize=8.5, color=INK2); ax.set_yticks([-10, 0, 10, 20, 30]); ax.set_yticklabels(['10 south', 'east', '10 north', '20 north', '30 north'], fontsize=8.5, color=INK2); ax.tick_params(length=0)
for s_ in ('top', 'right', 'left', 'bottom'): ax.spines[s_].set_visible(False)
ax.set_xlabel('across: its churches on level ground', fontsize=8.5, color=INK2, labelpad=3); ax.text(X0 + 1.0, Y1 - 0.5, 'up: its churches\non sloping ground', fontsize=8.5, color=INK2, ha='left', va='top', linespacing=1.25)
fig.text(0.02, 0.975, 'Regions keep their direction on level ground', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.905, 'Each dot is a square of the map one degree across: the middle', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.845, 'direction of its churches on level sites and on sloping ones.', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/ground-squares.png', facecolor=BG); plt.close(fig)
far = sorted(zip(x, y), key=lambda v: -abs(v[0] - v[1]))[:4]
open(D + 'page/img/ground-squares.out', 'w').write(f'dots drawn: {len(R)} one-degree squares that have 80 flat sites (slope under 2 in 100) and 80 sites of 3 in 100 or more (line G13 of the sealed sheet)\nthe two offsets go together at {r_:+.3f} (sealed output: +0.781)\n'
    f'flat-site offsets from {x.min():+.1f} to {x.max():+.1f}; sloping-site offsets from {y.min():+.1f} to {y.max():+.1f}; all inside the frame ({X0:.0f} to {X1:.0f}, {Y0:.0f} to {Y1:.0f})\nmiddle of sloping less flat: {np.median(y - x):+.2f} degrees; within 5 degrees of each other: {int((np.abs(y - x) <= 5).sum())} of {len(R)}; within 10: {int((np.abs(y - x) <= 10).sum())}\n'
    'the four dots furthest from the dashed line (flat, sloping): ' + '; '.join(f'{a:+.1f}, {b:+.1f}' for a, b in far) + '\n   where they are, and how many of their churches lie near east, is in ground/after/look6.out, part 1 (the squares at 44 north 11 east, 45 north 13 east, 46 north 13 east and 44 north 10 east: the plains of northern Italy)\n'
    f'dots with both offsets between east and 15 degrees north of east: {int(((x >= 0) & (x <= 15) & (y >= 0) & (y <= 15)).sum())} of {len(R)}\n')
L6 = open(D + 'ground/after/look6.out', encoding='utf-8').read()
for a_, b_ in far: assert f'level {a_:+.1f} on' in L6 and f'sloping {b_:+.1f} on' in L6, (a_, b_)          # the four named in look6 are the four furthest here
# ---------------- 2. the turning of a church by the fall of its ground to the east, and to the north (after-look 4)
src = open(D + 'ground/after/look3.py', encoding='utf-8').read(); head = src[:src.index("print('\\n1. THE SEALED LINES")]; sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()): exec(head)
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dmn = lambda v: v - (np.bincount(inv, v) / cn_)[inv]; res = dmn(dn[use]); fe = -100 * gx[use]; fnn = -100 * gy[use]          # the ground's fall toward the east and toward the north, in 100
E = [-1e9, -10, -5, -2, 2, 5, 10, 1e9]; LAB = ['10 or\nmore', '5 to\n10', '2 to\n5', 'under\n2', '2 to\n5', '5 to\n10', '10 or\nmore']; rec = []; vals = {}
for nm, v in (('east', fe), ('north', fnn)):
    vals[nm] = []
    for a_, b_ in zip(E[:-1], E[1:]):
        k = (v >= a_) & (v < b_); m_, se_ = float(res[k].mean()), float(res[k].std() / math.sqrt(k.sum())); vals[nm].append((m_, se_, int(k.sum()))); rec.append(f'   fall toward the {nm} of {a_:g} to {b_:g} in 100: {int(k.sum())} outlines; mean axis {m_:+.2f} degrees north of the square\'s mean (s.e. {se_:.2f})')
fig = plt.figure(figsize=(4.0, 3.3), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.14, 0.215, 0.84, 0.515]); ax.set_facecolor(BG); xs = np.arange(7)
ax.axhline(0, color=INK2, lw=0.7, zorder=1)
YB, YT = -3.6, 3.1; top = -9.0; bot = 9.0
for nm, col in (('north', ORANGE), ('east', BLUE)):
    m_ = np.array([v[0] for v in vals[nm]]); se_ = np.array([v[1] for v in vals[nm]]); zo = 3 if nm == 'north' else 5; top = max(top, float((m_ + 2 * se_).max())); bot = min(bot, float((m_ - 2 * se_).min()))
    for xx, mm, ee in zip(xs, m_, se_): ax.plot([xx, xx], [mm - 2 * ee, mm + 2 * ee], color=col, lw=1.3, solid_capstyle='butt', zorder=zo)
    ax.plot(xs, m_, color=col, lw=2, zorder=zo); ax.plot(xs, m_, 'o', color=col, ms=6, markeredgecolor=BG, markeredgewidth=1.3, zorder=zo + 1)
assert top < YT and bot > YB          # every point and every bar is inside the frame
ax.plot([-0.3, 0.05], [2.62, 2.62], color=BLUE, lw=2, zorder=6); ax.text(0.2, 2.62, 'the churches sorted by the\neast-west fall of their ground', fontsize=8.5, color=INK, ha='left', va='center', linespacing=1.2, zorder=6)
ax.plot([2.75, 3.1], [-2.25, -2.25], color=ORANGE, lw=2, zorder=6); ax.text(3.25, -2.25, 'the same churches by\nthe north-south fall', fontsize=8.5, color=INK, ha='left', va='center', linespacing=1.2, zorder=6)
ax.set_xlim(-0.45, 6.45); ax.set_ylim(YB, YT); ax.set_xticks(xs); ax.set_xticklabels(LAB, fontsize=8.5, color=INK2, linespacing=1.1); ax.set_yticks([-3, -2, -1, 0, 1, 2]); ax.set_yticklabels(['3 south', '2', '1', '0', '1', '2 north'], fontsize=8.5, color=INK2); ax.tick_params(length=0)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.14, 0.05, '\u2190 falls west (or south)', fontsize=8.5, color=INK2, ha='left', va='center'); fig.text(0.98, 0.05, 'falls east (or north) \u2192', fontsize=8.5, color=INK2, ha='right', va='center'); fig.text(0.56, 0.05, 'in 100', fontsize=8.5, color=INK2, ha='center', va='center')
fig.text(0.02, 0.975, 'A church\'s direction goes with the east-west fall', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.905, 'How far churches point north or south of the others in their', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.845, 'part of the map, in degrees, by the fall of their ground.', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.785, 'Bars: twice the standard error.', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/ground-fall.png', facecolor=BG); plt.close(fig)
open(D + 'page/img/ground-fall.out', 'w').write(f'outlines drawn: {int(use.sum())} (the sealed fit\'s: within 45 degrees of their half-degree square\'s own direction, in squares of 30 or more); the axis less its square\'s mean; no fit\n' + '\n'.join(rec) + f'\nthe highest end of a bar {top:+.2f}, the lowest {bot:+.2f}; frame {YB} to {YT}\n')
print(open(D + 'page/img/ground-squares.out').read()); print(open(D + 'page/img/ground-fall.out').read())
