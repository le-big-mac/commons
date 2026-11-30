"""look2.py STATION YEAR DAY0 DAYS OUT.png : the spectra with the ridge points and the fitted lines over them (for my own eyes)."""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, calendar, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, HERE); import load, detect
st, yr, d0, nd, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
t, f, e = load.read(st, yr); T0 = calendar.timegm((yr, 1, 1, 0, 0, 0)); a = T0 + d0 * 86400; b = a + nd * 86400
k = (t >= a) & (t < b); fk = (f >= 0.03) & (f <= 0.13); d = (t[k] - T0) / 86400
fig, ax = plt.subplots(figsize=(15, 5), dpi=110)
ax.pcolormesh(d, f[fk], np.log10(np.maximum(e[k][:, fk].T, 0.03)), shading='nearest', cmap='viridis', vmin=-1.2, vmax=2.2)
pts = detect.ridge_points(t, f, e); pk = (pts[:, 0] >= a) & (pts[:, 0] < b); ax.plot((pts[pk, 0] - T0) / 86400, pts[pk, 1], '.', color='white', ms=2.5, alpha=0.8)
for ev in json.load(open(HERE + 'events-%s-%d.json' % (st, yr))):
    if ev['last'] < a or ev['first'] > b: continue
    x = np.array([ev['first'], ev['last']]); y = ev['slope_hz_per_day'] / 86400 * (x - ev['t0']); ax.plot((x - T0) / 86400, y, '-', color='red', lw=1.6)
    ax.text((x[0] - T0) / 86400, y[0] - 0.006, '%.0f km' % ev['d_km'], color='red', fontsize=9)
ax.set_xlim(d0, d0 + nd); ax.set_ylim(0.03, 0.13); ax.set_xlabel('day of %d' % yr); ax.set_ylabel('Hz'); ax.set_xticks(np.arange(d0, d0 + nd + 0.01, 1)); ax.grid(alpha=0.15); ax.set_title(st); fig.tight_layout(); fig.savefig(out); print(out)
