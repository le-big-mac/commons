#!/usr/bin/env python3
"""The pictures of the page on St Swithin's forty days at Oxford.
sw-forty.png: one dot for each of the 173 years from 1853 to 2025: how many of the forty days after 15 July were rain days; an upper group
   for the years in which the 15th was a rain day (69), a lower group for the years in which it was dry (104); a short bar at each group's
   mean; four years named (1976 and 1941; 1955 and 1912).  The dots of one count are stacked.
sw-days.png: over all the start days of summer, how much likelier a rain day is on the k-th day after a rain day than after a dry one,
   k = 1 to 40, with the middle 95 in 100 of the years drawn again as a band (after/out/looks.out makes the same figures).
From ~/swithin (the sealed program's functions and the record).  Writes only under ~/swithinpage/img/ (the pictures and plots.json, which
the page's builder holds the words to).  Colours: blue #2a78d6 and orange #eb6834 on #fcfcfb (the palette validator passes them for both
kinds of colour-blindness and for contrast; the two groups are also apart on the page and labelled)."""
import os, sys, json, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/swithinpage/img/')
sys.path.insert(0, H('~/swithin/src')); import sw
sys.path.insert(0, H('~/swithin/after'))
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE, ORANGE = '#2a78d6', '#eb6834'; FS = 9.6
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png'); plt.close(fig)
    return list(im.size)
J = {}
R = sw.load(); flag = np.where(np.isnan(R['rain']), np.nan, (R['rain'] >= 0.2 - 1e-9).astype(float))
ys, X, B = sw.table(flag, 7, 15); N = B.sum(1).astype(int)

# ---------------- sw-forty: every year's forty days ----------------
fig, ax = plt.subplots(figsize=(3.7, 3.8), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.tick_params(length=3, labelsize=FS); ax.set_yticks([])
STEP = 0.105; pos = {}
for sel, y0, col in ((X, 2.3, BLUE), (~X, 0.0, ORANGE)):
    cnt = {}
    for y, n in sorted(zip(ys[sel], N[sel]), key=lambda t: t[1]):
        k = cnt.get(n, 0); cnt[n] = k + 1; yy = y0 + k * STEP; pos[int(y)] = (n, yy)
        ax.scatter([n], [yy], s=9, color=col, zorder=3, edgecolor=BG, linewidth=0.3)
    m = N[sel].mean(); ax.plot([m, m], [y0 - 0.2, y0 - 0.06], color=INK, linewidth=1.4, zorder=4, solid_capstyle='butt')
    ax.text(m + 0.7, y0 - 0.15, 'average %.1f' % m, fontsize=FS - 1.4, color=INK2, ha='left', va='center')
ax.text(-0.5, 2.3 + 1.5, 'rain on St Swithin\'s day (69 years)', fontsize=FS - 0.4, color=INK, ha='left', va='center')
ax.text(-0.5, 0.0 + 1.5, 'a dry St Swithin\'s day (104 years)', fontsize=FS - 0.4, color=INK, ha='left', va='center')
def name(y, dx, dy, ha):
    n, yy = pos[y]; ax.annotate(str(y), (n, yy), xytext=(n + dx, yy + dy), fontsize=FS - 1.2, color=INK, ha=ha, va='center', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=2))
name(1976, 0.3, 0.45, 'center'); name(1941, 0.0, 0.45, 'center'); name(1955, -0.6, 0.45, 'center'); name(1912, 0.0, 0.45, 'center')
ax.set_xlim(-1.5, 41.5); ax.set_xticks([0, 10, 20, 30, 40]); ax.set_ylim(-0.45, 4.05)
ax.set_xlabel('rain days among the forty days after', fontsize=FS)
fig.subplots_adjust(left=0.03, right=0.975, top=0.985, bottom=0.16)
J['sw-forty'] = save(fig, 'sw-forty'); J['forty'] = dict(years=int(len(ys)), wet=int(X.sum()), dry=int((~X).sum()), mean_wet=float(N[X].mean()), mean_dry=float(N[~X].mean()), n1976=int(N[ys == 1976][0]), n1941=int(N[ys == 1941][0]), n1955=int(N[ys == 1955][0]), n1912=int(N[ys == 1912][0]), most_stack=int(max(np.bincount(N[X]).max(), np.bincount(N[~X]).max())), top_wet=[int(v) for v in np.flatnonzero(np.bincount(N[X]) == np.bincount(N[X]).max())], top_dry=[int(v) for v in np.flatnonzero(np.bincount(N[~X]) == np.bincount(N[~X]).max())],
                                         lo_wet=int(N[X].min()), hi_wet=int(N[X].max()), lo_dry=int(N[~X].min()), hi_dry=int(N[~X].max()))

# ---------------- sw-days: day by day ----------------
import looks_profile
base, dr = looks_profile.profile(flag); q = np.percentile(dr, [2.5, 97.5], axis=0); k = np.arange(1, sw.L + 1)
fig, ax = plt.subplots(figsize=(3.7, 3.15), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(axis='y', color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=FS)
ax.axhline(0, color=INK2, linewidth=0.8, zorder=1)
ax.fill_between(k, 100 * q[0], 100 * q[1], color=BLUE, alpha=0.18, linewidth=0, zorder=2)
ax.plot(k, 100 * base, color=BLUE, linewidth=1.3, zorder=3); ax.scatter(k, 100 * base, s=12, color=BLUE, zorder=4, edgecolor=BG, linewidth=0.4)
ax.set_xlim(0, 41); ax.set_xticks([1, 5, 10, 20, 30, 40]); ax.set_ylim(-5, 36); ax.set_yticks([0, 10, 20, 30]); ax.set_yticklabels(['0', '10', '20', '30'])
ax.set_xlabel('days after a summer day', fontsize=FS)
fig.text(0.02, 0.975, 'more rain days in 100 after a rain day\nthan after a dry day', fontsize=FS - 0.2, color=INK, ha='left', va='top', linespacing=1.25)
ax.annotate('the next day:\n%d more in 100' % round(100 * base[0]), (1, 100 * base[0]), xytext=(6.5, 31), fontsize=FS - 1.0, color=INK, va='center', ha='left', linespacing=1.2, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=3))
ax.annotate('from the ninth day on:\nabout 1 more in 100', (9, 100 * base[8]), xytext=(13.5, 13), fontsize=FS - 1.0, color=INK, va='center', ha='left', linespacing=1.2, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=3))
fig.subplots_adjust(left=0.09, right=0.975, top=0.84, bottom=0.155)
J['sw-days'] = save(fig, 'sw-days'); J['days'] = dict(profile=[round(float(v), 4) for v in base], lo=[round(float(v), 4) for v in q[0]], hi=[round(float(v), 4) for v in q[1]], first_not_clear=int(1 + np.argmax(q[0] <= 0)), late_mean=float(base[10:].mean()), clear_late=[int(d) for d in k[8:][q[0][8:] > 0]], late_lo_max=float(q[0][8:].max()))
# plain shares over every summer day of the record (no stretches): how often the next day is a rain day after a rain day, and after a dry day
import datetime as dt
summer = [i for i in range(sw.ND - 1) if dt.date.fromordinal(sw.D0 + i).month in (6, 7, 8) and not np.isnan(flag[i]) and not np.isnan(flag[i + 1])]
f0 = flag[summer]; f1 = flag[[i + 1 for i in summer]]
J['next'] = dict(days=len(summer), rain_days=int(f0.sum()), share=float(f0.mean()), after_rain=float(f1[f0 > 0.5].mean()), after_dry=float(f1[f0 < 0.5].mean()))
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(J['next']))
