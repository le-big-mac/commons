# AFTER THE FACT (not on the sealed sheet): looks at the scored pairing. Reads ~/horizon/out and the private tables; writes nothing there.
import sys, numpy as np, collections
import importlib.util
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
score = byp('hscore', '/home/agent1/horizon/src/score.py'); sample = score.sample          # by path: another program called score.py stands in a folder that sample.py puts first
T = score.load('real'); ok = T['ok']; y = T['y'][ok]; D = T['depth'][ok]; TT = dict(C=T['C'][ok]); t = T['t'][ok]
R = sample.table(); unit = np.array([r[1] for r in R])[ok]; lat = np.array([r[7] for r in R])[ok]
hT = score.at(TT, 0, D); hA = score.at(TT, 0, -D)
print('1. the anomaly by high cover at the terminator (three-point mean), in tenths: mean anomaly (degrees), its standard error, passages')
edges = [0, 0.02, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0001]
for a, b in zip(edges[:-1], edges[1:]):
    m = (hT >= a) & (hT < b); print(f'   cover {a:.2f} to {min(b, 1):.2f}: {y[m].mean():+.4f} +- {y[m].std() / np.sqrt(m.sum()):.4f}  ({int(m.sum())})')
print('   the same by cover AWAY from the Sun:')
for a, b in zip(edges[:-1], edges[1:]):
    m = (hA >= a) & (hA < b); print(f'   cover {a:.2f} to {min(b, 1):.2f}: {y[m].mean():+.4f} +- {y[m].std() / np.sqrt(m.sum()):.4f}  ({int(m.sum())})')
print(f'\n2. how much of the scatter: variance of the anomaly {y.var():.5f} (sd {y.std():.3f}); a straight line in the terminator\'s high cover carries {100 * np.corrcoef(hT, y)[0, 1] ** 2:.1f} in 100 of it (correlation {np.corrcoef(hT, y)[0, 1]:+.3f}); the cover away {100 * np.corrcoef(hA, y)[0, 1] ** 2:.2f} in 100')
print('\n3. meter by meter (meters with 100 or more passages): slope of the anomaly on high cover at the terminator')
sl = []
for u in np.unique(unit):
    m = unit == u
    if m.sum() >= 100 and hT[m].std() > 0.05: sl.append((np.polyfit(hT[m], y[m], 1)[0], int(m.sum()), float(np.median(lat[m]))))
s = np.array([x[0] for x in sl]); print(f'   meters: {len(sl)}; with a negative slope: {int((s < 0).sum())}; middle slope {np.median(s):+.3f}; quartiles {np.percentile(s, 25):+.3f} to {np.percentile(s, 75):+.3f}; least negative five: {np.round(np.sort(s)[-5:], 3)}; most negative five: {np.round(np.sort(s)[:5], 3)}')
for name, lo, hi in (('south of 0', -90, 0), ('0 to 35 N', 0, 35), ('35 to 45 N', 35, 45), ('north of 45 N', 45, 90)):
    q = [x[0] for x in sl if lo <= x[2] < hi]; print(f'   meters {name}: {len(q)}; middle slope {np.median(q):+.3f}' if q else f'   meters {name}: none')
print('\n4. month by month (all years together): slope on the terminator\'s high cover, passages')
import datetime as dt
mon = np.array([(dt.datetime(2020, 1, 1) + dt.timedelta(seconds=float(x))).month for x in t])
print('   ' + '; '.join(f'{k}: {np.polyfit(hT[mon == k], y[mon == k], 1)[0]:+.3f} ({int((mon == k).sum())})' for k in range(1, 13)))
print('\n5. the whole line, each sampled point alone (no three-point mean): slope of the anomaly on high cover at that arc from the meter (0 = overhead, + toward the Sun), level 12 and level 14 apart')
for lv in (12.0, 14.0):
    m = T['level'][ok] == lv; print(f'   level {lv:.0f} (Sun {np.median(D[m]):.1f} degrees down): ' + ' '.join(f'{a:+.0f}:{np.polyfit(TT["C"][m][:, 0, i], y[m], 1)[0]:+.3f}' for i, a in enumerate(sample.ARCS)))
