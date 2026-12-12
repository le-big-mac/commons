# plots.py: the two pictures of the page on Le Verrier's own figures, from the outputs of the locked run and of the
# Neptune study. Writes img/*.png and plots.out (every number drawn that the page's words lean on).
import os, re, csv, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; P = H('~/leverrierpage/')
BLUE, ORANGE, AQUA = '#2a78d6', '#eb6834', '#1baf7a'
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
REAL = open(H('~/leverrier/out/real.out')).read(); AD = open(H('~/neptune/out/adams_dates.out')).read(); TH = open(H('~/neptune/out/theirs.out')).read()
out = []
def fam_row(text, fam):          # off on the figures, off on a faultless watch
    m = re.search(r'^\s+' + fam + r'\s+([+-][\d.]+)\s.*\|\s+([+-][\d.]+)\s+[\d.]+\s*$', text, re.M); return float(m.group(1)), float(m.group(2))
a_part = REAL[REAL.index('(a) each belief'):REAL.index('(b) ')]
i0 = AD.index("Adams's own figures at HIS OWN DATES, without Flamsteed"); i1 = AD.index("Adams's own figures at HIS OWN DATES, with Flamsteed")
lv_place = float(re.search(r'its planet on 1 January 1847 is ([+-][\d.]+) degrees from the real one', REAL).group(1))
ad_place = float(re.search(r'Adams, second orbit \(a 37.25\).*?on 1 Jan 1847 ([+-][\d.]+)', TH).group(1))
ROWS = [("Le Verrier's distance, Le Verrier's figures", ORANGE, fam_row(a_part, 'lv36'), lv_place, "Le Verrier's printed place"),
        ("a circle at the true distance, Le Verrier's figures", AQUA, fam_row(a_part, 'truec'), None, None),
        ("Adams's distance, Adams's figures", ORANGE, fam_row(AD[i0:i1], 'ad37'), ad_place, "Adams's printed place"),
        ("a circle at the true distance, Adams's figures", AQUA, fam_row(AD[i0:i1], 'truec'), None, None)]
# ---------- picture 1: where exact sums point, on each man's own figures ----------
fig = plt.figure(figsize=(4.0, 4.0), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.04, 0.12, 0.93, 0.86]); ax.set_facecolor(BG)
X0, X1 = -14.5, 8.5
ax.axvspan(-5, 5, color=GRID, alpha=0.55, lw=0); ax.axvline(0, color=INK, lw=0.8)
for k, (lab, col, (fig_off, faultless), place, pname) in enumerate(ROWS):
    y = len(ROWS) - 1 - k
    ax.annotate('', xy=(fig_off, y), xytext=(faultless, y), arrowprops=dict(arrowstyle='-', color=INK2, lw=1.0, shrinkA=0, shrinkB=0))
    ax.plot([faultless, faultless], [y - 0.2, y + 0.2], color=INK, lw=1.4, solid_capstyle='butt')
    ax.plot([fig_off], [y], marker='o', ms=8.5, color=col, mec=BG, mew=1.4, zorder=5)
    ax.text(X0 + 0.2, y + 0.24, lab, ha='left', va='bottom', fontsize=8.6, color=INK)
    out.append(f'picture 1, {lab}: on the figures {fig_off:+.2f}; on a faultless watch {faultless:+.2f}')
    if place is not None:
        ax.plot([place], [y - 0.27], marker='^', ms=6.5, color=INK, mec=BG, mew=0.8, clip_on=False, zorder=5)
        ax.text(place - 0.6, y - 0.29, pname, ha='right', va='center', fontsize=8.5, color=INK2)
        out.append(f'picture 1: {pname} at {place:+.2f} degrees')
ax.text(0.15, len(ROWS) - 0.36, 'Neptune', ha='left', va='bottom', fontsize=8.6, color=INK)
ax.text(4.85, -0.72, 'within 5°', ha='right', va='bottom', fontsize=8.5, color=INK2)
ax.plot([X0 + 0.55], [-0.62], marker='o', ms=6.5, color=INK2, mec=BG, mew=1.0); ax.text(X0 + 1.1, -0.72, 'on the figures', ha='left', va='bottom', fontsize=8.5, color=INK2)
ax.plot([X0 + 6.6, X0 + 6.6], [-0.73, -0.51], color=INK, lw=1.4); ax.text(X0 + 7.0, -0.72, 'faultless', ha='left', va='bottom', fontsize=8.5, color=INK2)
ax.set_xlim(X0, X1); ax.set_ylim(-0.78, len(ROWS) - 0.02); ax.set_yticks([])
ax.set_xticks([-10, -5, 0, 5]); ax.set_xticklabels(['10° behind', '5°', '0', '5° ahead'])
for s in ('top', 'left', 'right'): ax.spines[s].set_visible(False)
ax.tick_params(length=3)
fig.savefig(P + 'img/leverrier-where.png', facecolor=BG); plt.close(fig)
# ---------- picture 2: his figures, the best orbit at his distance, and his printed orbit ----------
D = list(csv.DictReader(open(P + 'pic_data.tsv'), delimiter='\t')); yr = np.array([float(r['year']) for r in D]); early = np.array([r['early'] == '1' for r in D])
fg = np.array([float(r['figure']) for r in D]); best = np.array([float(r['best_at_his_distance']) for r in D]); orb = np.array([float(r['his_printed_orbit']) for r in D]); err = np.array([float(r['error']) for r in D])
fig = plt.figure(figsize=(4.0, 3.5), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.165, 0.11, 0.815, 0.86]); ax.set_facecolor(BG)
ax.axhline(0, color=GRID, lw=0.8)
def strokes(x, y, col, lw):          # one stroke for each run of dates with no gap of more than three years; early sightings as marks
    seg = [0]
    for i in range(1, len(x)):
        if x[i] - x[i - 1] > 3.0: seg.append(i)
    seg.append(len(x))
    for a, b in zip(seg[:-1], seg[1:]):
        if b - a > 1: ax.plot(x[a:b], y[a:b], color=col, lw=lw, solid_capstyle='round', solid_joinstyle='round', zorder=3)
        else: ax.plot(x[a:b], y[a:b], marker='D', ms=4.2, color=col, mec=BG, mew=0.6, zorder=3)
strokes(yr, orb, BLUE, 1.6); strokes(yr, best, ORANGE, 1.6)
ax.plot([yr[0], yr[0]], [fg[0], orb[0]], color=BLUE, lw=0.7, ls=(0, (1, 2)), zorder=2)          # the oldest sighting and what his printed orbit gives for it
ax.errorbar(yr[early], fg[early], yerr=err[early], fmt='none', ecolor=INK, elinewidth=0.7, zorder=4)
ax.scatter(yr, fg, s=np.where(early, 13, 5), color=INK, lw=0, zorder=5)
ax.set_xlim(1684, 1850); ax.set_ylim(-78, 44); ax.set_xticks([1700, 1750, 1800, 1845]); ax.set_yticks([-60, -40, -20, 0, 20, 40]); ax.set_yticklabels(['−60″', '−40″', '−20″', '0', '+20″', '+40″'])
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.tick_params(length=3); ax.set_ylabel('seconds of arc', fontsize=8.6, labelpad=2)
ax.text(1700, 37, 'his figures', color=INK, fontsize=8.6, ha='left', va='center'); ax.plot([1695.5], [37], marker='o', ms=3.6, color=INK)
ax.text(1700, 28, 'best orbit at his distance', color=INK, fontsize=8.6, ha='left', va='center'); ax.plot([1692.5, 1698.5], [28, 28], color=ORANGE, lw=1.6)
ax.text(1700, 19, 'his printed orbit', color=INK, fontsize=8.6, ha='left', va='center'); ax.plot([1692.5, 1698.5], [19, 19], color=BLUE, lw=1.6)
fig.savefig(P + 'img/leverrier-fit.png', facecolor=BG); plt.close(fig)
ne = int(early.sum())
out.append(f'picture 2: {len(D)} rows ({ne} early); the figures from {fg.min():+.1f} to {fg.max():+.1f}; the best orbit at his distance less the figures: early rms {np.sqrt(((best - fg)[:ne]**2).mean()):.2f}, modern rms {np.sqrt(((best - fg)[ne:]**2).mean()):.2f}; his printed orbit less the figures: early rms {np.sqrt(((orb - fg)[:ne]**2).mean()):.2f}, modern rms {np.sqrt(((orb - fg)[ne:]**2).mean()):.2f}; at 1690 {orb[0] - fg[0]:+.1f}; in the last row {orb[-1] - fg[-1]:+.1f}; his printed orbit from {orb.min():+.1f} to {orb.max():+.1f}')
open(P + 'plots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
