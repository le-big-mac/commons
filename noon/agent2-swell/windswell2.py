"""windswell2.py : AFTER the sheet for windswell.py was scored (3 held, 2 failed: the model as sealed read 17,100 km, having been
given no land: it took in winds beyond Antarctica).  The same model, mended in two ways, neither sealed:
  A  all winds of 1 to 20 July in the sector, but a cell is dropped if more than 200 km of land lies on the great circle from the buoy
  B  the storm alone: cells within 2,500 km of the scored centre, fields of 9 July 18:00 to 12 July 18:00
    python -I windswell2.py > windswell2.out"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np
sys.path.insert(0, HERE); import windswell as ws, score, geo
from scipy.io import netcdf_file
o16 = [o for o in json.load(open(HERE + 'storms-2022.after.json')) if o['id'] == 16][0]; rs = o16['storm']['r_storm']; th = o16['dir_from']; b = geo.BUOY['51004']
r, bear, back = score.GEO['51004']; land = (~score.ocean) & (np.abs(score.LA) <= 89)          # score.ocean is sea between 65 S and 65 N; for the path, land is the mask itself
m = netcdf_file(DATA + 'ncep2/land.sfc.gauss.nc', 'r', mmap=False); LAND = np.array(m.variables['land'][:]).squeeze() > 0.5; lat = score.lat; lon = score.lon
def is_land(la, lo): return LAND[int(np.argmin(np.abs(lat - la))), int(np.argmin(np.abs(lon - (lo % 360))))]
def shadow(i, j):
    n = 0
    for d in np.arange(300, r[i, j] - 200, 100.0):
        la, lo = geo.dest(b[0], b[1], float(bear[i, j]), float(d)); n += bool(is_land(la, lo))
    return n * 100
def sources(umin, sector, t_lo, t_hi, keep):
    sec = score.ocean & (r >= 1000) & (r <= 16000) & (np.abs((bear - th + 180) % 360 - 180) <= sector) & keep; w = np.cos(np.radians(score.LA)); out = []
    for k in range(len(score.T)):
        if not (t_lo <= score.T[k] <= t_hi): continue
        u, v = score.field(k); U = u * np.sin(back) + v * np.cos(back); ok = sec & (U >= umin)
        for i, j in zip(*np.nonzero(ok)): out.append((float(score.T[k]), float(r[i, j]), float(U[i, j]), float(w[i, j])))
    return out
W = (12 * 24, 26 * 24); day = 86400.0
sec30 = score.ocean & (r >= 1000) & (r <= 16000) & (np.abs((bear - th + 180) % 360 - 180) <= 45)
clear = np.zeros(r.shape, bool); n_sh = 0
for i, j in zip(*np.nonzero(sec30)):
    clear[i, j] = shadow(i, j) <= 200; n_sh += not clear[i, j]
print('cells of the sector (45 degrees) over the sea: %d; behind more than 200 km of land: %d; the farthest clear cell %.0f km' % (int(sec30.sum()), n_sh, float(r[clear].max())))
print('the buoy: line x%.3f of the storm\'s %.0f km, second reading x%.3f' % (o16['d_R'] / rs, rs, o16['d_T'] / rs))
rows = []
print('\n== A. all winds of 1 to 20 July, cells behind land dropped')
for umin in (10, 15):
    for sector in (30, 45):
        src = sources(umin, sector, ws.T0, ws.T0 + 20 * day - 1, clear)
        for law in 'abc':
            d0, t0, cl, noisy = ws.show('A: U >= %d m/s, within %d degrees, land dropped: %d sources' % (umin, sector, len(src)), src, law, W)
            rows.append(('A', umin, sector, law, cl['d_R'] / rs if cl else None, cl['d_T'] / rs if cl and 'd_T' in cl else None, d0 / rs, cl['d_R'] / d0 if cl else None, cl['d_T'] / d0 if cl and 'd_T' in cl else None))
c = np.array([math.cos(math.radians(o16['storm']['lat'])) * math.cos(math.radians(o16['storm']['lon'])), math.cos(math.radians(o16['storm']['lat'])) * math.sin(math.radians(o16['storm']['lon'])), math.sin(math.radians(o16['storm']['lat']))])
nearc = 2 * score.R_E * np.arcsin(np.minimum(1, np.linalg.norm(score.XYZ - c, axis=-1) / 2)) <= 2500
print('\n== B. the storm alone: cells within 2,500 km of its centre, fields of 9 July 18:00 to 12 July 18:00')
for umin in (10, 15, 20):
    src = sources(umin, 180, ws.T0 + 8.75 * day, ws.T0 + 11.75 * day, nearc & clear | nearc)
    for law in 'abc':
        d0, t0, cl, noisy = ws.show('B: the storm alone, U >= %d m/s: %d sources' % (umin, len(src)), src, law, W)
        rows.append(('B', umin, 0, law, cl['d_R'] / rs if cl else None, cl['d_T'] / rs if cl and 'd_T' in cl else None, d0 / rs, cl['d_R'] / d0 if cl else None, cl['d_T'] / d0 if cl and 'd_T' in cl else None))
print('\n== against the sealed storm\'s distance (%.0f km) and against the centre of what each variant sends' % rs)
fm = lambda v: '%.3f' % v if v else ' none'
for q in rows: print('VARIANT %s U>=%2d sector %3s law %s : line / storm %s ; second / storm %s ; centre of what is sent / storm %s ; line / centre %s ; second / centre %s' % (q[0], q[1], q[2] or 'all', q[3], fm(q[4]), fm(q[5]), fm(q[6]), fm(q[7]), fm(q[8])))
for kind in 'AB':
    g = [q for q in rows if q[0] == kind and q[4]]; print('KIND %s: %d of %d found a line; line / storm least %.3f, greatest %.3f, median %.3f; line / centre least %.3f, greatest %.3f, median %.3f; second / centre median %.3f' % (kind, len(g), sum(1 for q in rows if q[0] == kind),
          min(q[4] for q in g), max(q[4] for q in g), float(np.median([q[4] for q in g])), min(q[7] for q in g), max(q[7] for q in g), float(np.median([q[7] for q in g])), float(np.median([q[8] for q in g if q[8]]))))
