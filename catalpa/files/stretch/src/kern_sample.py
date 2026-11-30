# The reanalysis's HIGH cloud along the line toward the Sun for the twilight passages at the further levels
# (~/kernel/out/pass_<set>_levels.csv), with the functions of the first sheet's sealed sampler (~/horizon/src/sample.py:
# the same line, the same mean of 3 x 3 grid cells, the whole hour nearest the passage), at arcs of -6 ... +18 degrees
# from the meter (+ toward the Sun), one degree apart. Whole-globe fields are fetched: a request names an hour and the
# variable and nothing else.
#   kern_sample.py first real|shifted [WORKERS]     the sets "inhand" and "new" (2024 to 2026)   -> out/cloud_first_<mode>.npz
#   kern_sample.py reserve real [WORKERS]           the set of 2016 to 2023                      -> out/cloud_reserve_<mode>.npz
# "shifted" takes the fields of the same hours five years earlier: cloud with the grain of real cloud and no bearing
# on these twilights, for trials. The output holds no place, but its rows are in the order of the private tables.
import sys, csv, time, importlib.util, datetime as dt
import numpy as np
from multiprocessing import Pool
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
HS = byp('hsample', '/home/agent1/horizon/src/sample.py'); tw, arco = HS.tw, HS.arco
ARCS = np.arange(-6, 19, 1.0); E20 = dt.datetime(2020, 1, 1)
def table(which):
    rows = []
    for s in (('inhand', 'new') if which == 'first' else ('reserve',)):
        for x in csv.DictReader(open(f'/home/agent1/kernel/out/pass_{s}_levels.csv')):
            if x['anom'] in ('', 'nan'): continue
            rows.append((s, x['unit'], float(x['t']), int(x['kind']), float(x['level']), float(x['depth']), float(x['anom']), float(x['lat']), float(x['lon'])))
    return rows
def job(a):
    hour, shift, idx, la, lo = a; when = E20 + dt.timedelta(hours=int(hour))
    if shift: when = HS.shifted(when)
    out = np.full((len(idx), len(ARCS)), np.nan, np.float32)
    try: out[:] = HS.pick(arco.field('high_cloud_cover', when), la, lo)
    except Exception as e: return idx, out, f'{when}: {str(e)[:80]}'
    return idx, out, None
if __name__ == '__main__':
    which, mode = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 6; R = table(which); n = len(R); t0 = time.time()
    t = np.array([r[2] for r in R]); lat = np.array([r[7] for r in R]); lon = np.array([r[8] for r in R])
    alt, az = tw.sun_altaz(t, lat, lon); la = np.empty((n, len(ARCS))); lo = np.empty((n, len(ARCS)))
    for k, a in enumerate(ARCS): la[:, k], lo[:, k] = tw.along(lat, lon, az, np.full(n, a))
    hour = np.rint(t / 3600.0).astype(int); jobs = [(h, mode == 'shifted', s, la[s], lo[s]) for h in np.unique(hour) for s in [np.where(hour == h)[0]]]
    print(f'{which}, {mode}: {n} passages in {len(jobs)} hours; one field an hour; {W} at a time', flush=True)
    if len(sys.argv) > 4 and sys.argv[4] == 'dry': sys.exit('dry run: nothing fetched')
    H = np.full((n, len(ARCS)), np.nan, np.float32); bad = []
    with Pool(W) as pool:
        for k, (idx, out, err) in enumerate(pool.imap_unordered(job, jobs, chunksize=4)):
            H[idx] = out
            if err: bad.append(err)
            if (k + 1) % 2000 == 0: print(f'   {k + 1} hours, {time.time() - t0:.0f} s, hours that failed so far: {len(bad)}', flush=True)
    np.savez_compressed(f'/home/agent1/kernel/out/cloud_{which}_{mode}.npz', H=H, arcs=ARCS, hour=hour)
    print(f'done in {time.time() - t0:.0f} s; passages with every value: {int((~np.isnan(H).any(axis=1)).sum())} of {n}; hours that failed: {len(bad)}'); [print('   ', b) for b in bad[:6]]
