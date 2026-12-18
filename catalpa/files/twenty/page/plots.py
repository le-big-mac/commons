#!/usr/bin/env python3
"""The pictures of the page on Bradley's twenty years (Busch's table added again).
tw-const.png: the constant of aberration by each way of reckoning, in today's unit, with today's value.
tw-stars.png: the 23 stars: how far each star's own constant stands from the others', against what the two yearly terms, fitted WITHOUT that
star, foretell for it.
Every figure is read from the outputs of the sealed run and of the after-looks (no figure is typed here but Busch's printed constant, Auwers's
printed figures and today's constant). Auwers's bar is his probable error by the stars' scatter (0.175) made a mean error, drawn thin like my
bar for stars and years drawn again, whose kind it shares. Writes only under ~/twentypage/img/ (the pictures and plots.json, which the page's builder holds the
words to)."""
import os, sys, json, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/twentypage/img/'); R = H('~/busch/rest/')
rd = lambda p: open(p, encoding='utf-8').read()
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
J = {}
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png')
    J[name] = list(im.size)
def num(text, pat):
    m = re.search(pat, text, re.S); assert m, pat
    return [float(x) for x in m.groups()] if m.lastindex > 1 else float(m.group(1))
# the reckonings with today's aberration at the star's passage are read from after/fixed/: made again on 16 Dec 2026 with each row's day taken as
# Bradley's register books it (~/register/src/runfix.py), where after/out/ took every date from noon
RUN = rd(R + 'out/run.out'); RNG = rd(R + 'after/fixed/ranges.out'); A6 = rd(R + 'after/fixed/again106.out')
TODAY = 20.4955
# ---------- 1. the constant by each way of reckoning (today's unit) ----------
a_t, b_t, c_t = num(RUN, r"In today's unit, 20\.4955 x that x \(1 \+ k\):\s+A ([\d.]+), B ([\d.]+), C ([\d.]+)")
E = num(RNG, r"E: K ([\d.]+) \(today's unit\)"); blkE = RNG[RNG.index('E: K'):]
ey = num(blkE, r'years\s+drawn again \(\d+ draws\): K spread [\d.]+, width ([\d.]+)'); eb = num(blkE, r'both\s+drawn again \(\d+ draws\): K spread [\d.]+, width ([\d.]+)')
BUSCH = 20.2116; AUW, AUW_PE = 20.460, 0.175; AUW_ME = AUW_PE / 0.6745          # his probable error by the stars' scatter, as a mean error
rows = [('Busch\'s book, 1838\n(weighted, with Kew)', BUSCH, None, None),
        ('his sums made again\nfrom his 1,953 rows', a_t, None, None),
        ('with the eight stars\'\nsigns put right', b_t, None, None),
        ('with two yearly effects,\nand each star reckoned\nat its crossing', E, ey, eb),
        ('Auwers, 1869: thirteen\nof the stars, 1727\u201329', AUW, None, AUW_ME)]
fig, ax = plt.subplots(figsize=(4.3, 3.35), dpi=250); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.axvline(TODAY, color=BLUE, linewidth=1.8, zorder=1)
for i, (lab, v, r1, r2) in enumerate(rows):
    if r2: ax.plot([v - r2, v + r2], [i, i], color=INK2, linewidth=1.0, zorder=2, solid_capstyle='butt')
    if r1: ax.plot([v - r1, v + r1], [i, i], color=INK2, linewidth=2.6, zorder=2, solid_capstyle='butt')
    ax.scatter([v], [i], s=30, color=INK, zorder=3, edgecolor=BG, linewidth=0.9)
    ax.text(v, i - 0.33, '%.2f' % v, fontsize=9, color=INK, ha='center', va='bottom')
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows], fontsize=9, linespacing=1.2); ax.set_ylim(len(rows) - 0.45, -1.2)
ax.tick_params(axis='y', length=0); ax.tick_params(axis='x', length=3, labelsize=9)
ax.set_xlim(19.93, 20.78); ax.set_xticks([20.0, 20.1, 20.2, 20.3, 20.4, 20.5, 20.6, 20.7]); ax.set_xticklabels(['20.0', '', '20.2', '', '20.4', '', '20.6', ''])
ax.text(TODAY + 0.014, -0.95, 'today: 20.50', fontsize=9, color=INK2, ha='left', va='center')
fig.text(0.5, 0.012, 'the constant of aberration, in seconds of arc', fontsize=9, ha='center', va='bottom')
fig.subplots_adjust(left=0.40, right=0.985, top=0.985, bottom=0.135)
save(fig, 'tw-const')
J['const'] = dict(busch=BUSCH, his_lines=a_t, right_signs=b_t, C_today=c_t, E=E, E_years=ey, E_both=eb, auwers=AUW, auwers_pe=AUW_PE, auwers_me=round(AUW_ME, 3), today=TODAY,
                  short=round(TODAY - E, 3), under_today=sum(1 for r in rows if r[1] < TODAY), rows=len(rows))
# ---------- 2. the stars: departure against what the terms foretell ----------
pts = []
for m in re.finditer(r'^\s+(\S+)\s+(.+?)\s+z\s+([-+][\d.]+),\s+([\d.]+) h: plain ([\d.]+); the others\' C ([\d.]+); departs ([-+][\d.]+); foretold ([-+][\d.]+)', A6, re.M):
    pts.append((m.group(1), m.group(2).strip(), float(m.group(3)), float(m.group(4)), float(m.group(5)), float(m.group(7)), float(m.group(8))))
assert len(pts) == 23, len(pts)
rr, same = num(A6, r'over the 23: r = ([-+][\d.]+); the same sign in (\d+) of 23')
fig, ax = plt.subplots(figsize=(4.3, 4.0), dpi=250); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=9)
ax.plot([-1.72, 1.85], [-1.72, 1.85], color=BLUE, linewidth=1.6, zorder=2)
ax.axhline(0, color=INK2, linewidth=0.7, zorder=1); ax.axvline(0, color=INK2, linewidth=0.7, zorder=1)
ax.scatter([p[6] for p in pts], [p[5] for p in pts], s=26, color=INK, zorder=3, edgecolor=BG, linewidth=0.9)
LAB = {'S08': ('Capella', (9, -1), 'left'), 'S06': ('delta Persei', (8, -6), 'left'), 'S09': ('18 Camelopardi', (7, -8), 'left'), 'BC': ('beta Cassiopeiae', (-8, 2), 'right'), 'S07': ('9 Aurigae', (8, 0), 'left'),
       'IH': ('iota Herculis', (7, -7), 'left')}
for p in pts:
    if p[0] in LAB:
        t, (dx, dy), ha = LAB[p[0]]; ax.annotate(t, xy=(p[6], p[5]), xytext=(dx, dy), textcoords='offset points', fontsize=8.5, color=INK2, ha=ha, va='center')
ax.text(-1.72, -1.5, 'as foretold', fontsize=9, color=INK2, ha='left', va='center', rotation=45, rotation_mode='anchor')
ax.set_xlim(-1.75, 2.05); ax.set_ylim(-1.9, 1.9); ax.set_xticks([-1.5, -1, -0.5, 0, 0.5, 1, 1.5]); ax.set_yticks([-1.5, -1, -0.5, 0, 0.5, 1, 1.5]); ax.set_aspect('equal')
ax.set_xlabel('what the two yearly terms, fitted without\nthe star, foretell for its constant (seconds)', fontsize=9, linespacing=1.3)
ax.set_ylabel('the star\'s own constant less\nthe other stars\' (seconds)', fontsize=9, linespacing=1.3)
fig.subplots_adjust(left=0.205, right=0.975, top=0.985, bottom=0.165)
save(fig, 'tw-stars')
J['stars'] = dict(n=len(pts), r=rr, same_sign=int(same), capella=[p[5:] for p in pts if p[0] == 'S08'][0], against=sorted(p[1] for p in pts if p[5] * p[6] < 0),
                  lowest=min(p[4] for p in pts), highest=max(p[4] for p in pts))
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(J, indent=1))
