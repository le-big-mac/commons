#!/usr/bin/env python3
"""The two pictures of the page on Bradley's tables of 1728.
br-year.png: gamma Draconis through his year: the modern curve (as the sealed run fits it, reckoning A) and his fifteen figures "by
observation"; below, each figure less the curve. br-stars.png: for his seven whole swings, the maximum each asks for by the modern
geometry, with half a second either way in his figure, beside his 40 1/2 and today's 40.99.
Writes only under ~/bradleypage/img/ (the pictures and plots.json, which the page's builder holds the words to)."""
import os, sys, json, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/bradleypage/img/')
sys.path.insert(0, H('~/bradley/src'))
import bradley as B
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
D = B.load(); J = {}
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png')
    J[name] = list(im.size)

# ---------- 1. the year of gamma Draconis ----------
T = 'G'; tb = B.Table(T, [r[0] for r in D[T]]); y = [B.SIGN[T] * r[1] for r in D[T]]            # northward; his figures are southward
K, res, co = tb.fit(y, 'A'); c0 = co[0]
st = tb.st; j0 = B.passage(st, 1727, 9, 7); j1 = B.passage(st, 1728, 9, 20); jj = np.linspace(j0, j1, 400)
a0 = sum(B.parts(st, tb.jd[0])[1:]); a1 = sum(B.parts(st, tb.jd[0] + 365.25)[1:])
def curve(j):
    u, mp, nu = B.parts(st, j); return c0 + K * u + (mp + nu - a0 - (a1 - a0) * (j - tb.jd[0]) / 365.25)
cv = np.array([curve(j) for j in jj]); x = lambda j: (np.asarray(j) - j0)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(4.3, 4.7), dpi=250, gridspec_kw={'height_ratios': [2.5, 1.25], 'hspace': 0.16}); fig.patch.set_facecolor(BG)
for a in (ax, bx):
    a.set_facecolor(BG)
    for s_ in ('top', 'right'): a.spines[s_].set_visible(False)
    a.grid(axis='y', color=GRID, linewidth=0.8); a.set_axisbelow(True); a.tick_params(length=3, labelsize=9)
ax.plot(x(jj), -cv, color=BLUE, linewidth=1.8, zorder=2)
ax.scatter(x(tb.jd), [-v for v in y], s=26, color=INK, zorder=3, edgecolor=BG, linewidth=0.9)
ax.set_ylim(43, -4); ax.set_yticks([0, 10, 20, 30, 40]); ax.set_ylabel('seconds of arc south of\nits September place', fontsize=9)
ticks = [(1727, 10, 1, 'Oct'), (1727, 12, 1, 'Dec'), (1728, 2, 1, 'Feb'), (1728, 4, 1, 'Apr'), (1728, 6, 1, 'Jun'), (1728, 8, 1, 'Aug')]
tx = [B.stars.jd_of(yy, mm, dd + B.OS) - j0 for yy, mm, dd, n in ticks]
ax.set_xticks(tx); ax.set_xticklabels([]); ax.set_xlim(-8, x(j1) + 8)
ax.annotate("today's reckoning", xy=(x(jj)[250], -cv[250]), xytext=(232, 36.5), fontsize=9, color=BLUE, ha='left', va='center')
ax.annotate('his fifteen\nobservations', xy=(x(tb.jd)[2], -y[2]), xytext=(18, 31), fontsize=9, color=INK, ha='left', va='center',
            arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.7, shrinkA=1, shrinkB=4))
ax.text(x(tb.jd)[6], 28.5, '7 March:\n39″ south', fontsize=9, color=INK2, ha='center', va='center', linespacing=1.25)
bx.axhline(0, color=BLUE, linewidth=1.4, zorder=2)
bx.scatter(x(tb.jd), [-v for v in res], s=26, color=INK, zorder=3, edgecolor=BG, linewidth=0.9)
bx.set_ylim(2.2, -2.2); bx.set_yticks([-2, -1, 0, 1, 2]); bx.set_yticklabels(['2 north', '1', '0', '1', '2 south']); bx.set_ylabel('observation less\nreckoning', fontsize=9)
bx.set_xticks(tx); bx.set_xticklabels([n for *_, n in ticks]); bx.set_xlim(-8, x(j1) + 8)
bx.text(x(B.stars.jd_of(1727, 11, 1 + B.OS) ), 2.95, '1727', fontsize=9, color=INK2, ha='center', va='top'); bx.text(x(B.stars.jd_of(1728, 5, 1 + B.OS)), 2.95, '1728 (old-style dates)', fontsize=9, color=INK2, ha='center', va='top')
fig.subplots_adjust(left=0.215, right=0.975, top=0.975, bottom=0.115)
save(fig, 'br-year')
J['year'] = dict(K=K, rms=B.rms(res), largest=max(abs(v) for v in res), n=len(y), deepest=max(-v for v in y), north_of_curve=sum(1 for v in res if v > 0), south_of_curve=sum(1 for v in res if v < 0),
                 beyond_one=sum(1 for v in res if abs(v) > 1.0), first=min(-v for v in y))

# ---------- 2. the maximum each star's swing asks for ----------
rows = []
for name, con, obs, words, hismax in [('gamma', 'Dra', 39.0, '', 40.4)] + [r for r in B.LIST if r[0] != 'tau']:
    st = B.star(name, con); a = B.amplitude(st, B.passage(st, 1728, 1, 1)); rows.append((name, con, obs, obs / a, 0.5 / a))
rows.sort(key=lambda r: -r[2])
LAB = {('gamma', 'Dra'): 'gamma Draconis', ('beta', 'Dra'): 'beta Draconis', ('eta', 'UMa'): 'eta Ursae Majoris', ('alpha', 'Cas'): 'alpha Cassiopeiae', ('alpha', 'Per'): 'alpha Persei', ('35', 'Cam'): '35 Camelopardalis', ('alpha', 'Aur'): 'Capella'}
fig, ax = plt.subplots(figsize=(4.3, 3.0), dpi=250); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
TRUE = 2 * B.KMOD
ax.axvline(TRUE, color=BLUE, linewidth=1.8, zorder=1); ax.axvline(40.5, color=INK2, linewidth=1.1, linestyle=(0, (4, 3)), zorder=1)
for i, (name, con, obs, M, half) in enumerate(rows):
    ax.plot([M - half, M + half], [i, i], color=INK2, linewidth=1.3, zorder=2, solid_capstyle='butt')
    ax.scatter([M], [i], s=30, color=INK, zorder=3, edgecolor=BG, linewidth=0.9)
ax.set_yticks(range(len(rows))); ax.set_yticklabels(['%s  %.0f″' % (LAB[(r[0], r[1])], r[2]) for r in rows], fontsize=9); ax.set_ylim(len(rows) - 0.4, -1.25)
ax.tick_params(axis='y', length=0); ax.tick_params(axis='x', length=3, labelsize=9)
ax.set_xlim(38.2, 42.55); ax.set_xticks([38.5, 39, 39.5, 40, 40.5, 41, 41.5, 42, 42.5]); ax.set_xticklabels(['', '39', '', '40', '', '41', '', '42', ''])
fig.text(0.5, 0.012, 'the greatest swing (of a star at the pole of the\necliptic) that each figure asks for, in seconds', fontsize=9, linespacing=1.3, ha='center', va='bottom')
ax.text(TRUE + 0.07, -0.95, 'today: 40.99', fontsize=9, color=BLUE, ha='left', va='center'); ax.text(40.5 - 0.06, -0.95, 'his 40½', fontsize=9, color=INK2, ha='right', va='center')
fig.subplots_adjust(left=0.405, right=0.985, top=0.985, bottom=0.215)
save(fig, 'br-stars')
J['stars'] = dict(rows=[[r[0], r[1], r[2], round(r[3], 2), round(r[4], 2)] for r in rows], true=TRUE, below=sum(1 for r in rows if r[3] < TRUE), above=sum(1 for r in rows if r[3] > TRUE),
                  bars_reach=sum(1 for r in rows if r[3] + r[4] >= TRUE), below_his=sum(1 for r in rows if r[3] < 40.5))
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(J, indent=1))
