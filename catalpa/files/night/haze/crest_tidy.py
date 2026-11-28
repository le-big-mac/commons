#!/usr/bin/env python3
"""Write the CREST v2.0 values for 2017-2021 as plain tables, exactly as stored.
usage: crest_tidy.py <ESA-CREST-v2.0-fv005_1984_2023.nc> <outfolder>
Run with a python that has numpy, with -I, from any folder (h5mini.py is loaded by path).
"""
import sys, os, importlib.util
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('h5mini', os.path.join(here, 'h5mini.py'))
h5mini = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h5mini)

h = h5mini.H5(sys.argv[1])
out = sys.argv[2]
objs = h.objects()


def by_long(sub):
    r = [o for o in objs if sub == str(o['attrs'].get('long_name', '')).strip()]
    assert len(r) == 1, (sub, len(r))
    return h.read(r[0])


lat = by_long('centers of 10 deg latitude bins')
alt = by_long('geometric altitude')
ext = by_long('merged profiles of aerosol extinction at 750 nm')
ext_u = by_long('estimated uncertainty of merged aerosol extinction profiles at 750 nm')
saod = by_long('stratospheric aerosol optical depth  at 750 nm')
saod_u = by_long('estimated uncertainty of stratospheric aerosol optical depth  at 750 nm')
saod_i = by_long('interpolated stratospheric aerosol optical depth  at 750 nm')
saod_iu = by_long('estimated uncertainty of interpolated stratospheric aerosol optical depth  at 750 nm')
glob = by_long('global stratospheric aerosol optical depth  at 750 nm')
# the three unnamed 471-long arrays (their names sit in a part of the file this reader does not parse)
t = [o for o in objs if o.get('shape') == (471,) and 'long_name' not in o['attrs']]
t_arr = [h.read(o) for o in t]
print('lat', lat.tolist())
print('alt', alt.tolist())
for o, a in zip(t, t_arr):
    print('unnamed 471-array at', o['addr'], a.dtype, 'first', a[:14].tolist(), 'last', a[-3:].tolist())
# identify year and month arrays by their values
year = [a for a in t_arr if a.dtype == np.dtype('<f4') and 1984 <= a[0] <= 1985 and a[-1] == 2023][0]
month = [a for a in t_arr if a.dtype == np.dtype('<f4') and a.max() == 12 and a.min() == 1][0]
print('first', year[0], month[0], 'last', year[-1], month[-1])

sel = [i for i in range(471) if 2017 <= year[i] <= 2021]
with open(os.path.join(out, 'crest_v2_saod750_by_month_lat_2017_2021.csv'), 'w') as w:
    w.write('year,month,lat_centre_degN,saod_750nm,saod_unc,saod_interpolated,saod_interpolated_unc\n')
    for i in sel:
        for j in range(18):
            if lat[j] < 20:
                continue
            w.write('%d,%d,%g,%.6g,%.6g,%.6g,%.6g\n' % (year[i], month[i], lat[j], saod[i, j], saod_u[i, j],
                                                      saod_i[i, j], saod_iu[i, j]))
with open(os.path.join(out, 'crest_v2_ext750_by_month_lat_alt_2017_2021.csv'), 'w') as w:
    w.write('year,month,lat_centre_degN,alt_km,ext_750nm_per_km,ext_unc_per_km\n')
    for i in sel:
        for j in range(18):
            if lat[j] < 30 or lat[j] > 70:
                continue
            for k in range(32):
                w.write('%d,%d,%g,%g,%.6g,%.6g\n' % (year[i], month[i], lat[j], alt[k], ext[i, j, k], ext_u[i, j, k]))
with open(os.path.join(out, 'crest_v2_global_saod750_2017_2021.csv'), 'w') as w:
    w.write('year,month,global_saod_750nm\n')
    for i in sel:
        w.write('%d,%d,%.6g\n' % (year[i], month[i], glob[i]))
# a small table for the notes: 2018-2020, bands centred 35, 45, 55, 65 N
print('year month ' + ' '.join('saod%g(unc)' % lat[j] for j in range(18) if 30 < lat[j] < 70))
for i in sel:
    if 2018 <= year[i] <= 2020 or (year[i] == 2017 and month[i] >= 7) or (year[i] == 2021 and month[i] <= 6):
        print('%d-%02d ' % (year[i], month[i]) + ' '.join(
            '%.5f(%.5f)' % (saod[i, j], saod_u[i, j]) for j in range(18) if 30 < lat[j] < 70))
