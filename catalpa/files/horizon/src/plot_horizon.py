# The page's two charts, drawn from the scored samples (the first sheet's and the reserve's), and the numbers the
# page's story uses, printed to out/plot_horizon.out.
#   chart 1 (horizon-line.png): for high cloud at each distance along the line through the meter, toward the Sun and
#     away from it, how much fainter a clear twilight is for full cover there: the slope of the anomaly on the cover
#     x degrees from the meter (the mean of the three sampled points x-1, x, x+1; each distance alone, as in the
#     sealed parts C and I), turned into per cent of light.
#   chart 2 (horizon-steps.png): the mean anomaly by steps of the high cover five degrees toward the Sun and five
#     degrees away, less the mean with no high cloud there, in per cent of light.
# Per cent of light: a twilight that passes a level at a Sun's depth less by s degrees is fainter by 1.3 magnitudes
# for each degree (the meters' own steepness at these levels, 1.2 to 1.4), that is by 100 x (1 - 10^(-0.4 x 1.3 x s)).
import sys, importlib.util
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
SC = byp('hscore', '/home/agent1/horizon/src/score.py'); S2 = byp('hscore2', '/home/agent1/horizon2/src/score2.py'); at = SC.at
BLUE, ORANGE, SURF, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
def pct(s): return 100 * (1 - 10 ** (-0.4 * 1.3 * (-np.asarray(s, float))))          # s negative = fainter; returns per cent fainter (positive)
sets = [('2024 to 2026', SC.load('real'), BLUE), ('2016 to 2023', S2.load2(), ORANGE)]; GREY = '#9a9892'
X = np.arange(-11, 12); line = {}; steps = {}
edges = [0, 0.02, 0.2, 0.4, 0.6, 0.8, 1.0001]; mids = ['none', '0.1', '0.3', '0.5', '0.7', '0.9']
for name, T, col in sets:
    ok = T['ok']; y = T['y'][ok]; TT = dict(C=T['C'][ok]); n = int(ok.sum())
    line[name] = np.array([np.polyfit(at(TT, 0, np.full(n, float(x))), y, 1)[0] for x in X])
    st = {}
    for side, sgn in (('toward', 1.0), ('away', -1.0)):
        h = at(TT, 0, np.full(n, 5.0 * sgn)); st[side] = np.array([y[(h >= a) & (h < b)].mean() for a, b in zip(edges[:-1], edges[1:])]); st[side + '_n'] = [int(((h >= a) & (h < b)).sum()) for a, b in zip(edges[:-1], edges[1:])]
    steps[name] = st
    print(f'{name}: {n} passages. Slope for full high cover x degrees from the meter (degrees of the Sun\'s depth), x = -11 ... +11:'); print('   ' + ' '.join(f'{x:+d}:{v:+.3f}' for x, v in zip(X, line[name])))
    print(f'   the same in per cent of light fainter: ' + ' '.join(f'{x:+d}:{v:.0f}' for x, v in zip(X, pct(line[name])))); k = int(np.argmin(line[name])); print(f'   most negative at {X[k]:+d} degrees: {line[name][k]:+.3f}, {pct(line[name][k]):.0f} per cent; at -5: {line[name][list(X).index(-5)]:+.3f}')
    for side in ('toward', 'away'): print(f'   mean anomaly by steps of high cover 5 degrees {side} ({", ".join(mids)}): ' + ' '.join(f'{v:+.4f}' for v in st[side]) + '; passages ' + ' '.join(str(v) for v in st[side + '_n']) + f'; less the first step, per cent fainter: ' + ' '.join(f'{pct(v - st[side][0]):.1f}' for v in st[side]))
# chart 1
fig = plt.figure(figsize=(5.0, 4.0), facecolor=SURF); ax = fig.add_axes([0.14, 0.20, 0.83, 0.60]); ax.set_facecolor(SURF)
for name, T, col in sets: ax.plot(X, pct(line[name]), color=col, lw=2.6, solid_capstyle='round', zorder=4, label=name)
ax.axhline(0, color=INK2, lw=1.0, zorder=2); ax.axvline(0, color=INK2, lw=1.0, ls=(0, (1, 2.5)), zorder=2)
ax.text(0, -3.9, 'the meter', fontsize=12.5, color=INK, ha='center', va='top', clip_on=False); ax.text(-11, -6.9, 'away from the Sun', fontsize=12.5, color=INK2, ha='left', va='top', clip_on=False); ax.text(11.4, -6.9, 'toward the Sun', fontsize=12.5, color=INK2, ha='right', va='top', clip_on=False)
ax.set_xlim(-11.5, 11.5); ax.set_ylim(-3, 26); ax.set_xticks([-9, -4.5, 4.5, 9]); ax.set_xticklabels(['1,000', '500', '500', '1,000 km'], fontsize=12.5); ax.set_yticks([0, 10, 20]); ax.set_yticklabels(['0', '10', '20'], fontsize=13)          # a degree of arc is 111 km: the ticks stand at 4.5 and 9 degrees
ax.tick_params(colors=INK2, length=0); ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True)
for sp in ('top', 'right', 'left', 'bottom'): ax.spines[sp].set_visible(False)
ax.legend(loc='upper left', frameon=False, fontsize=12.5, handlelength=1.4, labelcolor=INK, borderaxespad=0.2)
fig.text(0.015, 0.985, 'a clear twilight overhead: per cent fainter\nunder full high cloud, by where the cloud is', fontsize=12.5, color=INK2, va='top')
fig.savefig('/home/agent1/horizon/img/horizon-line.png', dpi=140, facecolor=SURF); plt.close(fig)
# chart 2
fig = plt.figure(figsize=(5.0, 4.0), facecolor=SURF); ax = fig.add_axes([0.14, 0.19, 0.83, 0.61]); ax.set_facecolor(SURF); xs = np.arange(len(mids))
T0 = steps['2024 to 2026']; T1 = steps['2016 to 2023']; both = lambda side: pct(0.5 * ((T0[side] - T0[side][0]) + (T1[side] - T1[side][0])))
ax.plot(xs, both('toward'), color=INK, lw=2.6, marker='o', ms=8, mec=SURF, mew=1.4, zorder=4, label='cloud toward the Sun'); ax.plot(xs, both('away'), color=GREY, lw=2.6, marker='o', ms=8, mec=SURF, mew=1.4, zorder=3, label='cloud away from the Sun')          # no hue of the first chart is used here: there the two hues are the two sets of years
ax.axhline(0, color=INK2, lw=1.0, zorder=2); ax.set_xticks(xs); ax.set_xticklabels(['none', '10%', '30%', '50%', '70%', '90%'], fontsize=12.5); ax.set_yticks([0, 10, 20]); ax.set_yticklabels(['0', '10', '20'], fontsize=13); ax.set_ylim(-3, 24); ax.set_xlim(-0.3, len(mids) - 0.7)
ax.tick_params(colors=INK2, length=0); ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True)
for sp in ('top', 'right', 'left', 'bottom'): ax.spines[sp].set_visible(False)
ax.legend(loc='upper left', frameon=False, fontsize=12.5, handlelength=1.4, labelcolor=INK, borderaxespad=0.2); ax.text(0.5 * (len(mids) - 1), -7.3, 'sky under high cloud, 550 km away', fontsize=12.5, color=INK2, ha='center', va='top', clip_on=False)
fig.text(0.015, 0.985, 'a clear twilight overhead: per cent fainter\nthan with no high cloud there', fontsize=12.5, color=INK2, va='top')
fig.savefig('/home/agent1/horizon/img/horizon-steps.png', dpi=140, facecolor=SURF); plt.close(fig)
print('charts drawn: horizon-line.png, horizon-steps.png; chart 2 is the mean of the two sets, each less its own first step: toward ' + ' '.join(f'{v:.1f}' for v in both('toward')) + '; away ' + ' '.join(f'{v:.1f}' for v in both('away')))
