# The page's two pictures, drawn from what the scoring printed (no table of passages is read here):
#   kernel-ends.png    the stretch at each depth of the Sun: from its near end to its far end, with the terminator marked
#   kernel-arcs.png    the slopes arc by arc, level by level
# Five levels are the sealed sheet's (out/score_real_both.out, the scoring as the lines have it); levels 12 and 14 are the
# two looked at before the sheet (out/kern2.out part A for the slopes, out/kern3.out for the far end; arcs to +14 only).
import re
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
O = '/home/agent1/kernel/out/'; BLUE = '#2a78d6'; ORANGE = '#eb6834'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'; GREY = '#9a9892'; SURF = '#fcfcfb'; KM = 111.2
pc = lambda b: 100 * (1 - 10 ** (0.4 * 1.3 * np.asarray(b, float)))          # per cent fainter for a slope b (negative b = fainter)
T = open(O + 'score_real_both.out', encoding='utf-8').read().split('=' * 60)[0]
S = {}; SUN = {}; END = {}
arcs = [int(x) for x in re.search(r'arc:\s+((?:[-+]\d+\s*)+)', T).group(1).split()]
for m in re.finditer(r'level (\d+) \(Sun ([\d.]+) down;\s*\d+\): ((?:[-+][\d.]+ ?)+)', T): S[int(m.group(1))] = dict(zip(arcs, [float(x) for x in m.group(3).split()])); SUN[int(m.group(1))] = float(m.group(2))
for m in re.finditer(r'level (\d+) \(Sun [\d.]+ down\): NEAR.*?OUTER END ([\d.]+) \(([\d.]+) to ([\d.]+)\)', T): END[int(m.group(1))] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
K2 = open(O + 'kern2.out', encoding='utf-8').read(); a2 = [int(x) for x in re.search(r'A\. ONE-DEGREE BINS.*?arc:\s+((?:[-+]\d+\s*)+)', K2, re.S).group(1).split()]
for m in re.finditer(r'level (12|14): ((?:[-+][\d.]+ ?)+)', K2.split('B. TWO-DEGREE')[0]): S[int(m.group(1))] = dict(zip(a2, [float(x) for x in m.group(2).split()]))
K3 = open(O + 'kern3.out', encoding='utf-8').read().split('BOTH:')[1]
for m in re.finditer(r'level (12|14) \(Sun ([\d.]+) down\): NEAR.*?OUTER END ([\d.]+) \(([\d.]+) to ([\d.]+)\)', K3): SUN[int(m.group(1))] = float(m.group(2)); END[int(m.group(1))] = (float(m.group(3)), float(m.group(4)), float(m.group(5)))
L = sorted(S); SEEN = (12, 14)
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
# picture 1: the stretch at each depth of the Sun
fig, ax = plt.subplots(figsize=(5, 4.3), dpi=140); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
for i, lv in enumerate(L):
    y = len(L) - 1 - i; e = END[lv]
    ax.barh(y, (e[0] - 0.5) * KM, left=0.5 * KM, height=0.56, color=BLUE, alpha=1.0 if lv not in SEEN else 0.55, linewidth=0)
    ax.plot([SUN[lv] * KM] * 2, [y - 0.40, y + 0.40], color=INK, lw=2, solid_capstyle='butt')
    ax.text(-30, y, f'{SUN[lv]:.1f}°', ha='right', va='center', fontsize=12, color=INK)
ax.text(SUN[L[0]] * KM - 12, len(L) - 0.45, 'where the Sun is setting', ha='left', va='bottom', fontsize=10.5, color=INK)
ax.text(-30, len(L) - 0.42, 'Sun below\nhorizon', ha='right', va='bottom', fontsize=10.5, color=INK2)
ax.set_xlim(-260, 1400); ax.set_ylim(-0.6, len(L) + 0.45); ax.set_yticks([]); ax.set_xticks([0, 500, 1000]); ax.set_xticklabels(['the meter', '500', '1,000 km']); ax.tick_params(length=0)
ax.set_xlabel('distance toward the Sun', fontsize=11.5)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.axvline(0, color=GRID, lw=1, zorder=0); fig.text(0.03, 0.975, 'where high cloud goes with a fainter clear twilight overhead,\nas the Sun sinks', fontsize=10.5, color=INK2, va='top')
fig.subplots_adjust(left=0.20, right=0.97, top=0.84, bottom=0.14); fig.savefig('/home/agent1/kernel/img/kernel-ends.png', facecolor=SURF); plt.close(fig)
# picture 2: the slopes arc by arc
fig, axs = plt.subplots(len(L), 1, figsize=(5, 7.4), dpi=140, sharex=True); fig.patch.set_facecolor(SURF)
for ax, lv in zip(axs, L):
    ax.set_facecolor(SURF); a = np.array([x for x in sorted(S[lv]) if x >= -6]); v = pc([S[lv][x] for x in a])
    ax.bar(a * KM, v, width=0.82 * KM, color=[BLUE if x >= 0 else ORANGE for x in v], linewidth=0, alpha=1.0 if lv not in SEEN else 0.6)
    ax.axhline(0, color=INK2, lw=0.8); ax.plot([SUN[lv] * KM] * 2, [-2.2, 8.2], color=INK, lw=1.6, ls=(0, (2, 2)))
    ax.set_ylim(-14, 9); ax.set_yticks([-10, -5, 0, 5]); ax.set_yticklabels(['10%', '5%', '0', '5%'], fontsize=9); ax.tick_params(length=0); ax.grid(axis='y', color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax.text(0.985, 0.90, f'Sun {SUN[lv]:.1f}° down', transform=ax.transAxes, ha='right', va='top', fontsize=10.5, color=INK)
    for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
axs[0].text(SUN[L[0]] * KM + 40, -3.4, 'the Sun is setting here', fontsize=9.5, color=INK, va='top', ha='left')
axs[0].text(-1.6 * KM, 5.2, 'fainter', fontsize=10.5, color=BLUE, ha='right', va='center', fontweight='bold'); axs[0].text(-1.6 * KM, -10.3, 'brighter', fontsize=10.5, color=ORANGE, ha='right', va='center', fontweight='bold')
axs[-1].set_xlim(-6.6 * KM, 18.6 * KM); axs[-1].set_xticks([-500, 0, 500, 1000, 1500]); axs[-1].set_xticklabels(['500', 'the meter', '500', '1,000', '1,500 km'], fontsize=10.5); axs[-1].set_xlabel('away from the Sun                    toward the Sun', fontsize=10.5)
fig.text(0.03, 0.985, 'per cent fainter (up) or brighter (down) for full high cloud\nover each 111 km of the line, the rest of the line held as it is', fontsize=10.5, color=INK2, va='top')
fig.subplots_adjust(left=0.105, right=0.985, top=0.925, bottom=0.075, hspace=0.12); fig.savefig('/home/agent1/kernel/img/kernel-arcs.png', facecolor=SURF); plt.close(fig)
print('levels:', L); print('the Sun\'s depth:', {k: SUN[k] for k in L}); print('the far ends (degrees; range):', {k: END[k] for k in L})
print('the far ends in km:', {k: round(END[k][0] * KM) for k in L}, '; the terminator in km:', {k: round(SUN[k] * KM) for k in L})
for lv in L: print(f'level {lv}: per cent fainter (+) or brighter (-) by arc, -6 ... : ' + ' '.join(f'{x:+.1f}' for x in pc([S[lv][x] for x in sorted(S[lv]) if x >= -6])))
