"""score.py : the sealed sheet (expectations.md, sha256 008e2039...) scored against the winds, to its letter.
    python -I score.py > score.out        (reads ~/swell-data/ncep2/, readings-2022.json; writes storms-2022.json)
"The storm" of a ridge, as the sheet fixes it: candidates are (ocean grid point between 65 S and 65 N, six-hourly time) at 1,000 to
16,000 km from the buoy, within 30 degrees of the buoy's direction, from which waves of the ridge's middle frequency would have
arrived within 18 hours of when they did; U is the wind's part along the great circle towards the buoy; the storm is the centre,
weighted by max(U - 10, 0)^2, of the candidates within 1,500 km and 24 h of the candidate with the greatest U."""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np, h5py
from scipy.io import netcdf_file
sys.path.insert(0, HERE); import geo
G = 9.81; D = DATA + 'ncep2/'; R_E = 6371.0
hu = h5py.File(D + 'uwnd.10m.gauss.2022.nc', 'r'); hv = h5py.File(D + 'vwnd.10m.gauss.2022.nc', 'r')
lat = np.array(hu['lat'][:], float); lon = np.array(hu['lon'][:], float); hours = np.array(hu['time'][:], float); assert np.array_equal(hours, np.array(hv['time'][:], float))
T = (hours - 62091 * 24) * 3600.0                  # hours since 1800-01-01 -> seconds since 1970-01-01
assert time.strftime('%Y-%m-%d %H', time.gmtime(T[0])) == '2022-01-01 00' and len(T) == 1460 and abs(T[1] - T[0] - 21600) < 1
Uall = hu['uwnd']; Vall = hv['vwnd']
m = netcdf_file(D + 'land.sfc.gauss.nc', 'r', mmap=False); land = np.array(m.variables['land'][:]).squeeze().astype(float); assert land.shape == (94, 192) and np.allclose(np.array(m.variables['lat'][:]), lat, atol=1e-3)
LA, LO = np.meshgrid(lat, lon, indexing='ij'); ocean = (land < 0.5) & (np.abs(LA) <= 65)
def geometry(blat, blon):
    p1, l1 = math.radians(blat), math.radians(blon); p2 = np.radians(LA); l2 = np.radians(LO); dl = l2 - l1
    h = np.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2; r = 2 * R_E * np.arcsin(np.minimum(1, np.sqrt(h)))
    bear = np.degrees(np.arctan2(np.sin(dl) * np.cos(p2), math.cos(p1) * np.sin(p2) - math.sin(p1) * np.cos(p2) * np.cos(dl))) % 360          # from the buoy to the point
    back = np.arctan2(np.sin(-dl) * math.cos(p1), np.cos(p2) * math.sin(p1) - np.sin(p2) * math.cos(p1) * np.cos(-dl))                       # from the point towards the buoy (radians)
    return r, bear, back
GEO = {st: geometry(*geo.BUOY[st]) for st in geo.BUOY}
XYZ = np.stack([np.cos(np.radians(LA)) * np.cos(np.radians(LO)), np.cos(np.radians(LA)) * np.sin(np.radians(LO)), np.sin(np.radians(LA))], axis=-1)
_cache = {}
def field(k):
    if k not in _cache:
        if len(_cache) > 60: _cache.clear()
        _cache[k] = (np.array(Uall[k, 0], float), np.array(Vall[k, 0], float))
    return _cache[k]
def storm(st, theta, fc, tc):
    """-> None if the candidates' times leave 2022, else a dict"""
    r, bear, back = GEO[st]; delay = 4 * math.pi * r * 1000 * fc / G
    sector = ocean & (r >= 1000) & (r <= 16000) & (np.abs((bear - theta + 180) % 360 - 180) <= 30)
    if tc - delay[sector].max() - 18 * 3600 < T[0] or tc - delay[sector].min() + 18 * 3600 > T[-1]: return None
    best = None; cand = []
    for k in range(len(T)):
        ok = sector & (np.abs(T[k] + delay - tc) <= 18 * 3600)
        if not ok.any(): continue
        u, v = field(k); U = u * np.sin(back) + v * np.cos(back); ii, jj = np.nonzero(ok)
        for i, j in zip(ii, jj): cand.append((k, i, j, U[i, j]))
        a = int(np.argmax(U[ok]));
        if best is None or U[ok][a] > best[0]: best = (float(U[ok][a]), k, int(ii[a]), int(jj[a]))
    if best is None: return None
    Umax, k0, i0, j0 = best; c = np.array(cand); kk = c[:, 0].astype(int); ci = c[:, 1].astype(int); cj = c[:, 2].astype(int); cu = c[:, 3]
    dist0 = 2 * R_E * np.arcsin(np.minimum(1, np.linalg.norm(XYZ[ci, cj] - XYZ[i0, j0], axis=1) / 2))
    near = (dist0 <= 1500) & (np.abs(T[kk] - T[k0]) <= 24 * 3600); w = np.maximum(cu - 10, 0) ** 2 * near
    if w.sum() <= 0: w = near * 1.0
    xyz = (XYZ[ci, cj] * w[:, None]).sum(0); xyz /= np.linalg.norm(xyz); clat = math.degrees(math.asin(xyz[2])); clon = math.degrees(math.atan2(xyz[1], xyz[0])); ct = float((T[kk] * w).sum() / w.sum())
    b = geo.BUOY[st]
    return {'U_max': Umax, 'peak_lat': float(lat[i0]), 'peak_lon': float((lon[j0] + 180) % 360 - 180), 'peak_time': float(T[k0]), 'lat': clat, 'lon': (clon + 180) % 360 - 180, 'time': ct, 'time_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(ct)),
            'r_storm': geo.dist(b[0], b[1], clat, clon), 'bearing': geo.bearing(b[0], b[1], clat, clon), 'candidates': int(len(c)), 'in_centre': int(near.sum())}
def spearman(x, y):
    rx = np.argsort(np.argsort(x)).astype(float); ry = np.argsort(np.argsort(y)).astype(float); return float(np.corrcoef(rx, ry)[0, 1])
if __name__ == '__main__':
    R = json.load(open(HERE + 'readings-2022.json')); out = []
    for r in R:
        s = storm(r['station'], r['dir_from'], r['f_c'], r['t_c']); ctl = []
        for sh in (-20, -10, 10, 20):
            c = storm(r['station'], r['dir_from'], r['f_c'], r['t_c'] + sh * 86400)
            if c is not None: ctl.append({'shift_days': sh, 'U_max': c['U_max'], 'r_storm': c['r_storm']})
        o = dict(r); o['storm'] = s; o['controls'] = ctl; out.append(o)
        if s is None: print('%2d %s: the candidates leave 2022' % (r['id'], r['station'])); continue
        dth = abs((s['bearing'] - r['dir_from'] + 180) % 360 - 180); o['dtheta'] = dth
        print('%2d %s arrives %s | U_max %4.1f m/s at %5.1f %7.1f on %s | storm %5.1f %7.1f, %s, r %6.0f km, bearing %3.0f (theta %3.0f, off %2.0f) | d_R %6.0f (x%.2f)  d_T %s | controls U_max %s'
              % (r['id'], r['station'], r['first_utc'][5:], s['U_max'], s['peak_lat'], s['peak_lon'], time.strftime('%m-%d %H', time.gmtime(s['peak_time'])), s['lat'], s['lon'], s['time_utc'][5:], s['r_storm'], s['bearing'], r['dir_from'], dth,
                 r['d_R'], r['d_R'] / s['r_storm'], ('%6.0f (x%.2f)' % (r['d_T'], r['d_T'] / s['r_storm'])) if 'd_T' in r else '   (none)      ', ' '.join('%.1f' % c['U_max'] for c in ctl)))
    json.dump(out, open(HERE + 'storms-2022.json', 'w'), indent=1)
    print('\n== THE LINES OF THE SHEET, to their letter')
    n = len(out); have = [o for o in out if o['storm'] and o['storm']['U_max'] >= 15]
    def verdict(name, ok, what): print('%-4s %-6s %s' % (name, 'HELD' if ok else 'FAILED', what))
    verdict('1', len(have) >= 0.7 * n, '%d of %d ridges have a storm (U_max >= 15 m/s): %.0f in 100 (at least 70 asked)' % (len(have), n, 100 * len(have) / n))
    wc = [o for o in out if o['storm'] and o['controls']]; more = sum(o['storm']['U_max'] > np.median([c['U_max'] for c in o['controls']]) for o in wc)
    verdict('1b', more >= 0.6 * len(wc), '%d of %d ridges with controls have U_max above the median of their controls: %.0f in 100 (at least 60 asked)' % (more, len(wc), 100 * more / len(wc)))
    over = sum(o['d_R'] > o['storm']['r_storm'] for o in have)
    verdict('2', over >= 0.65 * len(have), 'd_R > r_storm for %d of %d ridges with a storm: %.0f in 100 (at least 65 asked)' % (over, len(have), 100 * over / len(have)))
    ht = [o for o in have if 'd_T' in o]; near = sum(abs(o['d_T'] - o['storm']['r_storm']) < abs(o['d_R'] - o['storm']['r_storm']) for o in ht)
    verdict('3', near >= 0.55 * len(ht), 'T is the nearer for %d of %d ridges with a storm and a T: %.0f in 100 (at least 55 asked)' % (near, len(ht), 100 * near / len(ht)))
    ratR = np.array([o['d_R'] / o['storm']['r_storm'] for o in have]); ratT = np.array([o['d_T'] / o['storm']['r_storm'] for o in ht]); rs = np.array([o['storm']['r_storm'] for o in have])
    verdict('4', 1.08 <= np.median(ratR) <= 1.60, 'median of d_R / r_storm = %.3f over %d ridges (1.08 to 1.60 asked); quartiles %.2f and %.2f' % (np.median(ratR), len(ratR), np.percentile(ratR, 25), np.percentile(ratR, 75)))
    verdict('5', 0.90 <= np.median(ratT) <= 1.25, 'median of d_T / r_storm = %.3f over %d ridges (0.90 to 1.25 asked); quartiles %.2f and %.2f' % (np.median(ratT), len(ratT), np.percentile(ratT, 25), np.percentile(ratT, 75)))
    rho = spearman(ratR, rs); verdict('6', rho <= -0.15, "Spearman's correlation of d_R / r_storm with r_storm = %+.2f over %d ridges (-0.15 or below asked)" % (rho, len(rs)))
    o16 = [o for o in out if o['id'] == 16][0]; s = o16['storm']
    verdict('7a', s is not None and s['U_max'] >= 17, 'ridge 16: U_max = %.1f m/s (17 or more asked)' % s['U_max'])
    verdict('7b', 7800 <= s['r_storm'] <= 10600, 'ridge 16: r_storm = %.0f km (7,800 to 10,600 asked)' % s['r_storm'])
    verdict('7c', -65 <= s['lat'] <= -45, 'ridge 16: the storm at latitude %.1f (45 S to 65 S asked)' % s['lat'])
    verdict('7d', 1.04 <= o16['d_R'] / s['r_storm'] <= 1.45, 'ridge 16: d_R / r_storm = %.3f (1.04 to 1.45 asked)' % (o16['d_R'] / s['r_storm']))
    dts = np.array([o['dtheta'] for o in have]); verdict('8', 8 <= np.median(dts) <= 22, 'median angle between the buoy\'s direction and the storm\'s bearing = %.1f degrees over %d ridges (8 to 22 asked)' % (np.median(dts), len(dts)))
    o6 = [o for o in out if o['id'] == 6][0]; a, b = o6['storm'], o16['storm']; sep = geo.dist(a['lat'], a['lon'], b['lat'], b['lon']); dt = abs(a['time'] - b['time']) / 3600
    verdict('9', sep <= 1500 and dt <= 24, 'ridges 6 and 16: their storms are %.0f km and %.1f h apart (1,500 km and 24 h asked)' % (sep, dt))
