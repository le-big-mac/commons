# The model's stretch beside the measured one. Both as SHARES: each strip's (or arc's) dimming as a part in 100 of the sum
# over arcs +1 ... +14, so that the shapes can be set side by side with no scale fitted (the sizes are compared apart).
# Measured: the per-arc figures of the sealed scoring and of the two levels looked at before it (~/kernel/out/plot_kernel.out).
# Model: out/strips.pkl, broad band, strips of optical depth 1 (settings.md). Also draws img/model-shape.png.
import re, pickle, sys, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
S1 = byp('screen1', '/home/agent1/horizon/src/screen.py'); SUN, RESP = S1.SUN, S1.RESP
R = pickle.load(open('/home/agent1/cloudmodel/out/strips.pkl', 'rb')); LAMS = sorted(set(l for l, d in R))
def band(dep, key, lams):
    return sum(SUN[l] * RESP[l] * sum(R[(l, dep)][key]) for l in lams)
def model(dep, lams=None, kind='thick', xs=range(1, 15)):
    lams = lams or LAMS; c = band(dep, ('clear', 0), lams); return np.array([100 * (c - band(dep, (kind, x), lams)) / c for x in xs])          # per cent FAINTER
P = open('/home/agent1/kernel/out/plot_kernel.out', encoding='utf-8').read(); MEAS = {}
for m in re.finditer(r'level (\d+): per cent fainter \(\+\) or brighter \(-\) by arc, -6 \.\.\. : ((?:[-+][\d.]+ ?)+)', P): v = [float(x) for x in m.group(2).split()]; MEAS[int(m.group(1))] = np.array(v[7:21])          # arcs +1 ... +14
PAIRS = [(3.5, 10, 3.53, 6.15), (5.0, 12, 5.08, 7.90), (6.5, 14, 6.57, 9.95), (8.2, 16, 8.19, 10.95)]; A3 = np.arange(3, 15, 1.0); EG = np.arange(3.0, 13.5001, 0.05)
def step_end(v14):
    v = v14[2:]; W = np.array([np.clip(e + 0.5 - A3, 0, 1) for e in EG]); Pd = W @ v / (W ** 2).sum(axis=1); return EG[int(np.argmin(((v[None, :] - Pd[:, None] * W) ** 2).sum(axis=1)))]
print('SHAPE: parts in 100 of the whole (arcs +1 ... +14)'); ends = []
for dep, lv, sun, e_meas in PAIRS:
    mo = model(dep); me = MEAS[lv]; so = 100 * mo / mo.sum(); se = 100 * me / me.sum(); em = step_end(mo); ends.append((sun, e_meas, dep, em))
    print(f'\nSun {dep} down (measured: level {lv}, Sun {sun} down)'); print('   arc:       ' + ' '.join(f'{x:+5d}' for x in range(1, 15)))
    print('   measured:  ' + ' '.join(f'{x:5.1f}' for x in se)); print('   model:     ' + ' '.join(f'{x:5.1f}' for x in so))
    print(f'   how alike the two shapes are over the 14 arcs (correlation): {np.corrcoef(so, se)[0, 1]:+.2f}; the far end by the same step as the sealed scoring used: model {em:.2f}, measured {e_meas:.2f}; less the Sun\'s depth: model {em - dep:+.2f}, measured {e_meas - sun:+.2f}')
    print(f'   SIZE: the strongest single strip of the model takes {mo.max():.0f} in 100; the strongest measured arc {me.max():.1f}; the model\'s strips added (they overlap, so this overstates a full cover) {mo.sum():.0f}; the measured arcs added {me.sum():.0f}')
d = np.array([x[0] for x in ends]); em = np.array([x[1] for x in ends]); dm = np.array([x[2] for x in ends]); eo = np.array([x[3] for x in ends])
print(f'\nTHE FAR END AGAINST THE SUN\'S DEPTH over the four depths: model {np.polyfit(dm, eo, 1)[0]:+.2f} degree a degree; measured (these four levels) {np.polyfit(d, em, 1)[0]:+.2f}')
print('\nCOLOUR: blue\'s share of red\'s dimming (blue 425 and 475 nm; red 625 and 675 nm)')
for dep in (5.0, 6.5, 8.2):
    b = model(dep, [425, 475]); r = model(dep, [625, 675]); hi = int(round(dep)) + 3
    print(f'   Sun {dep} down: the near strips +1 to +3: {b[:3].sum() / r[:3].sum():.2f}; the far strips +4 to +{hi}: {b[3:hi].sum() / r[3:hi].sum():.2f}')
print('   measured at the one site (mean over the Sun 6, 7, 8 down): near (INNER) 0.27 (0.08 to 0.44); far (FAR) 0.09 (0.01 to 0.15)')
print('\nOVER THE METER (thin cloud, optical depth 0.2), light scattered once and twice only, per cent (+ = brighter): ' + '; '.join(f'Sun {dep} down {-model(dep, None, "thin", [0])[0]:+.1f}' for dep in (3.5, 5.0, 6.5, 8.2)))
print('   measured (cloud over the meter and a degree behind, sealed scoring): 9, 8, 11, 15, 18 in 100 BRIGHTER at the Sun 3.5 to 8.2 down. The check with every order of scattering is in overmc.out.')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE = '#2a78d6'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'; SURF = '#fcfcfb'; KM = 111.2
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, axs = plt.subplots(4, 1, figsize=(5, 6.2), dpi=140, sharex=True); fig.patch.set_facecolor(SURF); xs = np.arange(1, 15)
for ax, (dep, lv, sun, e_meas) in zip(axs, PAIRS):
    ax.set_facecolor(SURF); mo = model(dep); me = MEAS[lv]
    ax.bar(xs * KM, 100 * me / me.sum(), width=0.82 * KM, color=BLUE, linewidth=0); ax.plot(xs * KM, 100 * mo / mo.sum(), color=INK, lw=2, marker='o', ms=5, mfc=SURF, mew=1.6)
    ax.set_ylim(0, 27); ax.set_yticks([0, 10, 20]); ax.set_yticklabels(['0', '10', '20%'], fontsize=9.5); ax.tick_params(length=0); ax.grid(axis='y', color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax.text(0.985, 0.90, f'Sun {sun:.1f}° down', transform=ax.transAxes, ha='right', va='top', fontsize=10.5, color=INK)
    for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
axs[0].text(9.2 * KM, 13.5, 'measured', color=BLUE, fontsize=10.5, fontweight='bold', ha='left'); axs[0].text(9.2 * KM, 7.5, 'model', color=INK, fontsize=10.5, fontweight='bold', ha='left')
axs[-1].set_xlim(0.2 * KM, 14.8 * KM); axs[-1].set_xticks([500, 1000, 1500]); axs[-1].set_xticklabels(['500', '1,000', '1,500 km'], fontsize=10.5); axs[-1].set_xlabel('distance from the meter toward the Sun', fontsize=10.5)
fig.text(0.03, 0.985, 'each 111 km of the stretch, as a share of the whole dimming:\nthe meters, and the model with nothing fitted', fontsize=10.5, color=INK2, va='top')
fig.subplots_adjust(left=0.105, right=0.985, top=0.905, bottom=0.09, hspace=0.14); import os; os.makedirs('/home/agent1/cloudmodel/img', exist_ok=True); fig.savefig('/home/agent1/cloudmodel/img/model-shape.png', facecolor=SURF)
