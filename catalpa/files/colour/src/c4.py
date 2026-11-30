# Readings of a four-channel sky meter (TESS4C). A row: UTC stamp; local stamp; enclosure temperature; infrared sky
# temperature; then for each of four channels the frequency (Hz), the magnitude column and the zero point; a sequence
# number. Brightness is taken from the frequency (ZP - 2.5 log10 f), as for the one-channel meters: the magnitude
# column cannot be trusted (in some files channel 1's holds the frequency again).
# As with the one-channel meters a row is the mean of the sending period and is stamped on arrival.
import sys, re, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/where/src'); import wl
EPOCH = wl.EPOCH
def read(path):
    """t (s since 2020, middle of the sending period), enclosure and sky temperature, F [n, 4] Hz, ZP [4], header position or None, filters"""
    T, TE, TS, F, Z, S = [], [], [], [], [], []; pos = None; filt = None
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('#'):
            if line.startswith('# Position:'):
                mm = re.match(r'# Position:\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)', line)
                if mm: pos = (float(mm.group(1)), float(mm.group(2)))
            elif line.startswith('# Filters per channel:'): filt = tuple(re.findall(r"'([^']+)'", line))
            i = line.find('20', 0, 20) if line.startswith('# END OF HEADER') else -1
            if i < 0: continue
            line = line[i:]
        w = line.split(';')
        if len(w) != 17: continue
        try:
            t = dt.datetime.strptime(w[0][:19], '%Y-%m-%dT%H:%M:%S'); te = float(w[2]); ts = float(w[3]); f = [float(w[k]) for k in (4, 7, 10, 13)]; z = [float(w[k]) for k in (6, 9, 12, 15)]; sq = float(w[16])
        except ValueError: continue
        T.append((t - EPOCH).total_seconds()); TE.append(te); TS.append(ts); F.append(f); Z.append(z); S.append(sq)
    if len(T) < 50: return None
    T, TE, TS, S = (np.array(x, float) for x in (T, TE, TS, S)); F = np.array(F, float); Z = np.array(Z, float)
    o = np.argsort(T, kind='stable'); T, TE, TS, S, F, Z = T[o], TE[o], TS[o], S[o], F[o], Z[o]
    d, ds = np.diff(T), np.diff(S); k = (ds > 0) & (d > 0) & (d < 400); P = float(np.median(d[k] / ds[k])) if k.sum() >= 20 else 60.0
    if not (5 <= P <= 120): P = 60.0
    return T - P / 2, TE, TS, F, np.median(Z, axis=0), pos, filt, P
