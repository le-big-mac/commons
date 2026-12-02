# A look after the scoring of 2 Dec 2026 (not sealed): the Battery's storm inside the daily issues.
# usage: python -I after_w7.py
import numpy as np, sys, os, csv, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from tide import load_noaa, when, day_of, STATIONS
rms = lambda v: 100 * np.sqrt(np.mean(np.asarray(v) ** 2))
for st in STATIONS:
    name = STATIONS[st][0]
    t, y = load_noaa(st, 'water_level'); tp, yp = load_noaa(st, 'predictions')
    a, b = day_of('2026-11-25 18:00'), day_of('2026-12-02 18:00')
    mk = (t > a) & (t <= b + 1e-9) & (np.abs((t * 24) % 1.0) < 1e-6); th, g = t[mk], 100 * (y[mk] - np.interp(t[mk], tp, yp))
    print(f'{name}: observed less the published tide, hourly, 25 Nov 18:00 to 2 Dec 18:00 UTC: n {len(g)}, mean {g.mean():+.1f}, least {g.min():+.1f} at {when(th[g.argmin()])}, most {g.max():+.1f} at {when(th[g.argmax()])}')
    if 'Battery' in name:
        hi = th[g > 50]; print(f'   hours more than 50 cm above the published tide: {len(hi)}, from {when(hi.min())} to {when(hi.max())}; more than 100 cm: {(g > 100).sum()} hours')
        for d0 in range(7):
            m2 = (th > a + d0) & (th <= a + d0 + 1 + 1e-9); print(f'   day {d0 + 1} (from {when(a + d0)}): mean {g[m2].mean():+6.1f}  least {g[m2].min():+6.1f}  most {g[m2].max():+6.1f}')
    for d in sorted(glob.glob(f'{HERE}/issues/2*')):
        if not os.path.exists(f'{d}/meta.txt'): continue
        meta = {l.split()[0]: day_of(' '.join(l.split()[2:4])) for l in open(f'{d}/meta.txt') if l.strip()}
        rows = list(csv.DictReader(open(f'{d}/forecast_{st}.csv'))); tf = np.array([day_of(r['UTC']) for r in rows]); col = lambda k: np.array([float(r[k]) for r in rows])
        om, on = col('mine_offset_m'), col('noaa_offset_m'); t0 = meta[st]; at = lambda v, h: 100 * np.interp(t0 + h / 24, tf, v)
        m3 = (th > t0 + 1e-9) & (th <= t0 + 3 + 1e-9)
        if m3.sum() < 65: continue
        gg = g[m3]; off = 100 * np.interp(th[m3], tf, on)
        print(f'   issue {os.path.basename(d)}: carried offset for the official tide at 1, 24, 48, 72 h: {at(on, 1):+.1f} {at(on, 24):+.1f} {at(on, 48):+.1f} {at(on, 72):+.1f} (mine {at(om, 1):+.1f} {at(om, 72):+.1f}); sea less published tide over its 72 h: mean {gg.mean():+.1f}; rms published {rms(gg / 100):.2f}, with offset {rms((gg - off) / 100):.2f}')
# added after the reader's report (2 Dec, evening): how far the two tides lie from each other over the seven days (lines added at the end, so earlier line numbers hold)
print()
for st in STATIONS:
    name = STATIONS[st][0]; rows = list(csv.DictReader(open(f'{HERE}/forecast_{st}.csv'))); tf = np.array([day_of(r['UTC']) for r in rows]); col = lambda k: np.array([float(r[k]) for r in rows])
    t, y = load_noaa(st, 'water_level'); a, b = day_of('2026-11-25 18:00'), day_of('2026-12-02 18:00'); mk = (t > a) & (t <= b + 1e-9) & (np.abs((t * 24) % 1.0) < 1e-6); th = t[mk]
    m, o = np.interp(th, tf, col('mine_m')), np.interp(th, tf, col('noaa_m')); d = 100 * (m - o); em, eo = 100 * (y[mk] - m), 100 * (y[mk] - o)
    print(f'{name}: over the seven days, hourly (n {len(th)}), scatter with the mean removed, cm: my tide less the official tide {d.std():.2f}; sea less my tide {em.std():.2f}; sea less the official tide {eo.std():.2f}')
