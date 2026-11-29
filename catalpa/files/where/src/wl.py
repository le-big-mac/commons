# Where does a sky meter stand, by its own dusks and dawns?
#
# The idea is the one used for light loggers on migrating birds. A meter looking straight up reads the same twilight
# brightness when the Sun is the same depth below the horizon, at dusk and at dawn. The instants at which its reading
# crosses a fixed brightness therefore fix where it stands: the middle between dusk and dawn gives the longitude
# (local midnight), and the length of the night gives the latitude, once the depth of the Sun at that brightness is
# known. Here the place is found as the latitude and longitude at which the Sun's depth at all the crossings of a
# month (dusks and dawns together) is most nearly one and the same.
#
# Rows of a file: as src/ecl.py of the eclipse work has them. A row is the mean of the unit's sending period and is
# stamped on arrival, so it is placed at the middle of the period before its stamp; brightness is taken from the
# frequency column; a row is used when 0 < frequency < 65000 Hz and the magnitude column is 7.5 or more.
import math, re, datetime as dt
import numpy as np
EPOCH = dt.datetime(2020, 1, 1)
def read(path):
    """returns t (seconds since 2020-01-01 UTC, each row at the middle of its sending period), m (magnitude from the
    frequency), P (sending period, s), pos (the header's latitude, longitude or None), info: dict with 'zp' (the middle
    of the file's constant column), 'rows' (rows read), 'refused' (lines that look like rows but have not eight
    fields), 'model' (the header's device type), 'stamp' ('server' when the header says the time was added by the
    network's subscriber, else 'other'), 'first' and 'last' (day of the month of the first and last valid row)"""
    T, F, MC, Z, S = [], [], [], [], []; pos = None; info = dict(zp=None, rows=0, refused=0, model='', stamp='other', first=None, last=None)
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('# Position:'):
            m = re.match(r'# Position:\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)', line)
            if m: pos = (float(m.group(1)), float(m.group(2)))
        elif line.startswith('# Device type:'): info['model'] = line.split(':', 1)[1].strip()[:12]
        elif line.startswith('# Time Synchronization:'): info['stamp'] = 'server' if 'MQTT subscriber' in line else 'other'
        i = line.find('20', 0, 20) if line.startswith('# END OF HEADER') else (0 if line[:2] == '20' else -1)
        if i < 0: continue
        w = line[i:].split(';')
        if len(w) != 8: info['refused'] += 1; continue
        try:
            t = dt.datetime.strptime(w[0][:19], '%Y-%m-%dT%H:%M:%S'); f = float(w[4]); mc = float(w[5]); zp = float(w[6]); sq = float(w[7])
        except ValueError: info['refused'] += 1; continue
        T.append((t - EPOCH).total_seconds()); F.append(f); MC.append(mc); Z.append(zp); S.append(sq)
    T, F, MC, Z, S = (np.array(x, float) for x in (T, F, MC, Z, S)); info['rows'] = len(T)
    if len(T) < 50: return np.array([]), np.array([]), 60.0, pos, info
    o = np.argsort(T, kind='stable'); T, F, MC, Z, S = T[o], F[o], MC[o], Z[o], S[o]
    d, ds = np.diff(T), np.diff(S); k = (ds > 0) & (d > 0) & (d < 400)
    P = float(np.median(d[k] / ds[k])) if k.sum() >= 20 else 60.0
    if not (5 <= P <= 120): P = 60.0
    ok = (F > 0) & (F < 65000) & (MC >= 7.5); info['zp'] = float(np.median(Z))
    if ok.any():
        day = lambda x: (EPOCH + dt.timedelta(seconds=float(x))).day
        info['first'], info['last'] = day(T[ok][0]), day(T[ok][-1])
    return T[ok] - P / 2, Z[ok] - 2.5 * np.log10(F[ok]), P, pos, info
def sun_alt(t, lat, lon):
    """the Sun's unrefracted altitude in degrees (the Astronomical Almanac's low-precision formulas, good to about 0.01
    degree); t: seconds since 2020-01-01 UTC (array); lat, lon in degrees (east positive)"""
    n = np.asarray(t, float) / 86400.0 + (dt.datetime(2020, 1, 1) - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400.0     # days since J2000.0
    R = math.pi / 180; L = (280.460 + 0.9856474 * n) % 360; g = ((357.528 + 0.9856003 * n) % 360) * R
    lam = (L + 1.915 * np.sin(g) + 0.020 * np.sin(2 * g)) * R; eps = (23.439 - 0.0000004 * n) * R
    ra = np.arctan2(np.cos(eps) * np.sin(lam), np.cos(lam)); dec = np.arcsin(np.sin(eps) * np.sin(lam))
    gmst = (280.46061837 + 360.98564736629 * n) % 360; H = (gmst + lon) * R - ra; la = lat * R
    return np.arcsin(np.sin(la) * np.sin(dec) + np.cos(la) * np.cos(dec) * np.cos(H)) / R
def crossings(t, m, level=12.0, span=1.0, gap=400.0):
    """the instants at which the readings pass through a magnitude in a twilight: going darker (dusk, +1) and going
    brighter (dawn, -1). A passage counts only if it has the shape of a twilight: within the hour round it the
    readings run from `span` magnitudes brighter than the level to `span` darker (or the other way) in 3 to 60
    minutes, with no gap of more than `gap` seconds between rows, rising (or falling) at four steps in five. A lamp
    switched off, a cloud's flicker or a wild value in daylight gives a jump and is left out. The instant is where a
    straight line between the two rows either side crosses the level. returns (seconds, kind)"""
    out = []; n = len(t)
    if n < 10: return np.array([]), np.array([])
    dark = m > level; ch = np.where(dark[1:] != dark[:-1])[0]; last = -1e18
    for i in ch:
        if t[i + 1] - t[i] > gap or m[i + 1] == m[i]: continue
        tc = t[i] + (level - m[i]) / (m[i + 1] - m[i]) * (t[i + 1] - t[i]); sgn = 1 if dark[i + 1] else -1
        a = np.searchsorted(t, tc - 3600); b = np.searchsorted(t, tc + 3600); tt, mm = t[a:b], m[a:b]
        if sgn > 0: lo = np.where((tt < tc) & (mm < level - span))[0]; hi = np.where((tt > tc) & (mm > level + span))[0]
        else: lo = np.where((tt < tc) & (mm > level + span))[0]; hi = np.where((tt > tc) & (mm < level - span))[0]
        if len(lo) == 0 or len(hi) == 0: continue
        i0, i1 = lo[-1], hi[0]; dur = tt[i1] - tt[i0]
        if not (180 <= dur <= 3600) or i1 - i0 < 3: continue
        seg_t, seg_m = tt[i0:i1 + 1], mm[i0:i1 + 1]
        if np.diff(seg_t).max() > gap: continue
        steps = np.diff(seg_m) * sgn
        if (steps > 0).mean() < 0.8: continue
        if tc - last < 1800: continue                     # one passage, counted once
        out.append((tc, sgn)); last = tc
    if not out: return np.array([]), np.array([])
    a = np.array(out); return a[:, 0], a[:, 1]
def locate(tc, kind, group=None, lat0=None, lon0=None, rounds=5, fix_lat=None):
    """the latitude and longitude at which the Sun's depth at the passages is most nearly the same at all of them.
    `group` (an array of labels, or None) says which passages share one depth: with None, all share one, which is
    what ties the latitude down when the passages come from different seasons. Least squares of the depths about
    their mean, passages more than 3 robust widths off dropped in turn. Two false places are shut out by asking for
    a middle depth (the median over the passages in use) between 2 and 9 degrees: the mirror place on the far side of the Earth, where the Sun would be that
    much ABOVE the horizon, and the poles, where the Sun's depth is the same all day whatever the readings are.
    `fix_lat` holds the latitude and finds the longitude alone.
    returns dict(lat, lon, depth, sd (the spread of the kept passages' depths, no penalty in it), pen (the penalty:
    0 when the middle depth lies between 2 and 9), n, n_dusk, n_dawn (kept), keep (which passages were kept)) or None
    with fewer than 6 passages or fewer than 2 of either kind"""
    from scipy.optimize import least_squares
    tc = np.asarray(tc, float); kind = np.asarray(kind)
    if len(tc) < 6 or (kind > 0).sum() < 2 or (kind < 0).sum() < 2: return None
    grp = np.zeros(len(tc), int) if group is None else np.unique(np.asarray(group), return_inverse=True)[1]
    held = fix_lat is not None
    def place(p): return (fix_lat, p[0]) if held else (p[0], p[1])
    def resid(p, u):
        la, lo = place(p); d = -sun_alt(tc[u], la, lo); g = grp[u]; r = d.copy()
        for k in np.unique(g): r[g == k] -= d[g == k].mean()
        return np.concatenate([r, [10.0 * (max(0.0, 2.0 - np.median(d)) + max(0.0, np.median(d) - 9.0))]])
    allu = np.ones(len(tc), bool); cands = []
    lats = [fix_lat] if held else ([min(79.0, max(-79.0, lat0))] if lat0 is not None else []) + [-60, -40, -20, 0, 20, 40, 60]
    for la in lats:
        for lo in ([lon0] if lon0 is not None else []) + list(range(-180, 180, 15)):
            r = resid([lo] if held else [la, lo], allu); cands.append((float(np.median(np.abs(r[:-1])) + r[-1]), la, lo))
    best = None
    for c0, la0, lo0 in sorted(cands)[:5]:
        u = allu.copy(); sol = None; x0 = [lo0] if held else [la0, lo0]
        for _ in range(rounds):
            try:
                sol = least_squares(lambda p: resid(p, u), x0, bounds=([-540.0], [540.0]) if held else ([-80.0, -540.0], [80.0, 540.0]), loss='soft_l1', f_scale=0.3)
            except Exception: sol = None; break
            x0 = list(sol.x); r = resid(sol.x, allu)[:-1]; w = 1.4826 * np.median(np.abs(r[u] - np.median(r[u]))) + 1e-6
            u2 = np.abs(r - np.median(r[u])) <= max(3 * w, 0.15)
            if u2.sum() < 6 or (kind[u2] > 0).sum() < 2 or (kind[u2] < 0).sum() < 2 or (u2 == u).all(): break
            u = u2
        if sol is None: continue
        r = resid(sol.x, u); sd = float(np.std(r[:-1])); pen = float(r[-1])
        if best is None or sd + pen < best['sd'] + best['pen'] - 1e-9:
            la, lo = place(sol.x); d = -sun_alt(tc[u], la, lo)
            best = dict(lat=float(la), lon=float(((lo + 180) % 360) - 180), depth=float(d.mean()), sd=sd, pen=pen, n=int(u.sum()), n_dusk=int((kind[u] > 0).sum()), n_dawn=int((kind[u] < 0).sum()), keep=u.copy())
    return best
def depths(tc, kind, lat, lon):
    """the middle (median) depth of the Sun at the passages, at a given place: (of all, the middle of the dusks less
    the middle of the dawns). Middles, because a false passage or a ragged evening swings a mean."""
    d = -sun_alt(np.asarray(tc, float), lat, lon); kind = np.asarray(kind)
    return float(np.median(d)), (float(np.median(d[kind > 0]) - np.median(d[kind < 0])) if (kind > 0).any() and (kind < 0).any() else float('nan'))
def km(lat1, lon1, lat2, lon2):
    a, b = math.radians(lat1), math.radians(lat2); return 6371.0 * math.acos(max(-1.0, min(1.0, math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(math.radians(lon1 - lon2)))))
