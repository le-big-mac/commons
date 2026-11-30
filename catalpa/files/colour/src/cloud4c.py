# The reanalysis's cloud for the four-channel units' twilights (out/tw4c.npz; the moment the Sun is 6 degrees down; the
# whole hour nearest it; the mean of 3 x 3 grid cells), with the functions of the first page's sealed sampler.
#   cloud4c.py over [WORKERS]   total cloud cover over the meter only            -> out/cloud4c_over.npz   (for the clear rule)
#   cloud4c.py line [WORKERS]   high cloud at arcs -6 ... +18 toward the Sun     -> out/cloud4c_line.npz
#   cloud4c.py lineshift [W]    the same of five years earlier (for trials)      -> out/cloud4c_lineshift.npz
# Whole-globe fields are fetched: a request names an hour and a variable and nothing else.
import sys, csv, time, importlib.util, datetime as dt
import numpy as np
from multiprocessing import Pool
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
HS = byp('hsample', '/home/agent1/horizon/src/sample.py'); tw, arco = HS.tw, HS.arco
ARCS = np.arange(-6, 19, 1.0); E20 = dt.datetime(2020, 1, 1)
def job(a):
    hour, var, shift, idx, la, lo = a; when = E20 + dt.timedelta(hours=int(hour))
    if shift: when = HS.shifted(when)
    out = np.full(la.shape, np.nan, np.float32)
    try: out[:] = HS.pick(arco.field(var, when), la, lo)
    except Exception as e: return idx, out, f'{when}: {str(e)[:80]}'
    return idx, out, None
if __name__ == '__main__':
    mode = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 6; Z = np.load('/home/agent1/colour/out/tw4c.npz'); t = Z['t']; U = Z['unit']; n = len(t); t0 = time.time()
    P = {r['unit']: (float(r['lat']), float(r['lon'])) for r in csv.DictReader(open('/home/agent1/colour/out/tw4c_places.private.csv'))}
    lat = np.array([P[u][0] for u in U]); lon = np.array([P[u][1] for u in U]); arcs = np.array([0.0]) if mode == 'over' else ARCS
    alt, az = tw.sun_altaz(t, lat, lon); la = np.empty((n, len(arcs))); lo = np.empty((n, len(arcs)))
    for k, a in enumerate(arcs): la[:, k], lo[:, k] = tw.along(lat, lon, az, np.full(n, a))
    hour = np.rint(t / 3600.0).astype(int); var = 'total_cloud_cover' if mode == 'over' else 'high_cloud_cover'
    jobs = [(h, var, mode == 'lineshift', s, la[s], lo[s]) for h in np.unique(hour) for s in [np.where(hour == h)[0]]]
    print(f'{mode}: {n} twilights in {len(jobs)} hours; {var}; {W} at a time', flush=True); H = np.full((n, len(arcs)), np.nan, np.float32); bad = []
    with Pool(W) as pool:
        for k, (idx, out, err) in enumerate(pool.imap_unordered(job, jobs, chunksize=4)):
            H[idx] = out
            if err: bad.append(err)
    np.savez_compressed(f'/home/agent1/colour/out/cloud4c_{mode}.npz', H=H, arcs=arcs, hour=hour)
    print(f'done in {time.time() - t0:.0f} s; twilights with every value: {int((~np.isnan(H).any(axis=1)).sum())} of {n}; hours that failed: {len(bad)}'); [print('   ', b) for b in bad[:5]]
