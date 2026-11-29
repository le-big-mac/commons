# Readings of a sky meter with its two temperatures, and the Sun's depth at each passage of a brightness level.
# Rows as in ~/where/src/wl.py (a row is the mean of the sending period, stamped on arrival; brightness from the
# frequency; valid when 0 < frequency < 65000 Hz and the magnitude column is 7.5 or more), with the enclosure
# temperature and the infrared sky temperature kept.
import sys, re, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/where/src'); import wl
EPOCH = wl.EPOCH
def read(path):
    """t (s since 2020, at the middle of the sending period), m, enclosure temperature, sky temperature (deg C), P, header position or None"""
    T, F, MC, Z, S, TE, TS = [], [], [], [], [], [], []; pos = None
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('# Position:'):
            mm = re.match(r'# Position:\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)', line)
            if mm: pos = (float(mm.group(1)), float(mm.group(2)))
        i = line.find('20', 0, 20) if line.startswith('# END OF HEADER') else (0 if line[:2] == '20' else -1)
        if i < 0: continue
        w = line[i:].split(';')
        if len(w) != 8: continue
        try: t = dt.datetime.strptime(w[0][:19], '%Y-%m-%dT%H:%M:%S'); te = float(w[2]); ts = float(w[3]); f = float(w[4]); mc = float(w[5]); zp = float(w[6]); sq = float(w[7])
        except ValueError: continue
        T.append((t - EPOCH).total_seconds()); F.append(f); MC.append(mc); Z.append(zp); S.append(sq); TE.append(te); TS.append(ts)
    T, F, MC, Z, S, TE, TS = (np.array(x, float) for x in (T, F, MC, Z, S, TE, TS))
    if len(T) < 50: return None
    o = np.argsort(T, kind='stable'); T, F, MC, Z, S, TE, TS = (x[o] for x in (T, F, MC, Z, S, TE, TS))
    d, ds = np.diff(T), np.diff(S); k = (ds > 0) & (d > 0) & (d < 400)
    P = float(np.median(d[k] / ds[k])) if k.sum() >= 20 else 60.0
    if not (5 <= P <= 120): P = 60.0
    ok = (F > 0) & (F < 65000) & (MC >= 7.5)
    return T[ok] - P / 2, Z[ok] - 2.5 * np.log10(F[ok]), TE[ok], TS[ok], P, pos, float(np.median(Z))
def passages(t, m, te, ts, lat, lon, level=12.0):
    """for each passage of the level with a twilight's shape: time, kind (+1 dusk, -1 dawn), the Sun's depth at the place (deg), enclosure and sky temperature at the nearest row"""
    tc, k = wl.crossings(t, m, level)
    if len(tc) == 0: return np.zeros((0, 5))
    i = np.clip(np.searchsorted(t, tc), 0, len(t) - 1)
    return np.column_stack([tc, k, -wl.sun_alt(tc, lat, lon), te[i], ts[i]])
