#!/usr/bin/env python3
"""The pictures of the page on the Seven Sleepers at thirty German stations.  Nothing is reckoned here: every figure is read from the sealed
run (~/swithin2/out/run.out), the pilot on Oxford (out/pilot.out) and the looks (after/out/placings-real.tsv), and written to img/plots.json,
to which the page's builder holds the words and from which it makes the alt texts.
ss-placings.png: for each of the 61 placings of an eleven-day period (beginning 1 June to 31 July): in how many years of 100 the period and the
   49 days after it lay on the same side of the middle, by rain (upper panel) and by warmth (lower), all 30 stations; the line of chance (50),
   the range of chance for one placing (the deals' middle 95 in 100 of the Seven Sleepers' placing), the weather services' 60 to 70, and the
   Seven Sleepers' own placing marked.
ss-lean.png: the lean of days 11 to 40: each of the 30 stations a dot; the 30 together and Oxford with their ranges.
Colours: blue #2a78d6 (rain; the German stations) and orange #eb6834 (warmth; Oxford) on #fcfcfb: the pair the palette validator passes; each
panel and each row is also named in words."""
import os, sys, re, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.expanduser; P = H('~/sleeperspage/img/'); S = H('~/swithin2/')
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE, ORANGE = '#2a78d6', '#eb6834'; FS = 9.6
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png'); plt.close(fig)
    return list(im.size)
run = open(S + 'out/run.out', encoding='utf-8').read(); pilot = open(S + 'out/pilot.out', encoding='utf-8').read(); J = {}
def one(pat, text=run):
    m = re.search(pat, text); assert m, pat; return [float(x) for x in m.groups()]

# ---------------- ss-placings ----------------
rows = [l.split('\t') for l in open(S + 'after/out/placings-real.tsv').read().strip().split('\n')]; assert rows[0][:3] == ['start', 'rain_all', 'warm_all'] and len(rows) == 62
start = [r[0] for r in rows[1:]]; rain = 100 * np.array([float(r[1]) for r in rows[1:]]); warm = 100 * np.array([float(r[2]) for r in rows[1:]]); k27 = start.index('27/6')
rs = 100 * np.array([float(r[3]) for r in rows[1:]]); ws = 100 * np.array([float(r[4]) for r in rows[1:]])
cr = one(r"RAIN, the 49 days, all stations: ([\d.]+) in 100, give or take ([\d.]+) \(chance alone, the deals' middle 95 in 100: ([\d.]+) to ([\d.]+);"); cw = one(r"WARMTH, the 49 days, all stations: ([\d.]+) in 100, give or take ([\d.]+) \(chance alone, the deals' middle 95 in 100: ([\d.]+) to ([\d.]+);")
assert abs(rain[k27] - cr[0]) < 0.06 and abs(warm[k27] - cw[0]) < 0.06
fig, axs = plt.subplots(2, 1, figsize=(3.7, 4.5), dpi=310, sharex=True); fig.patch.set_facecolor(BG); x = np.arange(61)
for ax, y, col, c, title in ((axs[0], rain, BLUE, cr, 'by rain'), (axs[1], warm, ORANGE, cw, 'by warmth')):
    ax.set_facecolor(BG)
    for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
    ax.grid(axis='y', color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=FS)
    ax.axhspan(60, 70, color=INK2, alpha=0.13, linewidth=0, zorder=1); ax.axhspan(c[2], c[3], color=INK2, alpha=0.07, linewidth=0, zorder=1)
    ax.axhline(50, color=INK2, linewidth=0.9, zorder=2); ax.plot(x, y, color=col, linewidth=1.6, zorder=4)
    ax.scatter([k27], [y[k27]], s=30, color=col, zorder=5, edgecolor=BG, linewidth=0.8)
    ax.set_ylim(40, 72); ax.set_yticks([40, 50, 60, 70]); ax.set_xlim(-1, 61)
    ax.text(0.0, 1.03, title, transform=ax.transAxes, fontsize=FS, color=INK, ha='left', va='bottom', fontweight='bold')
axs[0].text(60.5, 65, 'the weather services, as quoted:\n60 to 70 in the south', fontsize=FS - 0.6, color=INK, ha='right', va='center', linespacing=1.15)
axs[0].text(60.5, 43.4, 'chance alone: 50,\nand its reach', fontsize=FS - 0.6, color=INK2, ha='right', va='center', linespacing=1.15)
axs[0].annotate('the Seven Sleepers\'\nperiod: %.1f' % rain[k27], (k27, rain[k27]), xytext=(k27 - 2, 43.4), fontsize=FS - 0.6, color=INK, ha='right', va='center', linespacing=1.15, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=3))
axs[1].annotate('the Seven Sleepers\'\nperiod: %.1f' % warm[k27], (k27, warm[k27]), xytext=(k27 - 2, 45.6), fontsize=FS - 0.6, color=INK, ha='right', va='center', linespacing=1.15, arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6, shrinkA=1, shrinkB=3))
tk = [start.index(s) for s in ('1/6', '15/6', '1/7', '15/7', '31/7')]; axs[1].set_xticks(tk); axs[1].set_xticklabels(['1 June', '15 June', '1 July', '15 July', '31 July']); axs[1].get_xticklabels()[-1].set_ha('right'); axs[1].get_xticklabels()[0].set_ha('left')
axs[1].set_xlabel('the eleven days begin on', fontsize=FS)
fig.text(0.02, 0.985, 'hits in 100: summers in which the seven weeks\nwent the way of the eleven days', fontsize=FS - 0.2, color=INK, ha='left', va='top', linespacing=1.25)
fig.subplots_adjust(left=0.105, right=0.975, top=0.855, bottom=0.115, hspace=0.3)
J['ss-placings'] = save(fig, 'ss-placings')
J['placings'] = dict(rain=[round(float(v), 2) for v in rain], warm=[round(float(v), 2) for v in warm], rain_south=[round(float(v), 2) for v in rs], warm_south=[round(float(v), 2) for v in ws], start=start, k27=k27, chance_rain=c_ if (c_ := cr[2:]) else None, chance_warm=cw[2:],
                     rank_rain=int(1 + np.sum(rain > rain[k27])), rank_warm=int(1 + np.sum(warm > warm[k27])), best_rain=start[int(np.argmax(rain))], best_warm=start[int(np.argmax(warm))], june_rain=float(rain[:30].mean()), july_rain=float(rain[30:].mean()), june_warm=float(warm[:30].mean()), july_warm=float(warm[30:].mean()))

# ---------------- ss-lean ----------------
L = one(r"days 11 to 40: ([-+][\d.]+), give or take ([\d.]+) \(the draws' middle 95 in 100: ([-+][\d.]+) to ([-+][\d.]+);"); O = one(r"days 11 to 40: ([-+][\d.]+), give or take ([\d.]+) \(the draws' middle 95 in 100: ([-+][\d.]+) to ([-+][\d.]+);", pilot)
st = [(m.group(1).strip(), float(m.group(2)), float(m.group(3))) for m in re.finditer(r'(?m)^     \d{5}  (.{28}) +([\d.]+)  \w+ +([-+][\d.]+) ', run)]; assert len(st) == 30, len(st)
v = np.array([s[2] for s in st]); assert abs(v.mean() - L[0]) < 0.0006
fig, ax = plt.subplots(figsize=(3.7, 2.75), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.tick_params(length=3, labelsize=FS); ax.set_yticks([]); ax.axvline(0, color=INK2, linewidth=0.9, zorder=1)
STEP = 0.2; cnt = {}
for val in sorted(v):
    b = int(np.floor(val / 0.025)); k = cnt.get(b, 0); cnt[b] = k + 1; ax.scatter([(b + 0.5) * 0.025], [0.0 + k * STEP], s=13, color=BLUE, zorder=3, edgecolor=BG, linewidth=0.3)      # steps of 0.025, each dot at its step's middle: none sits on the line
top = max(cnt.values()) * STEP
for yy, r, col, lab in ((top + 0.75, L, BLUE, 'the 30 together: %+.2f' % L[0]), (top + 1.75, O, ORANGE, 'Oxford: %+.2f' % O[0])):
    ax.plot([r[2], r[3]], [yy, yy], color=col, linewidth=2.2, solid_capstyle='butt', zorder=3); ax.scatter([r[0]], [yy], s=34, color=col, zorder=4, edgecolor=BG, linewidth=0.8)
    ax.text(max(r[0], 0.135), yy + 0.3, lab, fontsize=FS - 0.8, color=INK, ha='center', va='bottom')
ax.text(-0.012, top + 1.25, 'no\nlean', fontsize=FS - 0.6, color=INK2, ha='right', va='center', linespacing=1.15); ax.text(0.305, 0.45, 'each dot a\nGerman station', fontsize=FS - 0.6, color=INK2, ha='left', va='center', linespacing=1.15)
ax.set_xlim(-0.11, 0.46); ax.set_xticks([-0.1, 0, 0.1, 0.2, 0.3, 0.4]); ax.set_xticklabels(['−0.1', '0', '+0.1', '+0.2', '+0.3', '+0.4']); ax.set_ylim(-0.25, top + 2.9)
ax.set_xlabel('more wet days among days 11 to 40\nafter a wet summer day than after a dry one', fontsize=FS - 0.2, linespacing=1.2)
fig.subplots_adjust(left=0.03, right=0.975, top=0.985, bottom=0.25)
J['ss-lean'] = save(fig, 'ss-lean'); J['lean'] = dict(pooled=L, oxford=O, stations=[round(float(x), 3) for x in v], above=int((v > 0).sum()), lo=float(v.min()), hi=float(v.max()))
# ---------------- ss-july: June's periods against July's, on three sets of years ----------------
S3 = H('~/swithin3/'); run3 = open(S3 + 'out/run.out', encoding='utf-8').read(); lk3 = open(S3 + 'after/out/looks.out', encoding='utf-8').read()
def ju(block):
    return one(r'J, placings beginning 1 to 19 July: +\+([\d.]+) ', block)[0], one(r'U, placings beginning in June: +\+([\d.]+) ', block)[0]
def part(text, a_, b_): i = text.index(a_); return text[i:text.index(b_, i + 1)]
G = part(run3, 'THE GERMAN STATIONS, 1781 to 1881', 'OXFORD, 1853 to 2025'); O = part(run3, 'OXFORD, 1853 to 2025', 'THE LINES')
late0 = one(r' 0 days left out: rain J ([\d.]+) \(chance alone [\d.]+ to [\d.]+\), U ([\d.]+),', lk3); late10 = one(r'10 days left out: rain J [\d.]+ \(chance alone [\d.]+ to [\d.]+\), U [\d.]+, J less U [-+][\d.]+ \([-+][\d.]+ to [-+][\d.]+\); warmth J ([\d.]+) \([\d.]+ to [\d.]+\), U ([\d.]+),', lk3)
ROWS = [('German stations, 1882 to 2025 (first seen here)', late0, late10),
        ('the same stations, 1781 to 1881', ju(part(G, 'RAIN, the 49 days', 'WARMTH, the 49 days')), ju(part(G, 'WARMTH, ten days left out', 'zzz') if False else G[G.index('WARMTH, ten days left out'):])),
        ('Oxford, 1853 to 2025', ju(part(O, 'RAIN, the 49 days', 'WARMTH, the 49 days')), ju(O[O.index('WARMTH, ten days left out'):]))]
fig, axs = plt.subplots(2, 1, figsize=(3.7, 4.3), dpi=310, sharex=True); fig.patch.set_facecolor(BG)
for ax, col, k, title in ((axs[0], BLUE, 1, 'by rain'), (axs[1], ORANGE, 2, 'by warmth (ten days left out)')):
    ax.set_facecolor(BG)
    for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
    ax.tick_params(length=3, labelsize=FS); ax.set_yticks([]); ax.axvline(50, color=INK2, linewidth=0.9, zorder=1); ax.grid(axis='x', color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    for r, row in enumerate(ROWS):
        y = 2 - r; j, u = row[k]
        ax.plot([u, j], [y, y], color=col, linewidth=1.6, zorder=2); ax.scatter([u], [y], s=46, facecolor=BG, edgecolor=col, linewidth=1.6, zorder=3); ax.scatter([j], [y], s=46, color=col, zorder=3, edgecolor=BG, linewidth=0.6)
        ax.text(44.4, y + 0.38, row[0], fontsize=FS - 0.6, color=INK, ha='left', va='center', zorder=6, bbox=dict(facecolor=BG, edgecolor='none', pad=1.2))
    ax.set_ylim(-0.45, 2.75); ax.set_xlim(44, 66); ax.text(0.0, 1.03, title, transform=ax.transAxes, fontsize=FS, color=INK, ha='left', va='bottom', fontweight='bold')
for xx, fc, lab in ((0.44, BG, 'June\'s periods'), (0.79, INK2, 'July\'s')):        # the key, on the line of the first panel's title
    axs[0].scatter([xx], [1.075], s=40, facecolor=fc, edgecolor=INK2, linewidth=1.4, transform=axs[0].transAxes, clip_on=False, zorder=5); axs[0].text(xx + 0.025, 1.075, lab, transform=axs[0].transAxes, fontsize=FS - 0.6, color=INK2, ha='left', va='center')
axs[1].set_xticks([45, 50, 55, 60, 65]); axs[1].set_xlabel('hits in 100 (50: a coin)', fontsize=FS - 0.2)
fig.subplots_adjust(left=0.03, right=0.975, top=0.935, bottom=0.125, hspace=0.28)
J['ss-july'] = save(fig, 'ss-july'); J['july'] = dict(rows=[r[0] for r in ROWS], rain=[[r[1][0], r[1][1]] for r in ROWS], warm=[[r[2][0], r[2][1]] for r in ROWS])
J['lean']['right'] = int(sum(1 for x in v if np.floor(x / 0.025) >= 0)); J['placings']['south_best_rain'] = float(rs.max()); J['placings']['south_ge59_rain'] = [start[k] for k in range(61) if rs[k] >= 59]
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(J['ss-placings'], J['ss-lean'], J['ss-july'], J['july'], {k: (round(x, 2) if isinstance(x, float) else x) for k, x in J['placings'].items() if k in ('rank_rain', 'rank_warm', 'best_rain', 'best_warm', 'june_rain', 'july_rain', 'june_warm', 'july_warm')})
