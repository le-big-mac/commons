# The two pictures of the page "Where Rome laid out the fields, the churches keep the surveyors' lines".
#   plots_roman.py     writes page/img/roman-heap.png and roman-unit.png, each with a .out record of what it draws
import sys, os, csv, math
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'sheet'); import score_roman as S
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 8.5, 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK, 'font.family': 'DejaVu Sans'})
O = RM + 'page/img/'
def heap():
    W = S.read(); F = W['F']; k = [r[0] for r in W['rom']]; az = np.array([r[1] for r in W['rom']]); tn = np.array([F[q]['tn'] for q in k]); m = np.abs(tn) >= S.OFF; dg, dc = S.dg_dc(az[m], tn[m]); n = int(m.sum())
    e = np.arange(0, 46, 5.0); hg = np.histogram(dg, e)[0]; hc = np.histogram(dc, e)[0]; hg[0] = int((dg <= 5).sum()); hg[1] = int(((dg > 5) & (dg <= 10)).sum()); hc[0] = int((dc <= 5).sum()); hc[1] = int(((dc > 5) & (dc <= 10)).sum())
    fig, ax = plt.subplots(figsize=(4.0, 3.5), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG); x = np.arange(len(hg)); w = 0.38
    ax.bar(x - w / 2 - 0.01, 100.0 * hg / n, w, color=BLUE, label='from the nearer line of the Roman grid'); ax.bar(x + w / 2 + 0.01, 100.0 * hc / n, w, color=ORANGE, label='from north-south or east-west')
    ax.axhline(100.0 / 9, color=INK2, lw=0.8, ls=(0, (3, 2))); ax.text(8.45, 100.0 / 9 + 0.8, 'by chance', ha='right', va='bottom', color=INK2, fontsize=8.5)
    ax.text(x[0] - w / 2, 100.0 * hg[0] / n + 0.8, f'{100.0 * hg[0] / n:.0f}', ha='center', va='bottom', fontsize=8.5); ax.text(x[0] + w / 2 + 0.02, 100.0 * hc[0] / n + 0.8, f'{100.0 * hc[0] / n:.0f}', ha='center', va='bottom', fontsize=8.5)
    ax.set_xticks(x); ax.set_xticklabels(['0-5', '5-10', '10-15', '15-20', '20-25', '25-30', '30-35', '35-40', '40-45'], fontsize=8.5, rotation=45, ha='right'); ax.set_xlabel('degrees the church is turned from that line'); ax.set_ylabel('churches in a hundred')
    ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(length=0)
    ax.legend(frameon=False, fontsize=8.5, loc='upper right', bbox_to_anchor=(1.0, 0.93), handlelength=1.2)
    fig.suptitle('The churches lie along the Roman grid', x=0.02, ha='left', fontsize=9.5, fontweight='bold'); fig.text(0.02, 0.915, f'the same {n} churches of northern Italy, measured two ways', ha='left', fontsize=8.5, color=INK2)
    fig.subplots_adjust(left=0.13, right=0.98, top=0.87, bottom=0.21); fig.savefig(O + 'roman-heap.png', facecolor=BG); plt.close(fig)
    with open(O + 'roman-heap.out', 'w', encoding='utf-8') as f:
        f.write(f'roman-heap.png: {n} usable outlines in the Roman fields whose grid is turned {S.OFF:.0f} degrees or more\n'); f.write('step (degrees) | from the grid: count, in a hundred | from the compass: count, in a hundred\n')
        for i in range(len(hg)): f.write(f'{int(e[i])}-{int(e[i + 1])} | {hg[i]} {100.0 * hg[i] / n:.1f} | {hc[i]} {100.0 * hc[i] / n:.1f}\n')
        f.write(f'the first step holds the outlines at 5 degrees or less, as line R2 counts them: {hg[0]} of {n} = {hg[0] / n:.3f} and {hc[0]} of {n} = {hc[0] / n:.3f}; a direction drawn anyhow: 11.1 in a hundred in every step\n')
CONTROL = ['poland', 'denmark', 'czech-republic', 'sweden', 'norway', 'finland', 'ireland-and-northern-ireland']
def arms(cs):
    Sp = []; nf = 0
    for c in cs:
        for r in csv.DictReader(open(RM + f'out/fields/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            nf += 1
            if float(r['R']) < S.RFLAG: continue
            for a in 'en':
                if float(r[a + 'A']) >= S.AMIN and float(r[a + 'km']) >= S.KMMIN: Sp.append(float(r[a + 'S']))
    return np.array(Sp), nf
def unit():
    e = np.arange(600, 821, 10.0); si, ni = arms(['italy']); sc, nc = arms(CONTROL); hi = np.histogram(si, e)[0]; hc = np.histogram(sc, e)[0]
    fig, axs = plt.subplots(2, 1, figsize=(4.0, 4.3), dpi=180, sharex=True); fig.patch.set_facecolor(BG); x = (e[:-1] + e[1:]) / 2
    for ax, h, col, lab in ((axs[0], hi, BLUE, f'Italy: {len(si)} runs of roads'), (axs[1], hc, ORANGE, f'seven countries Rome\nnever surveyed: {len(sc)} runs,\nall Polish or Danish')):
        ax.set_facecolor(BG); ax.bar(x, h, 8.4, color=col); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(length=0); ax.set_ylim(0, 28); ax.set_yticks([0, 10, 20])
        ax.text(0.01, 0.93, lab, transform=ax.transAxes, ha='left', va='top', fontsize=8.5, color=INK); ax.axvline(710.4, color=INK2, lw=0.8, ls=(0, (3, 2))); ax.set_ylabel('runs')
    axs[0].text(714, 17.5, '2,400 Roman feet', ha='left', va='top', fontsize=8.5, color=INK2); axs[0].text(x[10] - 1.5, hi[10] + 0.5, str(hi[10]), ha='center', va='bottom', fontsize=8.5); axs[1].text(x[15], hc[15] + 0.5, str(hc[15]), ha='center', va='bottom', fontsize=8.5)
    axs[1].set_xlabel('metres between evenly spaced roads')
    fig.suptitle('The surveyors\' unit, read off today\'s roads', x=0.02, ha='left', fontsize=9.5, fontweight='bold'); fig.subplots_adjust(left=0.12, right=0.98, top=0.92, bottom=0.11, hspace=0.12); fig.savefig(O + 'roman-unit.png', facecolor=BG); plt.close(fig)
    with open(O + 'roman-unit.out', 'w', encoding='utf-8') as f:
        f.write(f'roman-unit.png: the best even spacing of every run of roads (one arm of a field\'s road cross) that keeps the rule\'s conditions: a cross of strength {S.RFLAG} or more, evenness {S.AMIN} or more, {S.KMMIN:.0f} km of road or more along the arm; in steps of 10 m from 600 to 820 m\n')
        f.write(f'Italy: {ni} fields, {len(si)} such runs; between 600 and 820 m: {int(hi.sum())}; in 700 to 720 m: {int(((si >= 700) & (si <= 720)).sum())}\n'); f.write(f'seven countries ({", ".join(CONTROL)}): {nc} fields, {len(sc)} such runs; between 600 and 820 m: {int(hc.sum())}; in 700 to 720 m: {int(((sc >= 700) & (sc <= 720)).sum())}; in 740 to 770 m: {int(((sc >= 740) & (sc <= 770)).sum())}\n')
        f.write('step (m) | Italy | the seven\n')
        for i in range(len(hi)): f.write(f'{int(e[i])}-{int(e[i + 1])} | {hi[i]} | {hc[i]}\n')
if __name__ == '__main__': heap(); unit(); print(open(O + 'roman-heap.out').read()); print(open(O + 'roman-unit.out').read())
