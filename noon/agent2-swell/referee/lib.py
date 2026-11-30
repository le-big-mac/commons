"""Referee's own library: readers for the NDBC files and the NCEP2 winds, geometry."""
import gzip, os
import numpy as np
import h5py
from scipy.io import netcdf_file

G = 9.80665
HOME = os.path.expanduser('~')
ND = HOME + '/swell-data/ndbc/'
NC = HOME + '/swell-data/ncep2/'
BUOYS = {'51101': (24.340, -162.073), '51004': (17.504, -152.197), '51002': (17.070, -157.755)}
T0 = np.datetime64('2022-01-01T00:00')
RE = 6371.0


def read_ndbc(station, kind):
    """returns hours since 2022-01-01 (float), freqs, array (n x 47) with nan for missing"""
    fn = ND + '%s%s2022.txt.gz' % (station, kind)
    with gzip.open(fn, 'rt') as f:
        lines = f.read().splitlines()
    head = lines[0].split()
    freqs = np.array([float(x) for x in head[5:]])
    ts = []; rows = []
    for ln in lines[1:]:
        p = ln.split()
        if len(p) < 5 + len(freqs) or p[0].startswith('#'):
            continue
        y, mo, d, h, mi = [int(x) for x in p[:5]]
        t = (np.datetime64('%04d-%02d-%02dT%02d:%02d' % (y, mo, d, h, mi)) - T0) / np.timedelta64(1, 'h')
        ts.append(float(t))
        rows.append([float(x) for x in p[5:5 + len(freqs)]])
    a = np.array(rows)
    a[a >= 999.0] = np.nan
    ts = np.array(ts)
    o = np.argsort(ts, kind='stable')
    return ts[o], freqs, a[o]


def hourly_grid(ts, a, kind='lin'):
    """put records on an hourly grid 0..8759 (nearest hour); nan where missing"""
    n = 8760
    out = np.full((n, a.shape[1]), np.nan)
    idx = np.round(ts).astype(int)
    ok = (idx >= 0) & (idx < n)
    out[idx[ok]] = a[ok]
    return out


def load_buoy(station):
    ts, f, w = read_ndbc(station, 'w')
    td, fd, d = read_ndbc(station, 'd')
    tj, fj, j = read_ndbc(station, 'j')
    assert np.allclose(f, fd) and np.allclose(f, fj)
    E = hourly_grid(ts, w); D = hourly_grid(td, d); R = hourly_grid(tj, j) / 100.0
    return f, E, D, R, ts


def hstr(h):
    return str((T0 + np.timedelta64(int(round(h * 60)), 'm')))


def load_wind():
    with h5py.File(NC + 'uwnd.10m.gauss.2022.nc', 'r') as f:
        v = f['uwnd']
        u = v[:, 0, :, :].astype(np.float64)
        sf = v.attrs.get('scale_factor', None); ao = v.attrs.get('add_offset', None)
        mv = v.attrs.get('missing_value', None)
        if sf is not None:
            u = u * float(np.ravel(sf)[0]) + float(np.ravel(ao)[0])
        lat = f['lat'][:].astype(float); lon = f['lon'][:].astype(float); time = f['time'][:].astype(float)
    with h5py.File(NC + 'vwnd.10m.gauss.2022.nc', 'r') as f:
        v = f['vwnd']
        w = v[:, 0, :, :].astype(np.float64)
        sf = v.attrs.get('scale_factor', None); ao = v.attrs.get('add_offset', None)
        if sf is not None:
            w = w * float(np.ravel(sf)[0]) + float(np.ravel(ao)[0])
    # hours since 1800-01-01 -> hours since 2022-01-01
    off = (np.datetime64('2022-01-01T00:00') - np.datetime64('1800-01-01T00:00')) / np.timedelta64(1, 'h')
    th = time - float(off)
    nf = netcdf_file(NC + 'land.sfc.gauss.nc', 'r', mmap=False)
    lv = nf.variables['land']
    land = np.array(lv[:], dtype=float)
    sfl = getattr(lv, 'scale_factor', 1.0); aol = getattr(lv, 'add_offset', 0.0)
    land = np.squeeze(land * sfl + aol)
    llat = np.array(nf.variables['lat'][:], dtype=float); llon = np.array(nf.variables['lon'][:], dtype=float)
    nf.close()
    assert np.allclose(llat, lat, atol=1e-3) and np.allclose(llon, lon, atol=1e-3)
    return th, lat, lon, u, w, land


def gc_dist_bearing(lat1, lon1, lat2, lon2):
    """distance (km) and initial bearing (deg cw from N) from point 1 to point 2"""
    p1 = np.radians(lat1); p2 = np.radians(lat2); dl = np.radians(lon2 - lon1)
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    d = 2 * RE * np.arcsin(np.sqrt(np.clip(a, 0, 1)))
    y = np.sin(dl) * np.cos(p2)
    x = np.cos(p1) * np.sin(p2) - np.sin(p1) * np.cos(p2) * np.cos(dl)
    b = np.degrees(np.arctan2(y, x)) % 360
    return d, b


def angdiff(a, b):
    return (a - b + 180) % 360 - 180


def gc_points(lat1, lon1, lat2, lon2, n=200):
    """points along the great circle from 1 to 2"""
    p1 = np.radians(lat1); l1 = np.radians(lon1); p2 = np.radians(lat2); l2 = np.radians(lon2)
    v1 = np.array([np.cos(p1) * np.cos(l1), np.cos(p1) * np.sin(l1), np.sin(p1)])
    v2 = np.array([np.cos(p2) * np.cos(l2), np.cos(p2) * np.sin(l2), np.sin(p2)])
    om = np.arccos(np.clip(v1 @ v2, -1, 1))
    s = np.linspace(0, 1, n)
    if om < 1e-9:
        return np.full(n, lat1), np.full(n, lon1)
    pts = (np.sin((1 - s) * om)[:, None] * v1 + np.sin(s * om)[:, None] * v2) / np.sin(om)
    return np.degrees(np.arcsin(pts[:, 2])), np.degrees(np.arctan2(pts[:, 1], pts[:, 0]))
