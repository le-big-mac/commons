# What a photometer's monthly file says about the afternoon of 12 August 2026, and the same unit's ordinary
# evenings beside it. Used by src/score.py (the sheet), src/inhand.py and src/madeup.py (the trial on made-up files).
#
# How a unit makes a row (the searcher's reading of the public firmware and server code, lit/scout-eclipse.md, and
# what the ordinary days of the eight files already on this machine show, inhand.out):
#   - a row is the MEAN of about one sample a second over the unit's sending period (30 or 60 s for the units in
#     hand), and its time is stamped by the server when the message ARRIVES, so a row stamped t tells of the sky from
#     t - P to t. P is taken from the file itself: the middle of (seconds between rows) / (steps of the sequence
#     number) over 10 to 14 August.
#   - in daylight the sensor is out of range. A sample out of range goes into the mean as magnitude 0 and as frequency
#     50000 (some units) or 0 (others), so a minute that is partly out of range has its magnitude column pulled towards
#     0 and no longer equal to ZP - 2.5 log10(frequency). The server leaves out most rows whose magnitude is 0.
#   - so brightness is taken from the FREQUENCY column, m = ZP - 2.5 log10(frequency), and a row is VALID when
#     0 < frequency < 65000 Hz, its magnitude column is 7.5 or more, and the magnitude column is not more than 0.10
#     below m (a clean minute's is equal or, when the sky is changing fast, above it; one sample out of range in sixty
#     puts it 0.14 below). A unit whose own zero point is not the file's would fail that test in every row, so the
#     unit's middle difference between the two on dark ordinary nights (its "offset") is taken off first.
import sys, math, re, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom
sys.path.insert(0, '/home/agent1/night/src'); import sky
EPOCH = dt.datetime(2026, 8, 1)
DAY = 86400.0
REF_DAYS = (8, 9, 10, 11, 13, 14, 15, 16)
def sec(d, h=0, m=0, s=0.0): return (d - 1) * DAY + h * 3600 + m * 60 + s          # seconds since 1 August 2026 00:00 UTC
class Unit: pass
def read(path, drop_day=None):
    """every row of the month, as a Unit: T (seconds since 1 August, UTC, as stamped), M (magnitude from the frequency;
    nan where the row is not valid), MC (the magnitude column), MF (magnitude from the frequency wherever the
    frequency is above 0), S (sequence number), P (sending period, s), P_month, spacing (the middle time between rows),
    off (the offset), n_off, info (header lines). Raises ValueError if the header does not say one channel and eight fields."""
    T, F, MC, Z, S = [], [], [], [], []; info = {}
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('#'):
            for key, tag in (('firmware', '# TESS firmware version:'), ('zp', '# TESS zero point:'), ('channels', '# Number of channels:'), ('fields', '# Number of fields per line:'), ('position', '# Position:'), ('device', '# Device type:')):
                if line.startswith(tag): info[key] = line.split(':', 1)[1].strip().split('2026-08-')[0].strip()
        i = line.find('2026-08-')
        if i < 0 or (i > 0 and not line.startswith('# END OF HEADER')): continue
        w = line[i:].split(';')
        if len(w) != 8: continue
        if drop_day is not None and w[0][8:10] == f'{drop_day:02d}': continue
        try: t = dt.datetime.strptime(w[0][:19], '%Y-%m-%dT%H:%M:%S'); f = float(w[4]); mc = float(w[5]); zp = float(w[6]); sq = int(float(w[7]))
        except ValueError: continue
        T.append((t - EPOCH).total_seconds()); F.append(f); MC.append(mc); Z.append(zp); S.append(sq)
    if info.get('channels') != '1' or info.get('fields') != '8': raise ValueError(f"not a one-channel file of eight fields: channels {info.get('channels')!r}, fields {info.get('fields')!r}")
    u = Unit(); T, F, MC, Z, S = (np.array(x, float) for x in (T, F, MC, Z, S)); o = np.argsort(T, kind='stable'); T, F, MC, Z, S = T[o], F[o], MC[o], Z[o], S[o]
    MF = np.full(len(T), np.nan); k = F > 0; MF[k] = Z[k] - 2.5 * np.log10(F[k])
    # the offset: rows between 00:00 and 03:00 UTC on the ordinary days, magnitude column 14 or more
    hour = (T % DAY) / 3600.0; day = np.floor(T / DAY).astype(int) + 1
    night = k & (hour < 3.0) & np.isin(day, REF_DAYS) & (MC >= 14.0)
    u.n_off = int(night.sum()); u.off = float(np.median(MC[night] - MF[night])) if u.n_off >= 30 else 0.0
    ok = k & (F < 65000) & (MC >= 7.5) & ((MC - MF - u.off) > -0.10)
    u.T, u.F, u.MC, u.MF, u.S, u.info = T, F, MC, MF, S, info; u.M = np.where(ok, MF, np.nan)
    def period(sel):
        d, ds = np.diff(T[sel]), np.diff(S[sel]); kk = (ds > 0) & (d > 0) & (d < 400)
        return (float(np.median(d[kk] / ds[kk])) if kk.sum() >= 20 else None), (float(np.median(d[(d > 0) & (d < 400)])) if ((d > 0) & (d < 400)).sum() >= 20 else None)
    p5, sp5 = period((day >= 10) & (day <= 14)); pm, spm = period(np.ones(len(T), bool))
    u.P_month = pm; u.P = p5 if p5 is not None else (pm if pm is not None else 60.0)
    if not (5 <= u.P <= 120): u.P = 60.0
    u.spacing = sp5 if sp5 is not None else (spm if spm is not None else 60.0)
    m = re.match(r'\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)', info.get('position', '')); u.position = (float(m.group(1)), float(m.group(2))) if m else None
    return u
_alt_cache = {}
def sun_alt(t, lat, lon):
    """the Sun's unrefracted altitude in degrees; t in seconds since 1 August (array). Reckoned every 20 s and joined by straight lines"""
    t = np.atleast_1d(np.asarray(t, float)); key = (round(lat, 4), round(lon, 4))
    if key not in _alt_cache: _alt_cache[key] = {}
    out = np.empty(len(t)); days = np.floor(t / DAY).astype(int)
    for dd in np.unique(days):
        if dd not in _alt_cache[key]:
            g = np.arange(dd * DAY, (dd + 1) * DAY + 21, 20.0); _alt_cache[key][dd] = (g, np.array([sky.sun_alt(EPOCH + dt.timedelta(seconds=float(x)), lat, lon) for x in g]))
        g, a = _alt_cache[key][dd]; k = days == dd; out[k] = np.interp(t[k], g, a)
    return out
def evening(u, lat, lon, day):
    """the evening twilight of one day: the valid rows from 17:00 to 23:00 UTC, each placed at the middle of its
    sending period, with the Sun 0.5 to 12 degrees below the horizon. returns (depth of the Sun, magnitude, seconds)"""
    k = (u.T >= sec(day, 17)) & (u.T <= sec(day, 23)) & ~np.isnan(u.M)
    if k.sum() == 0: return np.array([]), np.array([]), np.array([])
    t, m = u.T[k] - u.P / 2, u.M[k]; d = -sun_alt(t, lat, lon); k2 = (d >= 0.5) & (d <= 12.0)
    return d[k2], m[k2], t[k2]
def depth_of(curve, m, least=10):
    """the depth of the Sun at which an evening's rows first reach magnitude m (straight line between the two rows
    either side). Returns (depth, None), or (None, why): 'few' (fewer than `least` rows between 1 and 9 degrees),
    'bright' (m is brighter than the evening's first row), 'never' (no pair of rows brackets m)"""
    d, mg, _ = curve
    if ((d >= 1) & (d <= 9)).sum() < least: return None, 'few'
    for i in range(len(d) - 1):
        if mg[i] <= m <= mg[i + 1] and mg[i + 1] > mg[i] and d[i + 1] - d[i] < 0.5: return float(d[i] + (m - mg[i]) / (mg[i + 1] - mg[i]) * (d[i + 1] - d[i])), None
    return None, ('bright' if m < mg[0] else 'never')
def equivalent_depth(u, lat, lon, m):
    """the middle, over the ordinary evenings that give one, of the depth of the Sun at which the unit reads m; their
    number; and how many evenings had m brighter than their first valid row"""
    r = [depth_of(evening(u, lat, lon, day), m) for day in REF_DAYS]; ds = [x for x, why in r if x is not None]
    return (float(np.median(ds)) if len(ds) >= 3 else None), len(ds), sum(1 for x, why in r if why == 'bright')
def minutes_after_sunset(lat, lon, depth):
    """on the ordinary evenings, the middle number of minutes from the Sun's upper edge on the horizon (centre 0.83 below) to the given depth"""
    out = []
    for day in REF_DAYS:
        t = np.arange(sec(day, 17), sec(day, 23), 20.0); a = sun_alt(t, lat, lon)
        if not (a.max() > -0.83 and a.min() < -depth): continue
        out.append((np.interp(depth, -a, t) - np.interp(0.83, -a, t)) / 60.0)
    return float(np.median(out)) if out else None
def waking(u, lat, lon, day):
    """the first valid row after 16:00 UTC on a day: (seconds at the middle of its period, the Sun's altitude then, the magnitude)"""
    k = np.where((u.T >= sec(day, 16)) & (u.T <= sec(day, 23)) & ~np.isnan(u.M))[0]
    if len(k) == 0: return None
    i = k[0]; return float(u.T[i] - u.P / 2), float(sun_alt(u.T[i] - u.P / 2, lat, lon)[0]), float(u.M[i])
def alive(u):
    """was the unit sending on 12 August, and often enough to be used? Rows (valid or not) between 02:00 and 05:00 UTC
    and between 20:30 and 23:30 UTC that day, and rows not more than 150 s apart at the middle. (The server leaves out
    rows that are wholly out of range, so a unit that stayed out of range all afternoon has no rows then and still
    counts as alive, as it should. A unit switched off for the afternoon only would also count; it cannot be told.)"""
    a = ((u.T >= sec(12, 2)) & (u.T <= sec(12, 5))).any(); b = ((u.T >= sec(12, 20, 30)) & (u.T <= sec(12, 23, 30))).any()
    return bool(a and b and u.spacing <= 150)
def seq_steady(u):
    """does the sequence number run on without falling from the first row after 02:00 to the last before 23:30 UTC on 12 August? (printed, not used)"""
    k = np.where((u.T >= sec(12, 2)) & (u.T <= sec(12, 23, 30)))[0]
    return bool(len(k) > 1 and np.all(np.diff(u.S[k]) >= 0))
def sun_up_seconds(u, lat, lon, day, clock):
    """seconds of valid rows (each row counts its sending period), placed at their middles, within 15 minutes of a clock time on a given day, with the Sun more than 1 degree up"""
    t0 = sec(day) + clock; k = ~np.isnan(u.M) & (np.abs(u.T - u.P / 2 - t0) <= 900)
    return float((sun_alt(u.T[k] - u.P / 2, lat, lon) > 1.0).sum() * u.P) if k.any() else 0.0
class Light:
    """the share of the Sun's light left uncovered at one place, second by second round the maximum (limb darkening 0.6)"""
    def __init__(self, eph, lat, lon, h=0.0, half=1500):
        r = geom.local(eph, lat, lon, h, (17, 30), (19, 30)); k = r['kmax']; a, b = max(0, k - half), min(len(r['jd']), k + half + 1)
        self.t = (r['jd'][a:b] - geom.JD0) * DAY + sec(12); self.f = np.array([geom.limb_fraction(r['sep'][i], r['rs'][i], r['rm'][i])[0] for i in range(a, b)])
        self.c = np.concatenate([[0.0], np.cumsum((self.f[1:] + self.f[:-1]) / 2)])                 # the integral of the light left, from the first second
        self.tmax = float((r['t_max'] - geom.JD0) * DAY + sec(12)); self.res = r
        self.mid = self.tmax if not r['total'] else float(((r['c2'] + r['c3']) / 2 - geom.JD0) * DAY + sec(12))
    def at(self, t): return np.interp(t, self.t, self.f)
    def mean(self, t, P):
        """the mean of the light left over the P seconds that end at t"""
        if P <= 0: return self.at(t)
        return (np.interp(t, self.t, self.c) - np.interp(np.asarray(t) - P, self.t, self.c)) / P
def fit_shift(light, t, m, P, half=480, trend=False, floor=True):
    """the shift in time (seconds, positive: the rows run late) that best lays the computed light curve on the rows
    stamped within `half` seconds of the computed maximum. Model: brightness = A * (the light left, averaged over the P
    seconds before t - shift) * (a steady drift in time, if trend) + B (the floor, if floor); P = 0 takes each row as
    the sky at its stamped instant. Least squares in magnitudes; the shift is searched second by second from -150 to
    +150. returns (shift, rms, A, B, drift in magnitudes a minute, number of rows), or None with fewer than 5 rows,
    fewer than 2 on either side of the maximum, or a best shift at either end of the search"""
    k = (np.abs(t - light.tmax) <= half) & ~np.isnan(m); tt, mm = t[k] - light.tmax, m[k]
    if k.sum() < 5 or (tt < 0).sum() < 2 or (tt > 0).sum() < 2: return None
    flux = 10 ** (-0.4 * mm); best = None; w = 1.0 / flux
    drifts = np.arange(-0.30, 0.3001, 0.02) if trend else [0.0]
    for s in drifts:
        tr = 10 ** (-0.4 * s * tt / 60.0)
        for shift in np.arange(-150, 150.5, 1.0):
            g = light.mean(tt + light.tmax - shift, P) * tr
            if floor:
                G = np.vstack([g * w, w]).T; sol, *_ = np.linalg.lstsq(G, flux * w, rcond=None); A, Bf = sol
                if A <= 0: continue
                if Bf < 0: Bf = 0.0; A = float((g * w) @ (flux * w) / ((g * w) @ (g * w)))
            else: Bf = 0.0; A = float((g * w) @ (flux * w) / ((g * w) @ (g * w)))
            mod = A * g + Bf
            if np.any(mod <= 0): continue
            rms = float(np.sqrt(np.mean((-2.5 * np.log10(mod) - mm) ** 2)))
            if best is None or rms < best[1]: best = (float(shift), rms, float(A), float(Bf), float(s), int(k.sum()))
    if best is None or abs(best[0]) >= 150: return None
    return best
def fit_slope(light, t, m, P, lo=0.003, half=900):
    """inside one place: how the unit's magnitude goes with the light left as the eclipse deepens and passes. Rows
    stamped within `half` seconds of the computed maximum, with `lo` or more of the light left on average over their
    own period; m = a + slope * (-2.5 log10 light left) + drift * minutes. A sky that follows the uncovered Sun one for
    one has slope 1. returns (slope, drift in magnitudes a minute, number of rows, rms), or None with fewer than 6 rows,
    fewer than 2 on either side of the maximum, or less than 0.75 magnitude between the least and most light"""
    k = (np.abs(t - light.tmax) <= half) & ~np.isnan(m)
    if k.sum() == 0: return None
    tt, mm = t[k], m[k]; L = light.mean(tt, P); k2 = L >= lo; tt, mm, L = tt[k2], mm[k2], L[k2]
    if len(tt) < 6 or (tt < light.tmax).sum() < 2 or (tt > light.tmax).sum() < 2: return None
    x = -2.5 * np.log10(L)
    if x.max() - x.min() < 0.75: return None
    G = np.vstack([np.ones(len(x)), x, (tt - light.tmax) / 60.0]).T; sol, *_ = np.linalg.lstsq(G, mm, rcond=None)
    return float(sol[1]), float(sol[2]), int(len(x)), float(np.sqrt(np.mean((G @ sol - mm) ** 2)))
def darkest(light, u, half=300):
    """the darkest valid row stamped within `half` seconds of the computed maximum: (magnitude, the stamped seconds, its index) or None"""
    k = np.where((np.abs(u.T - light.tmax) <= half) & ~np.isnan(u.M))[0]
    if len(k) == 0: return None
    i = k[np.argmax(u.M[k])]; return float(u.M[i]), float(u.T[i]), int(i)
def columns(u, i):
    """the two rows on each side of row i (each within two and a half row spacings of it): the largest of
    (magnitude column - magnitude from the frequency - the unit's offset). A unit that averages its magnitudes apart
    from its frequencies gives a positive figure when the sky changed fast within the period. A row is used only if its
    frequency is under 12,000 Hz (on ordinary days the units' two columns disagree in two bands of frequency above
    that, by a fault of their own) and both its magnitude column and the magnitude from its frequency are 7.5 or more
    (a row mostly out of range is not used); None if no row can be used"""
    out = []
    for j in (i - 2, i - 1, i + 1, i + 2):
        if 0 <= j < len(u.T) and abs(u.T[j] - u.T[i]) <= 2.5 * u.spacing and 0 < u.F[j] < 12000 and u.MC[j] >= 7.5 and not np.isnan(u.MF[j]) and u.MF[j] >= 7.5: out.append(u.MC[j] - u.MF[j] - u.off)
    return float(max(out)) if out else None
def km(lat1, lon1, lat2, lon2):
    a = math.radians(lat1); b = math.radians(lat2); return 6371.0 * math.acos(min(1.0, math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(math.radians(lon1 - lon2))))
def groups(points, reach):
    """join points (name, lat, lon) into groups: two points nearer than `reach` km are in one group, and so on along chains. returns {name: group number}"""
    g = {p[0]: i for i, p in enumerate(points)}
    for i, a in enumerate(points):
        for b in points[i + 1:]:
            if km(a[1], a[2], b[1], b[2]) <= reach and g[a[0]] != g[b[0]]:
                old, new = g[b[0]], g[a[0]]
                for n in g:
                    if g[n] == old: g[n] = new
    return g
def hms(t):
    s = int(round(t)) % 86400; return f'{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}'
