# For every clear twilight with an anomaly (the private tables of ~/breath/out), the reanalysis's cloud cover at the
# hour of the passage, at points along the line toward the Sun and away from it, and at two points to the sides.
#   sample.py real [WORKERS]          the fields of the passages' own hours           -> out/cloud_real.npz
#   sample.py shifted [WORKERS]       the fields of the same hours FIVE YEARS EARLIER  -> out/cloud_shifted.npz
#                                     (cloud with the grain of real cloud and no bearing on these twilights: for trials)
#   sample.py real_p24 | real_m24 | shifted_p24 | shifted_m24 [WORKERS]
#                                     high cloud only, 24 hours after (p24) or before (m24) the hour: cloud that
#                                     cannot have stood in that twilight's light        -> out/cloud_<mode>.npz
# Points: arcs of -12 ... +14 degrees from the meter along the Sun's azimuth (0 is overhead; positive is toward the
# Sun), and one point to each side (the Sun's azimuth +90 and -90 degrees) at an arc equal to the Sun's depth. At each
# point the mean of the 3 x 3 grid cells round it (three quarters of a degree). Variables: high, medium, low and total
# cloud cover (ERA5: high is above about 6 km, medium 2 to 6 km, low below 2 km), and as a fifth the total cloud
# amount that satellites saw (CERES SYN1deg through NASA POWER: one-degree cells, the one cell that holds the point,
# as a share of 1; it ends on 31 August 2026 and later passages have none). For the reanalysis, whose fields are of
# the instant, the hour is the whole hour nearest the passage; for the satellites, whose figure is a mean over an hour,
# the hour that holds the passage. The requests name an hour and a variable and nothing else: whole-globe fields are fetched.
# The table that comes out holds no place, but its rows are in the order of the private tables, so it is private too.
import sys, csv, time, datetime as dt
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/horizon/src'); sys.path.insert(0, '/home/agent1/breath/src'); import arco, power, tw
VARS = ['high_cloud_cover', 'medium_cloud_cover', 'low_cloud_cover', 'total_cloud_cover']; ARCS = np.arange(-12, 15, 1.0); NP = len(ARCS) + 2; E20 = dt.datetime(2020, 1, 1)
def table():
    rows = []
    for fn in ('pass_inhand.csv', 'pass_new.csv'):
        for x in csv.DictReader(open('/home/agent1/breath/out/' + fn)):
            if x['anom'] in ('', 'nan'): continue
            rows.append((fn[5:-4], x['unit'], float(x['t']), int(x['kind']), float(x['level']), float(x['depth']), float(x['anom']), float(x['lat']), float(x['lon'])))
    return rows
def points(t, lat, lon, depth):
    """latitude and longitude of the NP points of each passage"""
    alt, az = tw.sun_altaz(t, lat, lon); la = np.empty((len(t), NP)); lo = np.empty((len(t), NP))
    for k, a in enumerate(ARCS): la[:, k], lo[:, k] = tw.along(lat, lon, az, np.full(len(t), a))
    la[:, -2], lo[:, -2] = tw.along(lat, lon, az + 90.0, depth); la[:, -1], lo[:, -1] = tw.along(lat, lon, az - 90.0, depth)
    return la, lo
def pick(f, la, lo):
    i = np.rint((90.0 - la) / 0.25).astype(int); j = np.rint((lo % 360.0) / 0.25).astype(int); s = np.zeros(la.shape)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1): s += f[np.clip(i + di, 0, 720), (j + dj) % 1440]
    return s / 9.0
def shifted(when):
    return when.replace(year=when.year - 5) if not (when.month == 2 and when.day == 29) else when.replace(year=when.year - 5, day=28)
def jobsat(a):
    day, shift, idx, hr, la, lo = a; d = E20 + dt.timedelta(days=int(day)); out = np.full((len(idx), NP), np.nan, np.float32)
    if shift: d = shifted(d)
    try:
        f = power.day(d.date()); i = np.clip(np.floor(la + 90.0).astype(int), 0, 179); j = np.floor((lo + 180.0) % 360.0).astype(int) % 360
        out[:] = f[hr[:, None], i, j] / 100.0
    except Exception as e: return idx, out, f'{d.date()}: {str(e)[:80]}'
    return idx, out, None
def job(a):
    hour, shift, idx, la, lo, lag, nv = a; when = E20 + dt.timedelta(hours=int(hour))
    if shift: when = shifted(when)
    when = when + dt.timedelta(hours=lag); out = np.full((len(idx), nv, NP), np.nan, np.float32)
    try:
        for v, var in enumerate(VARS[:nv]): out[:, v, :] = pick(arco.field(var, when), la, lo)
    except Exception as e: return idx, out, f'{when}: {str(e)[:80]}'
    return idx, out, None
if __name__ == '__main__':
    mode = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 6; R = table(); n = len(R); t0 = time.time()
    base = mode.split('_')[0]; lag = {'p24': 24, 'm24': -24}[mode.split('_')[1]] if '_' in mode else 0; nv = 1 if lag else len(VARS)
    if base not in ('real', 'shifted'): sys.exit('real or shifted')
    t = np.array([r[2] for r in R]); lat = np.array([r[7] for r in R]); lon = np.array([r[8] for r in R]); depth = np.array([r[5] for r in R])
    la, lo = points(t, lat, lon, depth); hour = np.rint(t / 3600.0).astype(int); jobs = []
    for h in np.unique(hour):
        s = np.where(hour == h)[0]; jobs.append((h, base == 'shifted', s, la[s], lo[s], lag, nv))
    print(f'{mode}: {n} passages in {len(jobs)} hours; {nv} field{"s" if nv > 1 else ""} an hour; {W} at a time', flush=True)
    C = np.full((n, nv, NP), np.nan, np.float32); bad = []
    with Pool(W) as pool:
        for k, (idx, out, err) in enumerate(pool.imap_unordered(job, jobs, chunksize=4)):
            C[idx] = out
            if err: bad.append(err)
            if (k + 1) % 500 == 0: print(f'   {k + 1} hours, {time.time() - t0:.0f} s, hours that failed so far: {len(bad)}', flush=True)
    if lag:
        np.savez_compressed(f'/home/agent1/horizon/out/cloud_{mode}.npz', C=C, arcs=ARCS, hour=hour)
        print(f'done in {time.time() - t0:.0f} s; passages with every value: {int((~np.isnan(C).any(axis=(1, 2))).sum())} of {n}; hours that failed: {len(bad)}'); [print('   ', b) for b in bad[:6]]; sys.exit(0)
    # the satellites' record is a mean over the hour that begins on the hour (as far as I know): the hour that holds the passage is taken, not the nearest
    hbox = np.floor(t / 3600.0).astype(int); S = np.full((n, NP), np.nan, np.float32); dayno = hbox // 24; hod = hbox % 24; jobs2 = []; bad2 = []
    for d in np.unique(dayno):
        s = np.where(dayno == d)[0]; jobs2.append((d, base == 'shifted', s, hod[s], la[s], lo[s]))
    with Pool(W) as pool:
        for idx, out, err in pool.imap_unordered(jobsat, jobs2, chunksize=4):
            S[idx] = out
            if err: bad2.append(err)
    np.savez_compressed(f'/home/agent1/horizon/out/cloud_{mode}.npz', C=C, S=S, arcs=ARCS, vars=np.array(VARS), hour=hour)
    print(f'done in {time.time() - t0:.0f} s; passages with every value of the reanalysis: {int((~np.isnan(C).any(axis=(1, 2))).sum())} of {n}; hours that failed: {len(bad)}; with every value of the satellites\' cloud: {int((~np.isnan(S).any(axis=1)).sum())}; days that failed or have none: {len(bad2)}'); [print('   ', b) for b in bad[:6] + bad2[:6]]
