"""after.py : what was NOT on the sealed sheet, looked at after the scoring (30 November 2026).  Reads storms-2022.json; changes nothing.
  - which "storms" lie where no swell could have come from (the great circle from the buoy crosses land): the sheet's candidates did not ask
    for a path over water, and three of the 27 are of this kind
  - the ratios without those; the times; the distinct storms (ridges of two or three buoys that found the same storm)
  - the formula of the ruler, dt/df = c + k2 sigma^2 / c, with each ridge's own width and curvature and the storm's distance: what overshoot
    it predicts, beside the one found"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np
from scipy.io import netcdf_file
sys.path.insert(0, HERE); import geo
G = 9.81; S = json.load(open(HERE + 'storms-2022.json'))
m = netcdf_file(DATA + 'ncep2/land.sfc.gauss.nc', 'r', mmap=False); land = np.array(m.variables['land'][:]).squeeze(); lat = np.array(m.variables['lat'][:]); lon = np.array(m.variables['lon'][:])
def is_land(la, lo): return land[int(np.argmin(np.abs(lat - la))), int(np.argmin(np.abs(lon - (lo % 360))))] > 0.5
def land_on_path(st, s):
    b = geo.BUOY[st]; n = 0; tot = 0
    for d in np.arange(300, s['r_storm'] - 200, 100.0):
        la, lo = geo.dest(b[0], b[1], s['bearing'], d); tot += 1; n += bool(is_land(la, lo))
    return n, tot
rows = []
for o in S:
    s = o['storm']; n, tot = land_on_path(o['station'], s); o['land_km'] = n * 100
    o['clear'] = n <= 2            # up to 200 km of the coarse grid's land (an island chain) is let pass
    rows.append(o)
print('ridges whose storm lies beyond land (more than 200 km of land cells on the great circle from the buoy):')
for o in rows:
    if not o['clear']: print('   %2d %s: storm at %5.1f %7.1f, %6.0f km away, %d km of land on the way; d_R/r = %.2f' % (o['id'], o['station'], o['storm']['lat'], o['storm']['lon'], o['storm']['r_storm'], o['land_km'], o['d_R'] / o['storm']['r_storm']))
ok = [o for o in rows if o['clear']]; okT = [o for o in ok if 'd_T' in o]
rR = np.array([o['d_R'] / o['storm']['r_storm'] for o in ok]); rT = np.array([o['d_T'] / o['storm']['r_storm'] for o in okT])
print('\nwithout them (%d ridges, %d with T):' % (len(ok), len(okT)))
print('   d_R / r_storm: median %.2f, quartiles %.2f and %.2f, least %.2f, greatest %.2f; above 1 for %d of %d' % (np.median(rR), np.percentile(rR, 25), np.percentile(rR, 75), rR.min(), rR.max(), (rR > 1).sum(), len(rR)))
print('   d_T / r_storm: median %.2f, quartiles %.2f and %.2f, least %.2f, greatest %.2f; above 1 for %d of %d' % (np.median(rT), np.percentile(rT, 25), np.percentile(rT, 75), rT.min(), rT.max(), (rT > 1).sum(), len(rT)))
print('   T the nearer for %d of %d' % (sum(abs(o['d_T'] - o['storm']['r_storm']) < abs(o['d_R'] - o['storm']['r_storm']) for o in okT), len(okT)))
dR = np.array([(o['t0_R'] - o['storm']['time']) / 3600 for o in ok]); dT = np.array([(o['t0_T'] - o['storm']['time']) / 3600 for o in okT])
print('   the time the waves left, less the storm\'s time, in hours: R median %+.0f (quartiles %+.0f, %+.0f); T median %+.0f (quartiles %+.0f, %+.0f)' % (np.median(dR), np.percentile(dR, 25), np.percentile(dR, 75), np.median(dT), np.percentile(dT, 25), np.percentile(dT, 75)))
# distinct storms: ridges whose storms lie within 600 km and 18 h of one another
groups = []
for o in ok:
    for g in groups:
        s0 = g[0]['storm']
        if geo.dist(s0['lat'], s0['lon'], o['storm']['lat'], o['storm']['lon']) <= 600 and abs(s0['time'] - o['storm']['time']) <= 18 * 3600: g.append(o); break
    else: groups.append([o])
print('\ndistinct storms among them: %d (ridges per storm: %s)' % (len(groups), ' '.join(str(len(g)) for g in groups)))
gm = np.array([np.mean([o['d_R'] / o['storm']['r_storm'] for o in g]) for g in groups]); gT = np.array([np.mean([o['d_T'] / o['storm']['r_storm'] for o in g if 'd_T' in o]) for g in groups if any('d_T' in o for o in g)])
print('   one figure a storm (the mean over its ridges): d_R / r_storm median %.2f, above 1 for %d of %d; d_T / r_storm median %.2f, above 1 for %d of %d' % (np.median(gm), (gm > 1).sum(), len(gm), np.median(gT), (gT > 1).sum(), len(gT)))
for g in groups:
    if len(g) > 1: print('   one storm at %5.1f %7.1f on %s seen as ridges %s: d_R %s; d_T %s; r_storm %s' % (g[0]['storm']['lat'], g[0]['storm']['lon'], g[0]['storm']['time_utc'], [o['id'] for o in g], [round(o['d_R']) for o in g], [round(o['d_T']) if 'd_T' in o else None for o in g], [round(o['storm']['r_storm']) for o in g]))
# the ruler's formula with each ridge's own width and curvature
print('\nthe formula against the finding (ridges with a width and a curvature above zero):')
pred = []; found = []
for o in okT:
    if o.get('k2', 0) <= 0: continue
    c = 4 * math.pi * o['storm']['r_storm'] * 1000 / G; sig = o['sigma_h'] * 3600; p = 1 + o['k2'] * sig ** 2 / c ** 2; pred.append(p); found.append(o['d_R'] / o['storm']['r_storm'])
pred = np.array(pred); found = np.array(found); rk = lambda x: np.argsort(np.argsort(x)).astype(float)
print('   %d ridges: predicted overshoot median x%.2f (quartiles %.2f, %.2f); found median x%.2f; Spearman correlation of the two %+.2f' % (len(pred), np.median(pred), np.percentile(pred, 25), np.percentile(pred, 75), np.median(found), np.corrcoef(rk(pred), rk(found))[0, 1]))
json.dump(rows, open(HERE + 'storms-2022.after.json', 'w'), indent=1)
