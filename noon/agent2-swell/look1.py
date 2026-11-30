"""look1.py STATION YEAR MONTH0 MONTHS OUT.png : a first look at the low-frequency part of the spectra over time (for my own eyes)."""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, calendar, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, HERE); import load
st, yr, m0, nm, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
t, f, e = load.read(st, yr); t0 = calendar.timegm((yr, m0, 1, 0, 0, 0)); t1 = t0 + nm * 30.5 * 86400
k = (t >= t0) & (t < t1); fk = (f >= 0.03) & (f <= 0.16); d = (t[k] - t0) / 86400; E = e[k][:, fk]
fig, ax = plt.subplots(figsize=(15, 4.6), dpi=110)
im = ax.pcolormesh(d, f[fk], np.log10(np.maximum(E.T, 0.03)), shading='nearest', cmap='viridis', vmin=-1.2, vmax=2.2)
ax.set_xlabel('days from 1.%d.%d' % (m0, yr)); ax.set_ylabel('frequency, Hz'); ax.set_title('%s: log10 of spectral density (m^2/Hz)' % st); fig.colorbar(im, ax=ax, pad=0.01)
ax.set_xticks(np.arange(0, nm * 30.5 + 1, 2)); ax.grid(alpha=0.15); fig.tight_layout(); fig.savefig(out); print(out, E.shape)
