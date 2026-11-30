"""make-data.py : everything the page shows, taken from the study's own files, so that no figure on the page is typed.  -> page-data.json
    python -I make-data.py"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, calendar, numpy as np, h5py
from scipy.io import netcdf_file
sys.path.insert(0, HERE); import load, geo, detect
G = 9.81; ST = '51004'; B = geo.BUOY[ST]
S = json.load(open(HERE + 'storms-2022.after.json')); ev = [o for o in S if o['id'] == 16][0]; assert ev['station'] == ST
# ---- 1. the buoy's spectra, 13 to 26 July 2022, hourly, the bins from 0.0375 to 0.105 Hz
t, f, e = load.read(ST, 2022); T0 = calendar.timegm((2022, 7, 13, 0, 0, 0)); T1 = calendar.timegm((2022, 7, 26, 0, 0, 0)); grid = np.arange(T0, T1, 3600.0)
bins = [i for i in range(len(f)) if 0.0375 <= f[i] <= 0.105]; spec = []
for g in grid:
    k = int(np.argmin(np.abs(t - g)))
    spec.append([round(float(e[k, i]), 2) for i in bins] if abs(t[k] - g) <= 2400 else None)
missing = sum(s is None for s in spec)
# ---- 1b. the loudest length at each hour, where my program took it for this swell: the peaks of detect.py within 0.004 Hz of its line, between the rise's first and last hours
win = (t >= T0) & (t < T1); pts = detect.ridge_points(t[win], f, e[win]); cR_ = 4 * math.pi * ev['d_R'] * 1000 / G
ridge = [[round(float((p[0] - T0) / 3600), 2), round(float(p[1]), 4)] for p in pts if ev['first'] <= p[0] <= ev['last'] and abs(p[1] - (p[0] - ev['t0_R']) / cR_) <= 0.004]
# ---- 2. the two readings of the ridge, and the buoy's direction
m = ev['slope_hz_per_day'] if 'slope_hz_per_day' in ev else G / (4 * math.pi * ev['d_R'] * 1000) * 86400
fit = {'d_R': ev['d_R'], 't0_R': ev['t0_R'], 'd_T': ev['d_T'], 't0_T': ev['t0_T'], 'theta': ev['dir_from'], 'f_lo': ev['f_lo'], 'f_hi': ev['f_hi'], 'first': ev['first'], 'last': ev['last'], 'fwhm_h': ev['fwhm_h']}
# ---- 3. the storm, as the sealed rule reads it off the winds
s = ev['storm']; storm = {k: s[k] for k in ('lat', 'lon', 'time', 'r_storm', 'bearing', 'U_max', 'peak_lat', 'peak_lon', 'peak_time')}
# ---- 4. the wind towards the buoy at the six-hourly time of the strongest wind, for the map
D = DATA + 'ncep2/'; hu = h5py.File(D + 'uwnd.10m.gauss.2022.nc', 'r'); hv = h5py.File(D + 'vwnd.10m.gauss.2022.nc', 'r'); lat = np.array(hu['lat'][:], float); lon = np.array(hu['lon'][:], float)
TT = (np.array(hu['time'][:], float) - 62091 * 24) * 3600.0; k0 = int(np.argmin(np.abs(TT - s['peak_time']))); assert abs(TT[k0] - s['peak_time']) < 1
u = np.array(hu['uwnd'][k0, 0], float); v = np.array(hv['vwnd'][k0, 0], float)
land = np.array(netcdf_file(D + 'land.sfc.gauss.nc', 'r', mmap=False).variables['land'][:]).squeeze()
latedge = np.concatenate([[90.0], (lat[:-1] + lat[1:]) / 2, [-90.0]]); cells = []
for i in range(len(lat)):
    for j in range(len(lon)):
        if land[i, j] > 0.5: continue
        r = geo.dist(B[0], B[1], lat[i], lon[j])
        if r > 13500 or r < 300: continue
        back = math.radians(geo.bearing(lat[i], lon[j], B[0], B[1])); U = u[i, j] * math.sin(back) + v[i, j] * math.cos(back)
        if U < 10: continue
        cells.append([round(float(latedge[i]), 2), round(float(latedge[i + 1]), 2), round(float(lon[j] - 0.9375), 3), round(float(lon[j] + 0.9375), 3), round(float(U), 1)])
# ---- 5. the land (Natural Earth, 1:110 million, public domain) on a grid of half a degree, row by row as runs of land.  Outlines would not do: seen
#         from the buoy, the continent that holds the far side of the globe (Africa with Eurasia) wraps round the whole map and fills it.
from matplotlib.path import Path
ne = json.load(open(DATA + 'naturalearth/ne_110m_land.geojson')); NX, NY = 720, 360
glon = -180 + (np.arange(NX) + 0.5) * 0.5; glat = 90 - (np.arange(NY) + 0.5) * 0.5; LO, LA = np.meshgrid(glon, glat); pts = np.column_stack([LO.ravel(), LA.ravel()]); mask = np.zeros(NX * NY, bool)
for ft in ne['features']:
    rings = ft['geometry']['coordinates']; inside = Path(np.array(rings[0])).contains_points(pts)
    for hole in rings[1:]: inside &= ~Path(np.array(hole)).contains_points(pts)
    mask |= inside
mask = mask.reshape(NY, NX); landruns = []
for row in mask:
    runs = []; j = 0
    while j < NX:
        if row[j]:
            k = j
            while k < NX and row[k]: k += 1
            runs += [j, k]; j = k
        else: j += 1
    landruns.append(runs)
# ---- 6. the year: every ridge whose storm lies over water from the buoy; 'rank' of 'n': the place of its wind among its made-up weeks (placebo.py)
PL = {o['id']: o for o in json.load(open(HERE + 'placebo-2022.json'))}
year = [{'id': o['id'], 'station': o['station'], 'first': o['first'], 'd_R': round(o['d_R'], 1), 'd_T': round(o['d_T'], 1) if 'd_T' in o else None, 'r': round(o['storm']['r_storm'], 1), 'clear': bool(o['clear']), 'lat': round(o['storm']['lat'], 1), 'lon': round(o['storm']['lon'], 1), 'U': round(o['storm']['U_max'], 1), 'rank': PL[o['id']]['rank'], 'n': PL[o['id']]['n']} for o in S]
# the usual level of each wave-length in these thirteen days (its median, and not less than 0.3 m^2/Hz), against which the picture is drawn
arr = np.array([s_ for s_ in spec if s_ is not None]); floor = [round(float(max(np.percentile(arr[:, j], 50), 0.3)), 3) for j in range(arr.shape[1])]
out = {'station': ST, 'buoy': list(B), 'T0': T0, 'hours': len(grid), 'freqs': [float(f[i]) for i in bins], 'spec': spec, 'floor': floor, 'fit': fit, 'ridge': ridge, 'storm': storm, 'map_time': float(TT[k0]), 'cells': cells, 'land': landruns, 'year': year, 'G': G}
json.dump(out, open(HERE + 'page-data.json', 'w'), separators=(',', ':'))
print('page-data.json: %d bytes; %d hours (%d missing) x %d bins; %d wind cells at %s; land on %d rows in %d runs (%.1f in 100 of the grid); %d ridges of the year (%d over water)' % (len(json.dumps(out, separators=(',', ':'))), len(grid), missing, len(bins), len(cells), time.strftime('%Y-%m-%d %H:%M', time.gmtime(TT[k0])), len(landruns), sum(len(r) // 2 for r in landruns), 100 * mask.mean(), len(year), sum(y['clear'] for y in year)))
print('the ridge line crosses 0.05 Hz at %s and 0.08 Hz at %s' % tuple(time.strftime('%d July %H:%M', time.gmtime(ev['t0_R'] + fq * 4 * math.pi * ev['d_R'] * 1000 / G)) for fq in (0.05, 0.08)))
print('d_R %.0f km, left %s; d_T %.0f km, left %s; the storm %.0f km, %s, at %.1f %.1f' % (ev['d_R'], time.strftime('%d July %H:%M', time.gmtime(ev['t0_R'])), ev['d_T'], time.strftime('%d July %H:%M', time.gmtime(ev['t0_T'])), s['r_storm'], time.strftime('%d July %H:%M', time.gmtime(s['time'])), s['lat'], s['lon']))
