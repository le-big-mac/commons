# The twilight of each evening and morning at a sky meter, as one number: the depth of the Sun below the horizon at
# the instant the zenith passes a fixed brightness, and how that depth stands against the same meter's own
# twilights of the surrounding weeks (the anomaly).
#
# A brighter twilight passes the level later in the evening and earlier in the morning, so at a greater depth of the
# Sun: a positive anomaly is a twilight brighter than usual for that meter and season; a negative one, fainter.
#
#   passages(path, lat, lon, levels)   every passage of each level in one monthly file, with the Sun's depth at the
#                                      meter's place, the enclosure temperature and the infrared sky temperature
#   clear(te, ts)                      the rule for a clear twilight: both temperatures given (not 0) and the sky at
#                                      least 15 degrees colder than the enclosure
#   anomalies(t, kind, depth, ok)      depth less the running middle of the same meter's clear passages of the same
#                                      kind (dusk or dawn) within 15 days either side (10 or more of them, the passage
#                                      itself left out); nan where that cannot be had
import sys
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); sys.path.insert(1, '/home/agent1/where/src')
import bl, wl
LEVELS = (12.0, 14.0); CLEAR_DT = -15.0; WINDOW = 15 * 86400.0; LEAST = 10
def passages(path, lat=None, lon=None, levels=LEVELS):
    """rows of (t, kind, level, depth, tenc, tsky) for one file; the place is the header's unless given. None if the file cannot be used."""
    r = bl.read(path)
    if r is None: return None
    t, m, te, ts, P, pos, zp = r
    if lat is None:
        if pos is None or abs(pos[0]) > 90 or (pos[0] == 0 and pos[1] == 0): return None
        lat, lon = pos
    out = []
    if len(t) < 100: return np.zeros((0, 6))
    for lv in levels:
        p = bl.passages(t, m, te, ts, lat, lon, lv)
        for row in p: out.append((row[0], row[1], lv, row[2], row[3], row[4]))
    return np.array(out) if out else np.zeros((0, 6))
def clear(te, ts):
    te = np.asarray(te, float); ts = np.asarray(ts, float)
    return (te != 0) & (ts != 0) & (ts - te <= CLEAR_DT)
def anomalies(t, kind, depth, ok):
    """t, kind, depth: arrays for ONE meter and ONE level; ok: which passages may be used (clear, depth between 2 and 9
    at level 12 or 4 and 11 at level 14). returns the anomaly for each passage (nan where not ok or too few neighbours)"""
    t = np.asarray(t, float); kind = np.asarray(kind); depth = np.asarray(depth, float); ok = np.asarray(ok, bool)
    a = np.full(len(t), np.nan)
    for kk in (1, -1):
        s = np.where(ok & (kind == kk))[0]
        if len(s) < LEAST + 1: continue
        o = np.argsort(t[s]); s = s[o]; tt = t[s]; dd = depth[s]
        lo = np.searchsorted(tt, tt - WINDOW, 'left'); hi = np.searchsorted(tt, tt + WINDOW, 'right')
        for i in range(len(s)):
            w = np.r_[dd[lo[i]:i], dd[i + 1:hi[i]]]
            if len(w) >= LEAST: a[s[i]] = dd[i] - np.median(w)
    return a
def sun_altaz(t, lat, lon):
    """the Sun's unrefracted altitude and azimuth (degrees; azimuth from north through east), by the same low-precision
    formulas as wl.sun_alt; t: seconds since 2020-01-01 UTC"""
    import math, datetime as dt
    n = np.asarray(t, float) / 86400.0 + (dt.datetime(2020, 1, 1) - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400.0
    R = math.pi / 180; L = (280.460 + 0.9856474 * n) % 360; g = ((357.528 + 0.9856003 * n) % 360) * R
    lam = (L + 1.915 * np.sin(g) + 0.020 * np.sin(2 * g)) * R; eps = (23.439 - 0.0000004 * n) * R
    ra = np.arctan2(np.cos(eps) * np.sin(lam), np.cos(lam)); dec = np.arcsin(np.sin(eps) * np.sin(lam))
    gmst = (280.46061837 + 360.98564736629 * n) % 360; H = (gmst + lon) * R - ra; la = np.asarray(lat, float) * R
    alt = np.arcsin(np.sin(la) * np.sin(dec) + np.cos(la) * np.cos(dec) * np.cos(H))
    az = np.arctan2(-np.cos(dec) * np.sin(H), np.sin(dec) * np.cos(la) - np.cos(dec) * np.sin(la) * np.cos(H))
    return alt / R, (az / R) % 360
def along(lat, lon, az, arc):
    """the place reached from (lat, lon) by going `arc` degrees of a great circle in the direction `az` (from north through east)"""
    R = np.pi / 180; la = np.asarray(lat, float) * R; a = np.asarray(arc, float) * R; z = np.asarray(az, float) * R
    la2 = np.arcsin(np.clip(np.sin(la) * np.cos(a) + np.cos(la) * np.sin(a) * np.cos(z), -1, 1))
    lo2 = np.asarray(lon, float) * R + np.arctan2(np.sin(z) * np.sin(a) * np.cos(la), np.cos(a) - np.sin(la) * np.sin(la2))
    return la2 / R, ((lo2 / R + 180) % 360) - 180
