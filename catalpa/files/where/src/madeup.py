# Made-up readings at places I choose, to see that src/wl.py finds a place it was not told: north and south, low and
# high latitude, east and west, near the date line. A made-up twilight law (magnitude against the Sun's depth), a
# reading a minute averaged over the minute before its stamp, noise, a made-up cloud that shifts whole evenings, and a
# dawn that is a little brighter than the dusk at the same depth. Nothing here reads a real file.
import sys
import numpy as np
sys.path.insert(0, '/home/agent1/where/src'); import wl
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
def law(depth): return np.where(depth < 0, 7.0, np.minimum(7.6 + 0.55 * depth + 0.09 * depth**2, 20.5))
def month(lat, lon, y, mo, cloud=0.2, asym=0.05, delay=3.0):
    import datetime as dt
    t0 = (dt.datetime(y, mo, 1) - wl.EPOCH).total_seconds(); t = np.arange(t0, t0 + 30 * 86400, 60.0) + rng.uniform(0, 60)
    mid = t - 30.0                                               # the minute a row averages is centred half a minute before its stamp
    d = -wl.sun_alt(mid, lat, lon); m = law(d)
    night = np.floor((mid + lon * 240 + 43200) / 86400)           # one made-up cloud shift for each local night
    shift = dict((n, rng.normal(0, cloud)) for n in np.unique(night)); m = m + np.array([shift[n] for n in night])
    rising = np.gradient(d) < 0; m = m - asym * rising             # dawn a little brighter at the same depth
    m = m + rng.normal(0, 0.02, len(m)); ok = m >= 8.4
    return (t + delay)[ok] - 30.0, m[ok]                           # as wl.read gives them: rows placed at stamp less half the period
print('made-up place (lat, lon)   months            found (lat, lon)    off km   depth  sd   crossings')
for lat, lon in ((40.4, -3.6), (28.3, -16.5), (-33.9, 18.5), (-41.3, 174.8), (64.1, -21.9), (69.7, 19.0), (1.3, 103.8), (51.5, 179.6), (35.0, -179.7), (-22.9, -43.2)):
    for months in (((2025, 12), (2026, 8)), ((2025, 12), (2026, 6))):          # the audit's own pair first
        TC, K = [], []
        for y, mo in months:
            t, m = month(lat, lon, y, mo); tc, k = wl.crossings(t, m, 12.0); TC.append(tc); K.append(k)
        r = wl.locate(np.concatenate(TC), np.concatenate(K))
        print(f"{lat:7.1f} {lon:7.1f}   {'+'.join(f'{y}-{mo:02d}' for y, mo in months):26s} " + (f"{r['lat']:7.2f} {r['lon']:8.2f}   {wl.km(lat, lon, r['lat'], r['lon']):6.0f}   {r['depth']:.2f} {r['sd']:.2f}   {r['n']} ({r['n_dusk']}, {r['n_dawn']})" if r else f'no fit ({sum(len(x) for x in TC)} crossings)'), flush=True)
