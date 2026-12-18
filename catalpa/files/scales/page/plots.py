#!/usr/bin/env python3
"""The pictures of the page on the scale of old German weather records.  Nothing is reckoned here but two lines through nought: the days come from
~/scales/out/leipzig-jena.npz (written by ~/scales/src/looks.py) and the yearly figures from ~/scales/out/years.tsv; what is drawn is written to img/plots.json,
to which the page's builder holds the words and from which it makes the alt texts.
sc-leipzig.png: every day on which Leipzig and Jena both have a daily mean temperature, to 1881: Jena across, Leipzig up; the days before 1 December 1863 in
   blue, the days from then on in orange; a line of four fifths and a line of one for one.
sc-rain.png: Karlsruhe's and Wertheim's yearly rain against all the other stations (each pair over its own usual ratio), 1869 to 1900; a line at 1 and a line at
   1.49, the factor in the service's own note on Karlsruhe.
Colours: blue #2a78d6 and orange #eb6834 on #fcfcfb (the pair the palette validator passes); each cloud and each line is also named in words."""
import os, sys, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from matplotlib.lines import Line2D
H = os.path.expanduser; P = H('~/scalespage/img/'); S = H('~/scales/')
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE, ORANGE = '#2a78d6', '#eb6834'; FS = 9.6
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
def save(fig, name, colors=128):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png'); plt.close(fig)
    return list(im.size)
J = {}
# ---------------- sc-leipzig ----------------
d = np.load(S + 'out/leipzig-jena.npz'); day, lz, jn, cut = d['day'], d['leipzig'].astype(float), d['jena'].astype(float), int(d['cut'])
import datetime as dt
end = (dt.date(1881, 12, 31) - dt.date(1759, 1, 1)).days; before = day < cut; after = (day >= cut) & (day <= end)
sl = lambda m: float(np.sum(lz[m] * jn[m]) / np.sum(jn[m] ** 2))
fig, ax = plt.subplots(figsize=(3.7, 4.0), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=FS)
both = np.where(before | after)[0]; np.random.default_rng(1863).shuffle(both)      # one cloud in a shuffled order, so that neither colour lies on top of the other
ax.scatter(jn[both], lz[both], s=1.6, c=[BLUE if before[i] else ORANGE for i in both], alpha=0.4, linewidth=0, zorder=3, rasterized=True)
xx = np.array([-22, 28]); ax.plot(xx, xx, color=INK, linewidth=1.0, zorder=4); ax.plot(xx, 0.8 * xx, color=INK, linewidth=1.0, zorder=4, linestyle=(0, (4, 2)))
ax.set_xlim(-22, 28); ax.set_ylim(-22, 28); ax.set_xticks([-20, -10, 0, 10, 20]); ax.set_yticks([-20, -10, 0, 10, 20]); ax.set_aspect('equal')
ax.set_xlabel('Jena on the same day, degrees Celsius', fontsize=FS - 0.2); fig.text(0.02, 0.985, 'Leipzig\'s daily mean temperature, in what\nthe file calls degrees Celsius', fontsize=FS - 0.2, color=INK, ha='left', va='top', linespacing=1.25)
fig.legend(handles=[Line2D([], [], marker='o', linestyle='', color=BLUE, markersize=5.5, label='before 1 December 1863'), Line2D([], [], marker='o', linestyle='', color=ORANGE, markersize=5.5, label='from then to 1881')], loc='upper left', bbox_to_anchor=(0.0, 0.905), ncol=2, frameon=False, fontsize=FS - 0.6, handletextpad=0.1, columnspacing=0.9, borderaxespad=0.1, labelcolor=INK)
ax.annotate('', (-12, -12), xytext=(-5.5, -16.5), arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6)); ax.annotate('', (21.5, 17.2), xytext=(23.5, 8.6), arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
ax.text(-5, -17.2, 'the line of equal\ntemperatures', fontsize=FS - 0.6, color=INK2, ha='left', va='center', linespacing=1.15); ax.text(27.6, 5.6, 'the line of\nfour fifths', fontsize=FS - 0.6, color=INK2, ha='right', va='center', linespacing=1.15)
fig.subplots_adjust(left=0.125, right=0.975, top=0.835, bottom=0.115)
J['sc-leipzig'] = save(fig, 'sc-leipzig'); J['leipzig'] = dict(days_before=int(before.sum()), days_after=int(after.sum()), slope_before=sl(before), slope_after=sl(after), first_before=int(1759 + 0), jena_min=float(jn[before | after].min()), jena_max=float(jn[before | after].max()))
# ---------------- sc-rain ----------------
rows = [l.split('\t') for l in open(S + 'out/years.tsv').read().strip().split('\n')[1:]]
ser = {sid: {int(r[2]): float(r[3]) for r in rows if r[0] == sid and r[1] == 'rain' and 1869 <= int(r[2]) <= 1900} for sid in ('02522', '05498')}
fig, ax = plt.subplots(figsize=(3.7, 3.05), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(axis='y', color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=FS)
ax.axhline(1, color=INK2, linewidth=0.9, zorder=1); ax.plot([1875.5, 1887.5], [1.49, 1.49], color=INK, linewidth=1.0, linestyle=(0, (4, 2)), zorder=2); ax.axvline(1887.5, color=INK2, linewidth=0.6, zorder=1)
for sid, col, mk in (('02522', BLUE, 'o'), ('05498', ORANGE, 's')):
    ys = sorted(ser[sid]); ax.scatter(ys, [ser[sid][y] for y in ys], s=22, color=col, marker=mk, zorder=4, edgecolor=BG, linewidth=0.6)
ax.set_xlim(1868, 1901); ax.set_ylim(0.6, 2.12); ax.set_xticks([1870, 1880, 1890, 1900]); ax.set_yticks([1.0, 1.5, 2.0]); ax.set_yticklabels(['1', '1.5', '2'])
fig.legend(handles=[Line2D([], [], marker='o', linestyle='', color=BLUE, markersize=5.5, label='Karlsruhe'), Line2D([], [], marker='s', linestyle='', color=ORANGE, markersize=5.2, label='Wertheim')], loc='upper left', bbox_to_anchor=(0.0, 0.865), ncol=2, frameon=False, fontsize=FS - 0.6, handletextpad=0.1, columnspacing=0.9, borderaxespad=0.1, labelcolor=INK)
ax.text(1888.3, 1.52, 'the service\'s note\non Karlsruhe: 1.49', fontsize=FS - 0.6, color=INK2, ha='left', va='center', linespacing=1.15); ax.text(1888.3, 2.09, 'new gauge at\nKarlsruhe,\nNovember 1887', fontsize=FS - 0.6, color=INK2, ha='left', va='top', linespacing=1.15)
fig.text(0.02, 0.985, 'a year\'s rain against the other stations\n(1 = the station\'s usual share)', fontsize=FS - 0.2, color=INK, ha='left', va='top', linespacing=1.25)
fig.subplots_adjust(left=0.105, right=0.975, top=0.775, bottom=0.105)
J['sc-rain'] = save(fig, 'sc-rain', 96); J['rain'] = {sid: {str(y): round(v, 3) for y, v in ser[sid].items()} for sid in ser}
# ---------------- sc-archive ----------------
# Leipzig's monthly means in the German service's file (up) against the same months in the world's archive (across), to 1881: ~/world/out/leipzig-months.npz (written by ~/world/src/wlooks.py)
z = np.load(H('~/world/out/leipzig-months.npz')); ya, ma, ar, ge = z['year'], z['month'], z['archive'].astype(float), z['german'].astype(float); bef = (ya * 100 + ma) < 186312; odd = ((ya >= 1809) & (ya <= 1811)) | ((ya >= 1825) & (ya <= 1826))
fig, ax = plt.subplots(figsize=(3.7, 4.0), dpi=310); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.grid(color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=3, labelsize=FS)
order = np.arange(len(ar)); np.random.default_rng(1759).shuffle(order)
ax.scatter(ar[order], ge[order], s=7, c=[BLUE if bef[i] else ORANGE for i in order], alpha=0.75, linewidth=0, zorder=3)
xx = np.array([-12, 24]); ax.plot(xx, xx, color=INK, linewidth=1.0, zorder=4); ax.plot(xx, 0.8 * xx, color=INK, linewidth=1.0, zorder=4, linestyle=(0, (4, 2)))
ax.set_xlim(-12, 24); ax.set_ylim(-12, 24); ax.set_xticks([-10, 0, 10, 20]); ax.set_yticks([-10, 0, 10, 20]); ax.set_aspect('equal')
ax.set_xlabel('in the world\'s archive, degrees Celsius', fontsize=FS - 0.2); fig.text(0.02, 0.985, 'Leipzig\'s monthly mean in the German file,\nin what the file calls degrees Celsius', fontsize=FS - 0.2, color=INK, ha='left', va='top', linespacing=1.25)
fig.legend(handles=[Line2D([], [], marker='o', linestyle='', color=BLUE, markersize=5.5, label='before December 1863'), Line2D([], [], marker='o', linestyle='', color=ORANGE, markersize=5.5, label='from then to 1881')], loc='upper left', bbox_to_anchor=(0.0, 0.905), ncol=2, frameon=False, fontsize=FS - 0.6, handletextpad=0.1, columnspacing=0.9, borderaxespad=0.1, labelcolor=INK)
ax.annotate('', (-7, -7), xytext=(-1.5, -9.6), arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6)); ax.annotate('', (19, 15.2), xytext=(20.5, 8.2), arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
ax.text(-1.2, -10.0, 'equal', fontsize=FS - 0.6, color=INK2, ha='left', va='center'); ax.text(23.6, 6.2, 'the line of\nfour fifths', fontsize=FS - 0.6, color=INK2, ha='right', va='center', linespacing=1.15)
fig.subplots_adjust(left=0.125, right=0.975, top=0.835, bottom=0.115)
J['sc-archive'] = save(fig, 'sc-archive'); sl2 = lambda m: float(np.sum(ge[m] * ar[m]) / np.sum(ar[m] ** 2))
J['archive'] = dict(months=int(len(ar)), before=int(bef.sum()), after=int((~bef).sum()), slope_before=sl2(bef & ~odd), slope_after=sl2(~bef), odd=int((bef & odd).sum()), first=int(ya.min()))
json.dump(J, open(P + 'plots.json', 'w'), indent=1); print(J['sc-leipzig'], J['sc-rain'], J['sc-archive'], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in J['archive'].items()}, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in J['leipzig'].items()})
