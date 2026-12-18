#!/usr/bin/env python3
"""The two pictures of the Picard page (made after both runs).
   pi-chain.png   his chain of triangles (the network of all his observed angles) laid on today's map by the landmarks
                  that stand; the stations that are gone drawn hollow, the landmarks filled and named
   pi-routes.png  seven of his lines against Delambre's survey, by each of his two routes: parts in 10,000 too long
                  or too short, his toise taken from the dig of 1740
   Reads the first study's data and the follow-up's run; writes only under ~/picardpage/img/ (and plots.json)."""
import os, sys, json, math, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/picardpage/img/'); P0 = H('~/picard/')
sys.path.insert(0, P0 + 'src')
import selfcheck as SC, net, picard, geo
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png')
    return os.path.getsize(P + name + '.png'), im.size
info = {}

# ---------- 1. the chain on today's map ----------
T = picard.read_today(P0 + 'data/today.tsv'); XY = picard.plane(T)
blocks, _ = SC.read(P0 + 'data/p1671'); obs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); base = net.printed_base(blocks)
Pn = net.solve(obs, net.start_from(R0), base)[0]
lm = sorted(T); sc, turn, lf, al, pc, mc = picard.helmert([(Pn[k], XY[k]) for k in lm])
M = {k: (mc + al * (complex(*Pn[k]) - pc)) for k in Pn}                      # every station of his, in metres on today's plane
x0, y0 = XY['Z']                                                             # the Observatoire as the origin, km
km = lambda z: ((z.real - x0) / 1000, (z.imag - y0) / 1000)
tri = set()
for b in blocks:
    L = SC.letters(b['name'])
    if len(L) == 3 and all(k in M for k in L) and 'rectangle' not in b['head']:
        for a, c in ((L[0], L[1]), (L[1], L[2]), (L[0], L[2])): tri.add(frozenset((a, c)))
fig, ax = plt.subplots(figsize=(4.6, 8.0), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for e in tri:
    a, c = sorted(e); (xa, ya), (xc, yc) = km(M[a]), km(M[c]); ax.plot([xa, xc], [ya, yc], color=INK2, linewidth=0.55, alpha=0.75)
(xa, ya), (xb, yb) = km(M['A']), km(M['B']); ax.plot([xa, xb], [ya, yb], color=ORANGE, linewidth=2.6, solid_capstyle='round')
(xa, ya), (xb, yb) = km(M['X']), km(M['Y']); ax.plot([xa, xb], [ya, yb], color=ORANGE, linewidth=2.6, solid_capstyle='round')
NAMES = {'C': 'Brie-Comte-Robert', 'D': 'Montlhéry', 'S': 'Notre-Dame', 'Z': 'Observatoire', 'I': 'Clermont', 'L': 'Coivrel', 'N': 'Sourdon', 'V': 'Amiens'}
OFF = {'C': (6, -2, 'left'), 'D': (-5, -6, 'right'), 'S': (7, 9, 'left'), 'Z': (-6, -1, 'right'), 'I': (-6, 0, 'right'), 'L': (-7, -1, 'right'), 'N': (-6, 2, 'right'), 'V': (-6, 3, 'right')}
for k in M:
    x, y = km(M[k])
    if k in T: ax.plot([x], [y], 'o', color=BLUE, markersize=7, markeredgecolor=BG, markeredgewidth=1.2, zorder=5)
    else: ax.plot([x], [y], 'o', color=BG, markersize=4.5, markeredgecolor=INK2, markeredgewidth=0.9, zorder=4)
for k, nm in NAMES.items():
    x, y = km(M[k]); dx, dy, ha = OFF[k]; ax.annotate(nm, (x, y), xytext=(dx, dy), textcoords='offset points', ha=ha, va='center', fontsize=9, color=INK)
for k, nm, dx, dy, ha in (('E', 'Malvoisine', 6, -6, 'left'), ('G', 'Mareuil', 6, 0, 'left'), ('H', 'Dammartin', 6, 0, 'left'), ('Q', 'Saint-Christophe', 6, 0, 'left'), ('K', 'Jonquières\n(a mill)', 6, -6, 'left')):
    x, y = km(M[k]); ax.annotate(nm, (x, y), xytext=(dx, dy), textcoords='offset points', ha=ha, va='center', fontsize=8, color=INK2)
x, y = km((M['A'] + M['B']) / 2); ax.annotate('the base\n5,663 toises', (x, y), xytext=(-8, 0), textcoords='offset points', ha='right', va='center', fontsize=8, color=INK2)
x, y = km(M['X']); ax.annotate('the second base', (x, y), xytext=(26, 22), textcoords='offset points', ha='left', va='center', fontsize=8, color=INK2, arrowprops=dict(arrowstyle='-', color=INK2, lw=0.6, shrinkA=1, shrinkB=3))
ax.plot([-34, -24], [-52, -52], color=INK, linewidth=1.4); ax.text(-29, -50.5, '10 km', ha='center', va='bottom', fontsize=8)
ax.annotate('', xy=(-30, 118), xytext=(-30, 106), arrowprops=dict(arrowstyle='-|>', color=INK2, lw=1.0)); ax.text(-30, 119.5, 'north', ha='center', va='bottom', fontsize=8, color=INK2)
ax.set_aspect('equal'); ax.set_xlim(-38, 40); ax.set_ylim(-58, 126); ax.axis('off')
fig.subplots_adjust(left=0.01, right=0.99, top=0.995, bottom=0.005)
info['chain'] = dict(size=save(fig, 'pi-chain'), stations=len(M), landmarks=len(lm), sides=len(tri), scale=sc, north_km=float(km(M['V'])[1]), south_km=float(km(M['E'])[1]))
plt.close(fig)

# ---------- 2. his five northern lines by each route, against two later surveys ----------
run3 = open(P0 + 'third/out/run.out', encoding='utf-8').read()
def five(label, route):
    m = re.search(r'^\s+%s\s+%s\s+I-K\s+([-+\d.]+)\s+K-L\s+([-+\d.]+)\s+I-L\s+([-+\d.]+)\s+L-N\s+([-+\d.]+)\s+I-N\s+([-+\d.]+)' % (re.escape(label), re.escape(route)), run3, re.M); assert m, (label, route)
    return [float(x) for x in m.groups()]
ROWS = ['Clermont – the mill', 'the mill – Coivrel', 'Clermont – Coivrel', 'Coivrel – Sourdon', 'Clermont – Sourdon']
PANELS = [('the survey of 1740', 'against the survey of 1740'), ('Delambre, the mill put back', 'against Delambre\'s survey of 1792-98')]
vals = {}
fig, axes = plt.subplots(2, 1, figsize=(5.4, 6.3), dpi=200, sharex=True); fig.patch.set_facecolor(BG)
for ax, (lab, title) in zip(axes, PANELS):
    q5, h5 = five(lab, 'the route he chose'), five(lab, 'the route he rejected'); vals[lab] = dict(Q=q5, H=h5)
    ax.set_facecolor(BG); ys = list(range(5))[::-1]
    ax.axhspan(1.5, 4.6, color='#f1efe9', zorder=0)
    ax.plot([0, 0], [-0.7, 4.6], color=INK, linewidth=1.0, zorder=1)      # the nought line stops under the panel's title
    for y, q, h in zip(ys, q5, h5):
        ax.plot([min(q, h), max(q, h)], [y, y], color=GRID if y < 2 else '#dcd9d0', linewidth=3.0, zorder=2, solid_capstyle='round')
        ax.plot([q], [y], 'o', color=BLUE, markersize=9, markeredgecolor=BG, markeredgewidth=1.5, zorder=4)
        ax.plot([h], [y], 's', color=ORANGE, markersize=8, markeredgecolor=BG, markeredgewidth=1.5, zorder=4)
        lo, hi = (q, h) if q <= h else (h, q)
        bb = dict(facecolor='#f1efe9' if y >= 2 else BG, edgecolor='none', pad=0.8)
        ax.text(lo - 0.6, y, '%+.1f' % lo, ha='right', va='center', fontsize=8, color=INK, bbox=bb, zorder=3)
        ax.text(hi + 0.6, y, '%+.1f' % hi, ha='left', va='center', fontsize=8, color=INK, bbox=bb, zorder=3)
    ax.set_yticks(ys); ax.set_yticklabels(ROWS, fontsize=9); ax.tick_params(axis='y', length=0)
    ax.set_xlim(-14.5, 11.5); ax.set_ylim(-0.7, 5.25)
    ax.text(-14.2, 4.95, title, fontsize=9.5, color=INK, ha='left', va='center', fontweight='bold')
    ax.text(11.3, 4.42, 'his triangle before Coivrel', fontsize=7.5, color=INK2, ha='right', va='center')
    ax.text(11.3, 1.28, 'on to Sourdon', fontsize=7.5, color=INK2, ha='right', va='center')
    for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
    ax.grid(axis='x', color=GRID, linewidth=0.8, zorder=0); ax.set_axisbelow(True)
axes[0].tick_params(axis='x', length=0)
axes[1].set_xlabel('his line too long  ←  parts in 10,000  →  too short', fontsize=9)
axes[0].plot([], [], 'o', color=BLUE, markersize=8, label='the route he chose (by Saint-Christophe)'); axes[0].plot([], [], 's', color=ORANGE, markersize=7, label='the route he rejected (by Dammartin)')
axes[0].legend(loc='upper center', bbox_to_anchor=(0.40, 1.27), ncol=1, frameon=False, fontsize=8.5, handletextpad=0.4, labelspacing=0.3)
fig.subplots_adjust(left=0.30, right=0.98, top=0.90, bottom=0.085, hspace=0.10)
info['routes'] = dict(size=save(fig, 'pi-routes'), vals=vals)
plt.close(fig)
json.dump(info, open(P + 'plots.json', 'w'), indent=1, default=float); print(json.dumps(info, default=float)[:700])
