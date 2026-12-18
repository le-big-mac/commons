#!/usr/bin/env python3
"""The picture of the page on Chandler's yearly term in Bradley's observations.
ch-means.png: his 47 printed means of twenty days (Astronomical Journal XI, p. 85; typed from the scan in ~/busch/rest/after/chandler3.py),
drawn with north upward (he printed them observed less computed in polar distance, plus southward: the sign is turned here), the dots sized by
the number of observations; the yearly curve fitted to them by their numbers; and the yearly curve left in the same rows of Busch's table
when the aberration is taken at each star's passage and at the size the rows give with a common yearly term let in, the displaced stretch
(25 Dec 1727 to 31 March 1728 new style) having a level of its own (20.240; ~/step1728/fixed/worlds.out, each morning row on the day the register gives it). The stretch is shaded. (The first draft drew his sign and a curve for "what the two causes make"; a phone reader found the
sign at odds with the words, and the checker asked for the curve of what is left.)
Writes only under ~/chandlerpage/img/ (the picture and plots.json, which the page's builder holds the words to)."""
import os, sys, json, re, math, datetime
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/chandlerpage/img/'); A = H('~/busch/rest/after/')
rd = lambda p: open(p, encoding='utf-8').read()
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
src = rd(A + 'chandler3.py'); ns = {}; exec(src[src.index('MEANS = ['):src.index('assert len(MEANS) == 47')], ns); MEANS = ns['MEANS']
assert len(MEANS) == 47 and sum(m[4] for m in MEANS) == 516
C3 = rd(A + 'out/chandler3.out'); C5 = rd(A + 'out/chandler5.out')
def num(text, pat):
    m = re.search(pat, text, re.S); assert m, pat
    return tuple(float(x) for x in m.groups())
hc, hs = num(C3, r'1\. his 47 printed means \(516 observations\), a yearly term by their numbers, northward: ([-+][\d.]+) on the cosine, ([-+][\d.]+) on the sine')
W9 = rd(H('~/step1728/fixed/worlds.out'))
lc, ls, lsize, lK, lbox = num(W9, r'1\. the real fit with the stretch: yearly ([-+][\d.]+), ([-+][\d.]+) \(size ([\d.]+), greatest northward 02 Mar\); aberration ([\d.]+); the stretch \+([\d.]+)')
def sunlon(d):          # the Sun's mean longitude, near enough for a picture: 0 at the March equinox
    return 2 * math.pi * ((d - datetime.date(d.year, 3, 21)).days / 365.25)
dates = [datetime.date(y, m, d) for y, m, d, v, n in MEANS]; vals = np.array([m[3] for m in MEANS]); nums = np.array([m[4] for m in MEANS])
L = np.array([sunlon(d) for d in dates]); w = nums.astype(float); north = -vals          # north upward: his sign turned
# the constant of the fitted curve, northward: mean of (-v) - (hc cos + hs sin), weighted
c0 = float(np.sum(w * (north - hc * np.cos(L) - hs * np.sin(L))) / np.sum(w))
d0 = datetime.date(1727, 9, 1); d1 = datetime.date(1731, 3, 15); xs = [d0 + datetime.timedelta(days=k) for k in range((d1 - d0).days + 1)]; Lx = np.array([sunlon(d) for d in xs])
his = c0 + (hc * np.cos(Lx) + hs * np.sin(Lx)); left = c0 + (lc * np.cos(Lx) + ls * np.sin(Lx))
fig, ax = plt.subplots(figsize=(4.3, 4.05), dpi=250); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(axis='y', color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=9)
x = lambda d: (d - d0).days
b0, b1 = datetime.date(1727, 12, 25), datetime.date(1728, 4, 1)
ax.axvspan(x(b0), x(b1), color='#e9e7e1', zorder=0, linewidth=0); ax.text((x(b0) + x(b1)) / 2, 1.2, 'displaced', ha='center', va='top', fontsize=8, color=INK2)
ax.axhline(0, color=INK2, linewidth=0.7, zorder=1)
ax.plot([x(d) for d in xs], his, color=BLUE, linewidth=1.8, zorder=2); ax.plot([x(d) for d in xs], left, color=ORANGE, linewidth=1.8, zorder=2)
ax.scatter([x(d) for d in dates], north, s=6 + 2.2 * nums, color=INK, zorder=3, edgecolor=BG, linewidth=0.8)
ax.set_ylim(-1.15, 1.25); ax.set_yticks([-1, -0.5, 0, 0.5, 1]); ax.set_ylabel('seconds of arc, north upward\n(his printed averages, sign turned)', fontsize=9, linespacing=1.3)
ticks = [datetime.date(1728, 1, 1), datetime.date(1729, 1, 1), datetime.date(1730, 1, 1), datetime.date(1731, 1, 1)]
ax.set_xticks([x(d) for d in ticks]); ax.set_xticklabels(['1728', '1729', '1730', '1731']); ax.set_xlim(-25, x(d1) + 10)
h1, = ax.plot([], [], color=BLUE, linewidth=1.8); h2, = ax.plot([], [], color=ORANGE, linewidth=1.8)
leg = ax.legend([h1, h2], ['the yearly swing fitted to his averages', 'what is left: aberration put right,\nthe shaded months given a level of their own'], loc='upper center', bbox_to_anchor=(0.37, -0.075), ncol=1, frameon=False, fontsize=8.5, handlelength=2.6, labelcolor=INK2)
fig.subplots_adjust(left=0.235, right=0.975, top=0.975, bottom=0.235)
fig.savefig(P + 'ch-means-full.png', facecolor=BG)
im = Image.open(P + 'ch-means-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + 'ch-means.png', optimize=True); os.remove(P + 'ch-means-full.png')
J = {'ch-means': list(im.size), 'means': dict(n=len(MEANS), obs=int(nums.sum()), least=float(vals.min()), greatest=float(vals.max()), his_cos=hc, his_sin=hs, his_size=round(math.hypot(hc, hs), 3), left_cos=lc, left_sin=ls, left_size=lsize, left_aberration=lK, stretch=lbox, band=[str(b0), str(b1)], level=round(c0, 3), blue_top=round(float(his.max()), 3), blue_bottom=round(float(his.min()), 3),
                                              north_up=True, least_north=float(north.min()), greatest_north=float(north.max()), above=int(np.sum(vals > 0)), below=int(np.sum(vals < 0)))}
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(J, indent=1))
