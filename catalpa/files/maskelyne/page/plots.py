#!/usr/bin/env python3
"""The two pictures of the Maskelyne page. Figures from the sealed output (~/maskelyne/out/real.json) and from the
looks after the run (~/maskelyne/after/out-xi/rehearse.json, after/out/drift-range.out) only.
  msk-stars.png     south less north, star by star and face by face, as the sealed run has them: one star far off
  msk-answers.png   the figures side by side: Maskelyne's, Zach's, the sealed one, and the two the readings give
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import re, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

H = os.path.expanduser; R = H('~/maskelyne/'); P = H('~/maskelynepage/')
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': INK2, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
J0 = json.load(open(R + 'out/real.json')); JX = json.load(open(R + 'after/out-xi/rehearse.json')); OUT = {}


def stars():
    fig, ax = plt.subplots(figsize=(4.0, 3.2), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    lo, hi = 49.0, 59.0; n_in = 0; far = []
    for y, face in ((1.0, 'W'), (0.0, 'E')):
        v = sorted((d['d'], s) for s, d in J0['by_star'][face].items())
        inside = [d for d, s in v if lo <= d <= hi]; far += [(d, s, face) for d, s in v if not lo <= d <= hi]; n_in += len(inside)
        # dots piled where they would overlap
        piles = {}
        for d in inside:
            k = round(d / 0.22); piles[k] = piles.get(k, 0) + 1
            ax.plot([d], [y + 0.085 * (piles[k] - 1)], 'o', color=BLUE, markersize=3.6, markeredgecolor=BG, markeredgewidth=0.5)
        ax.text(lo - 0.15, y + 0.02, 'facing\n%s' % ('west' if face == 'W' else 'east'), ha='right', va='center', fontsize=9.5, color=INK)
    assert len(far) == 1 and far[0][1] == 'xi Dra' and far[0][2] == 'W', far
    ax.annotate('', xy=(lo + 0.05, 2.12), xytext=(lo + 1.3, 2.12), arrowprops=dict(arrowstyle='->', color=ORANGE, linewidth=1.2))
    ax.text(lo + 1.45, 2.12, 'ξ Draconis, facing west: %.1f\n(far off the picture)' % far[0][0], ha='left', va='center', fontsize=9.3, color=INK, linespacing=1.0)
    ax.set_xlim(lo - 0.1, hi + 0.2); ax.set_ylim(-0.35, 2.4); ax.set_yticks([])
    ax.set_xticks(range(50, 60, 2)); ax.tick_params(length=2, width=0.5, labelsize=9)
    for sp in ('top', 'right', 'left'):
        ax.spines[sp].set_visible(False)
    ax.spines['bottom'].set_linewidth(0.5); ax.grid(axis='x', color=GRID, linewidth=0.5); ax.set_axisbelow(True)
    ax.set_xlabel('south less north, seconds of arc\n(a dot: one star in one position)', fontsize=8.9)
    ax.set_title('One star, in one position, is far off', fontsize=11.4, color=INK, loc='left', pad=6)
    fig.subplots_adjust(left=0.17, right=0.97, top=0.89, bottom=0.24)
    fig.savefig(P + 'img/msk-stars.png', facecolor=BG); plt.close(fig)
    OUT['stars'] = dict(inside=n_in, far=far[0][0], lo=lo, hi=hi, all=sorted(d['d'] for f in 'WE' for d in J0['by_star'][f].values()))


def answers():
    dr = open(R + 'after/out/drift-range.out').read()
    m = re.search(r'with the drift term: difference of latitude ([0-9.]+)"', dr); r6 = float(m.group(1))
    m = re.search(r'the difference of latitude with the drift term: from ([0-9.]+)" to ([0-9.]+)" \(16th to 84th\)', dr); r6lo, r6hi = float(m.group(1)), float(m.group(2))
    rows = [
        ('Maskelyne, 1775, from forty readings', 54.6, None, None, INK2, ''),
        ('Zach, 1814, from all of them', 54.651, None, None, INK2, ''),
        ('this study, as planned', J0['R1']['dphi'], J0['range_told']['q16'], J0['range_told']['q84'], BLUE, '(one star spoils it)'),
        ('after the run: two readings moved,\nzero held still', JX['R1']['dphi'], JX['range_told']['q16'], JX['range_told']['q84'], BLUE, ''),
        ('after the run: the same,\nzero free to creep', r6, r6lo, r6hi, BLUE, ''),
    ]
    fig, ax = plt.subplots(figsize=(4.0, 4.4), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    for i, (lab, v, lo, hi, col, note) in enumerate(rows):
        y = len(rows) - 1 - i
        y *= 1.45
        if lo is not None:
            ax.plot([lo, hi], [y, y], color=col, linewidth=2.0, solid_capstyle='round')
        ax.plot([v], [y], 'o', color=col, markersize=5.5, markeredgecolor=BG, markeredgewidth=0.8)
        ax.text(52.55, y + 0.3, lab, ha='left', va='bottom', fontsize=9.3, color=INK, linespacing=0.95)
        ax.text((hi if hi is not None else v) + 0.08, y, ('%.2f' % v if abs(v - 54.6) > 1e-9 else '54.6') + (('  ' + note) if note else ''), ha='left', va='center', fontsize=8.9, color=INK2)
    ax.set_xlim(52.5, 56.9); ax.set_ylim(-0.6, (len(rows) - 1) * 1.45 + 0.95); ax.set_yticks([])
    ax.set_xticks([53, 54, 55]); ax.tick_params(length=2, width=0.5, labelsize=9)
    for sp in ('top', 'right', 'left'):
        ax.spines[sp].set_visible(False)
    ax.spines['bottom'].set_linewidth(0.5); ax.grid(axis='x', color=GRID, linewidth=0.5); ax.set_axisbelow(True)
    ax.set_xlabel('difference of latitude by the stars, seconds of arc', fontsize=8.9)
    ax.set_title('What the stars give for the two stations', fontsize=11.4, color=INK, loc='left', pad=6)
    fig.subplots_adjust(left=0.03, right=0.98, top=0.92, bottom=0.13)
    fig.savefig(P + 'img/msk-answers.png', facecolor=BG); plt.close(fig)
    OUT['answers'] = [dict(label=r[0], v=r[1], lo=r[2], hi=r[3]) for r in rows]


stars(); answers()
json.dump(OUT, open(P + 'img/plots.json', 'w'), indent=1)
print(json.dumps({k: (v if k != 'stars' else {kk: vv for kk, vv in v.items() if kk != 'all'}) for k, v in OUT.items()}, indent=0)[:900])
