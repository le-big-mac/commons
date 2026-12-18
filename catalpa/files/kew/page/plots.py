#!/usr/bin/env python3
"""The pictures of the page on the Kew series (Auwers's table of 1869 made again).
kw-swing.png: gamma Draconis at Kew, December 1725 to December 1727: how far north or south of the telescope's mark it crossed, as
   Auwers's table has each observation (dots; smaller where he gave less weight), and today's reckoning fitted to them (line).
kw-days.png: the 35 rows whose star crossed between midnight and noon, by the hour of the crossing: the 18 whose day Auwers set back (the
   journal has the morning's date) and the 17 he left (the journal has the evening's date); filled where the journal's heading, or
   the entry under it, has the word ("morning", "night"), open where neither has. Marks are stacked only so as not to overlap.
kw-const.png: the constant of aberration from the Kew series as reckoned here (with the screw valued by the Hipparcos places and motions;
   open marks on the same row: the screw valued in three other ways), Auwers's own figure, the Wanstead figure of my page of 21 December
   (23 stars, twenty years; its bar is how far the figure moves when the years are drawn afresh), and today's value.
From ~/kew (data, the sealed program's functions, after/out/*.out). Writes only under ~/kewpage/img/ (the pictures and plots.json, which
the page's builder holds the words to).  Colours: blue #2a78d6 and orange #eb6834 on #fcfcfb (the validator passes them for both kinds of
colour-blindness and for contrast; every category has a shape of its own and a label beside it)."""
import os, sys, json, re, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/kewpage/img/'); rd = lambda p: open(H(p), encoding='utf-8').read()
sys.path.insert(0, H('~/kew/src')); import kew
stars = kew.stars; W = kew.W
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png'); plt.close(fig)
    return list(im.size)
J = {}
T1, EQ = kew.load(); JR = kew.places(kew.join(T1, EQ)); base = kew.modern(JR)
RUN = rd('~/kew/out/run.out'); assert 'K1  HOLDS   today\'s reckoning at 16.973: K %.4f' % base['K'] in RUN

# ---------------- kw-swing: the star through two years ----------------
G = [r for r in JR if r['star'] == 'G']; st = G[0]['st']
# the fit of the sealed function, made again here with its constants kept (kew.modern returns only the constant of aberration and the parallax)
X = []; y = []; w = []; ref = {}
for r in JR:
    p = W.parts(r['st'], r['jd']); slow = p[1] + p[4]; ref.setdefault(r['star'], slow)
    X.append([1.0 if r['star'] == 'G' else 0.0, 1.0 if r['star'] == 'C35' else 0.0, p[0], kew.pfactor(r['st'], r['jd']) if r['star'] == 'G' else 0.0]); y.append(-r['S'] - (slow - ref[r['star']])); w.append(r['w'])
co, se, ss, m1, n = kew.wsolve(X, y, w); assert abs(co[2] - base['K']) < 1e-9 and abs(co[3] - base['pi']) < 1e-9
jd0 = stars.jd_of(1725, 12, 1); jd1 = stars.jd_of(1728, 1, 20); grid = np.arange(jd0, jd1, 1.0)
def model(jd):
    p = W.parts(st, jd); return co[0] + (p[1] + p[4] - ref['G']) + co[2] * p[0] + co[3] * kew.pfactor(st, jd)
curve = [model(j) for j in grid]
yr = lambda jd: 1726.0 + (jd - stars.jd_of(1726, 1, 12)) / 365.25          # years by the old style: 1726.0 at 1 January 1726 old style (12 January new style)
FS = 9.6
fig, ax = plt.subplots(figsize=(3.7, 3.05), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(axis='y', color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=FS)
ax.plot([yr(j) for j in grid], curve, color=INK2, linewidth=1.1, zorder=2)
full = [r for r in G if r['w'] >= 1.0]; less = [r for r in G if 0 < r['w'] < 1.0]; out_ = [r for r in G if r['w'] == 0]
ax.scatter([yr(r['jd']) for r in full], [-r['S'] for r in full], s=17, color=BLUE, zorder=3, edgecolor=BG, linewidth=0.5)
ax.scatter([yr(r['jd']) for r in less], [-r['S'] for r in less], s=8, color=BLUE, zorder=3, edgecolor=BG, linewidth=0.4)
ax.scatter([yr(r['jd']) for r in out_], [-r['S'] for r in out_], s=17, facecolor=BG, zorder=3, edgecolor=BLUE, linewidth=0.9)
ax.set_xlim(1725.86, 1728.08); ax.set_xticks([1726.0, 1726.5, 1727.0, 1727.5, 1728.0]); ax.set_xticklabels(['Jan\n1726', 'July', 'Jan\n1727', 'July', 'Jan\n1728'], fontsize=FS)
ax.set_ylim(-32, 24); ax.set_yticks([-20, -10, 0, 10, 20]); ax.set_yticklabels(['20 S', '10', '0', '10', '20 N'], fontsize=FS)
ax.set_ylabel('seconds of arc north (N) or south (S)', fontsize=FS)
ax.text(1726.2, -27.2, 'farthest south\nin early March', fontsize=FS - 0.6, color=INK, va='center', ha='center', linespacing=1.2)
ax.text(1726.86, 20.6, 'farthest north\nin September', fontsize=FS - 0.6, color=INK, va='center', ha='left', linespacing=1.2)
ax.annotate('today\'s\nreckoning', (yr(stars.jd_of(1727, 4, 22)), model(stars.jd_of(1727, 4, 22))), xytext=(1727.48, -21.0), fontsize=FS - 0.6, color=INK2, va='center', ha='left', linespacing=1.2, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=2))
fig.subplots_adjust(left=0.2, right=0.975, top=0.975, bottom=0.17)
J['kw-swing'] = save(fig, 'kw-swing'); J['swing'] = dict(rows=len(G), full=len(full), less=len(less), out=len(out_), north=max(-r['S'] for r in G), south=min(-r['S'] for r in G), curve_max=max(curve), curve_min=min(curve), K=co[2])

# ---------------- kw-days: the hour of the crossing, set back or left ----------------
JO = rd('~/kew/after/out/journal.out'); rows = re.findall(r'(?m)^   (G  |C35) (\d+)-(\d+)-(\d+)\s+([\d.]+) h  (SET BACK|left)\s+(.*)$', JO); assert len(rows) == 35
TX = rd('~/kew/after/out/texts.out'); intext = {(int(a), int(b), int(c)) for a, b, c in re.findall(r'(?m)^G\s+(\d+)-(\d+)-(\d+)\s+set back\s+\d heading\(s\)  the text: morning$', TX)}; assert len(intext) == 7
def word(text):
    t = text.lower(); return ('night' in t) or ('morning' in t) or ('between' in t)
pts = [dict(star=s.strip(), d=(int(a), int(b), int(c)), hour=float(h), back=(k == 'SET BACK'), word=word(t), head=word(t)) for s, a, b, c, h, k, t in rows]
for p_ in pts:
    if p_['d'] == (1726, 5, 1): p_['word'] = True          # "Sunday night I sat up", in the text of the entry of 29 April (read on the scan)
    if p_['star'] == 'G' and p_['d'] in intext and p_['back']: p_['word'] = True          # "morning" in the entry's own text (after/out/texts.out)
back = [p_ for p_ in pts if p_['back']]; left = [p_ for p_ in pts if not p_['back']]
assert len(back) == 18 and len(left) == 17 and sum(p_['head'] for p_ in back) == 8 and sum(p_['word'] for p_ in back) == 15 and sum(p_['word'] for p_ in left) == 13 and max(p_['hour'] for p_ in left) < min(p_['hour'] for p_ in back)
fig, ax = plt.subplots(figsize=(3.7, 3.15), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.tick_params(length=3, labelsize=FS); ax.set_yticks([])
lo, hi = max(p_['hour'] for p_ in left), min(p_['hour'] for p_ in back)
ax.axvspan(lo, hi, ymin=0.2, ymax=0.84, color=GRID, zorder=1, linewidth=0)
def swarm(grp, gap=0.46, step=0.19):
    """marks that would overlap are stacked: each takes the level nearest the row's line that is free within the gap (hours)"""
    placed = []; levels = [0, 1, -1, 2, -2, 3, -3]
    for p_ in sorted(grp, key=lambda q: q['hour']):
        for lv in levels:
            if all(abs(p_['hour'] - h) >= gap for h, l in placed if l == lv): break
        placed.append((p_['hour'], lv)); p_['dy'] = lv * step
for grp, yy, col, mk in ((back, 1.25, ORANGE, 'D'), (left, 0.0, BLUE, 'o')):
    swarm(grp)
    for p_ in grp:
        ax.scatter([p_['hour']], [yy + p_['dy']], s=24 if mk == 'o' else 20, marker=mk, facecolor=col if p_['word'] else BG, edgecolor=col, linewidth=1.1, zorder=3)
ax.text(12.2, 2.08, 'entered under the morning\'s date (18)', fontsize=FS - 0.4, color=INK, ha='right', va='center')
ax.text(-0.3, -0.98, 'entered under the evening\'s date (17)', fontsize=FS - 0.4, color=INK, ha='left', va='center')
d18 = [p_ for p_ in back if p_['d'] == (1726, 4, 18)][0]; d22 = [p_ for p_ in left if p_['d'] == (1726, 4, 22)][0]
ax.annotate('18 April 1726:\n"I was called too late"', (d18['hour'], 1.25 + d18['dy']), xytext=(4.95, 0.64), fontsize=FS - 1.0, color=INK, va='center', ha='left', linespacing=1.2, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=3))
ax.annotate('22 April: "I sat up this\nnight, for the first time"', (d22['hour'], 0.0 + d22['dy']), xytext=(4.7, 0.02), fontsize=FS - 1.0, color=INK, va='center', ha='left', linespacing=1.2, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=3))
ax.set_xlim(-0.5, 12.5); ax.set_xticks([0, 3, 6, 9, 12]); ax.set_xticklabels(['midnight', '3', '6', '9', 'noon'], fontsize=FS); ax.set_ylim(-1.3, 2.35)
ax.set_xlabel('hour at which the star crossed overhead', fontsize=FS)
h1 = ax.scatter([], [], s=22, facecolor=INK2, edgecolor=INK2, marker='s'); h2 = ax.scatter([], [], s=22, facecolor=BG, edgecolor=INK2, linewidth=1.1, marker='s')
ax.legend([h1, h2], ['the journal says "morning" or "night"', 'it has no such word'], loc='upper center', bbox_to_anchor=(0.5, -0.27), ncol=1, frameon=False, fontsize=FS - 0.8, labelcolor=INK2, handletextpad=0.3, labelspacing=0.3)
fig.subplots_adjust(left=0.09, right=0.975, top=0.985, bottom=0.34)
J['kw-days'] = save(fig, 'kw-days'); J['days'] = dict(back=len(back), left=len(left), back_word=sum(p_['word'] for p_ in back), left_word=sum(p_['word'] for p_ in left), back_head=sum(p_['head'] for p_ in back), last_left=lo, first_back=hi)

# ---------------- kw-const: the constant, beside today's value and Wanstead's ----------------
MO = rd('~/kew/after/out/motions.out'); C1 = rd('~/kew/after/out/checks121.out')
kh = float(re.search(r'the Hipparcos catalogue of 1997 \(the sealed run\)\s+\S+\s+\S+\s+\S+\s+([\d.]+)', MO).group(1)); ka = float(re.search(r'Auwers: seventeen catalogues of 1755 to 1865\s+\S+\s+\S+\s+([\d.]+)', MO).group(1)); kf = float(re.search(r"Hipparcos places \(1997\), the FK5's motions in declination\s+\S+\s+\S+\s+\S+\s+([\d.]+)", MO).group(1))
kl = float(re.search(r'Hipparcos places; both stars by the long base\s+\S+\s+\S+\s+\S+\s+([\d.]+)', MO).group(1))
rng = float(re.search(r"his own range for the catalogues' difference, 0.378:.*in all ([\d.]+)", C1).group(1)); assert abs(kh - 20.3878) < 1e-4 and abs(ka - 20.4035) < 1e-4 and abs(kf - 20.4636) < 1e-4 and abs(kl - 20.4308) < 1e-4 and abs(rng - 0.1092) < 1e-4
L3 = rd('~/busch/rest/after/fixed/groupsE.out'); m = re.search(r"all 23\s+23 stars 1953 lines: K ([\d.]+) \(short of today's by \+[\d.]+\); the fit's own range ([\d.]+); years drawn again: width ([\d.]+), spread ([\d.]+)", L3); kw_, sw_ = float(m.group(1)), float(m.group(3)); assert (kw_, sw_) == (20.165, 0.064)          # the figure and the thick bar of my page of 21 December
rowsC = [('Kew, reckoned here', kh, rng, BLUE, 'o'), ('Auwers, 1869', 20.3851, 0.0725 / 0.6745, BLUE, 's'), ('Wanstead, 1727 to 1747', kw_, sw_, ORANGE, 'D')]
fig, ax = plt.subplots(figsize=(3.7, 2.5), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.tick_params(length=3, labelsize=FS); ax.set_yticks([])
ax.axvline(kew.TODAY, color=INK, linewidth=1.0, zorder=1, ymax=0.9); ax.text(kew.TODAY, len(rowsC) - 0.02, 'today: 20.50', fontsize=FS - 0.4, color=INK, ha='center', va='center')
for i, (nm, k, s_, col, mk) in enumerate(rowsC):
    yy = len(rowsC) - 1 - i
    ax.plot([k - s_, k + s_], [yy, yy], color=col, linewidth=2.2, zorder=2, solid_capstyle='round', alpha=0.55)
    ax.scatter([k], [yy], s=34, marker=mk, color=col, zorder=4, edgecolor=BG, linewidth=0.8)
    ax.text(20.045, yy + 0.36, nm + ': %.2f' % k, fontsize=FS - 0.4, color=INK, ha='left', va='center')
yk = len(rowsC) - 1 - 0.3; ax.scatter([ka, kl, kf], [yk] * 3, s=18, marker='o', facecolor=BG, edgecolor=BLUE, linewidth=1.0, zorder=3)
ax.text(ka - 0.022, yk, 'the screw valued otherwise', fontsize=FS - 1.6, color=INK2, ha='right', va='center')
ax.set_xlim(20.03, 20.66); ax.set_xticks([20.1, 20.2, 20.3, 20.4, 20.5, 20.6]); ax.set_ylim(-0.55, len(rowsC) + 0.2)
ax.set_xlabel('constant of aberration, seconds of arc', fontsize=FS)
fig.subplots_adjust(left=0.03, right=0.975, top=0.985, bottom=0.2)
J['kw-const'] = save(fig, 'kw-const'); J['const'] = dict(rows=[[nm, round(k, 4), round(s_, 4)] for nm, k, s_, col, mk in rowsC], others=[ka, kl, kf], today=kew.TODAY)
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(J)[:300])
