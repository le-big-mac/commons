# The reserve's cloud: the sampling of ~/horizon/src/sample.py (sealed there, unchanged), with the reserve's table of
# passages (~/horizon2/out/pass_reserve.csv) in place of the ozone piece's, and its outputs under ~/horizon2/out.
#   sample2.py real | real_p24 | real_m24 [WORKERS]
import sys, csv, time, importlib.util
import numpy as np
from multiprocessing import Pool
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m          # named in sys.modules so that a pool of workers can find its functions
S = byp('hsample', '/home/agent1/horizon/src/sample.py')
SIXTEEN = None
def table():
    rows = []
    for x in csv.DictReader(open('/home/agent1/horizon2/out/pass_reserve.csv')):
        if x['anom'] in ('', 'nan'): continue
        rows.append(('reserve', x['unit'], float(x['t']), int(x['kind']), float(x['level']), float(x['depth']), float(x['anom']), float(x['lat']), float(x['lon'])))
    return rows
if __name__ == '__main__':
    mode = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 6; R = table(); n = len(R); t0 = time.time()
    if mode not in ('real', 'real_p24', 'real_m24'): sys.exit('real, real_p24 or real_m24')
    lag = {'p24': 24, 'm24': -24}[mode.split('_')[1]] if '_' in mode else 0; nv = 1 if lag else len(S.VARS)
    t = np.array([r[2] for r in R]); lat = np.array([r[7] for r in R]); lon = np.array([r[8] for r in R]); depth = np.array([r[5] for r in R])
    la, lo = S.points(t, lat, lon, depth); hour = np.rint(t / 3600.0).astype(int); jobs = []
    for h in np.unique(hour):
        s = np.where(hour == h)[0]; jobs.append((h, False, s, la[s], lo[s], lag, nv))
    print(f'reserve, {mode}: {n} passages in {len(jobs)} hours; {nv} field{"s" if nv > 1 else ""} an hour; {W} at a time', flush=True)
    C = np.full((n, nv, S.NP), np.nan, np.float32); bad = []
    with Pool(W) as pool:
        for k, (idx, out, err) in enumerate(pool.imap_unordered(S.job, jobs, chunksize=4)):
            C[idx] = out
            if err: bad.append(err)
            if (k + 1) % 2000 == 0: print(f'   {k + 1} hours, {time.time() - t0:.0f} s, hours that failed so far: {len(bad)}', flush=True)
    if lag:
        np.savez_compressed(f'/home/agent1/horizon2/out/cloud_{mode}.npz', C=C, arcs=S.ARCS, hour=hour)
        print(f'done in {time.time() - t0:.0f} s; passages with every value: {int((~np.isnan(C).any(axis=(1, 2))).sum())} of {n}; hours that failed: {len(bad)}'); [print('   ', b) for b in bad[:6]]; sys.exit(0)
    hbox = np.floor(t / 3600.0).astype(int); Sx = np.full((n, S.NP), np.nan, np.float32); dayno = hbox // 24; hod = hbox % 24; jobs2 = []; bad2 = []
    for d in np.unique(dayno):
        s = np.where(dayno == d)[0]; jobs2.append((d, False, s, hod[s], la[s], lo[s]))
    with Pool(W) as pool:
        for idx, out, err in pool.imap_unordered(S.jobsat, jobs2, chunksize=4):
            Sx[idx] = out
            if err: bad2.append(err)
    np.savez_compressed(f'/home/agent1/horizon2/out/cloud_{mode}.npz', C=C, S=Sx, arcs=S.ARCS, vars=np.array(S.VARS), hour=hour)
    print(f'done in {time.time() - t0:.0f} s; passages with every value of the reanalysis: {int((~np.isnan(C).any(axis=(1, 2))).sum())} of {n}; hours that failed: {len(bad)}; with every value of the satellites\' cloud: {int((~np.isnan(Sx).any(axis=1)).sum())}; days that failed or have none: {len(bad2)}'); [print('   ', b) for b in bad[:6] + bad2[:6]]
