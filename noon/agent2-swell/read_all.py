"""read_all.py : the three readings (est.py) of every ridge found (detect.py) at the three buoys in 2022; buoy data only.  -> readings-2022.json"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np
sys.path.insert(0, HERE); import load, est, geo, detect
out = []
for st in ('51101', '51004', '51002'):
    t, f, e = load.read(st, 2022); td, fd, a1 = load.read(st, 2022, 'd')
    for o in json.load(open(HERE + 'events-%s-2022.json' % st)):
        r = est.readings(t, f, e, o); r.update(station=st, first=o['first'], last=o['last'], first_utc=o['first_utc'], hours=o['hours'], f_lo=o['f_lo'], f_hi=o['f_hi'], dir_from=o['dir_from'], dir_R=o['dir_R'], se_R=o['se_d_km'], peak_density=o['peak_density'])
        for k in ('R', 'C', 'T'):
            if 'd_' + k in r: r['lat_' + k], r['lon_' + k] = geo.dest(*geo.BUOY[st], o['dir_from'], r['d_' + k]); r['t0_%s_utc' % k] = time.strftime('%Y-%m-%d %H:%M', time.gmtime(r['t0_' + k]))
        out.append(r)
json.dump(out, open(HERE + 'readings-2022.json', 'w'), indent=1)
for r in out:
    if 'd_T' not in r: print('%s arrives %s: too few bins (%d)' % (r['station'], r['first_utc'][5:], r['bins'])); continue
    print('%s arrives %s from %3.0f | R %6.0f km left %s -> %5.1f %7.1f | T %6.0f +- %4.0f km left %s -> %5.1f %7.1f | width %4.1f h  T/R %.2f  scatter %4.1f h  bins %2d'
          % (r['station'], r['first_utc'][5:], r['dir_from'], r['d_R'], r['t0_R_utc'][5:], r['lat_R'], r['lon_R'], r['d_T'], r['se_T'], r['t0_T_utc'][5:], r['lat_T'], r['lon_T'], r['fwhm_h'], r['d_T'] / r['d_R'], r['scatter_T_h'], r['bins']))
