"""lib.py -- Hurricane Larry (September 2021) at five buoys of the western Atlantic: the track, the buoys' records, and the RULES by which a record is read.
The rules were fixed on 30 November 2026 before any buoy's record of September 2021 was looked at; they are used alike on made-up records (sim.py) and on the
real ones (real.py).
   bins:        the buoy's frequencies from 0.0525 to 0.1000 Hz (periods 19 to 10 s); all directions together, as the books' method has it
   background:  of a bin, the median of its density from 20 August 00:00 to 1 September 00:00
   window:      3 September 00:00 to 12 September 00:00 UTC
   ONSET of a bin:  the first hour of the window from which, for six records running, the density is over three times the background (and over 0.05 m2/Hz)
   PEAK of a bin:   the hour of the largest three-record mean of its density within the window
   the books' LINE: for each record from the earliest onset to the latest peak, the bin (of these) with the largest density; a straight line f = m (t - t0) by
                    least squares through those points; the distance is g / (4 pi m), the time of leaving t0
   ONSET LINE, PEAK LINE: a straight line t = t0 + k f through the bins' onsets (peaks); the distance is k g / (4 pi)
   what a line is held against: the storm's distance from that buoy, by the best track, at the line's own time of leaving (none if that is before the first fix)"""
import calendar, gzip, math, os, time, numpy as np
G = 9.81; T = lambda *a: float(calendar.timegm(a + (0,) * (6 - len(a))))
T_BG0, T_BG1, T_LOOK, T_END = T(2021, 8, 20), T(2021, 9, 1), T(2021, 9, 3), T(2021, 9, 12)
F_LO, F_HI = 0.0520, 0.1005
BUOY = {'41049': (27.505, -62.271), '41046': (23.840, -68.340), '41047': (27.557, -71.480), '41048': (31.878, -69.722), '41002': (31.743, -74.955)}      # NDBC station table, fetched 30 November 2026
HURDAT = os.path.expanduser('~/swell-data/hurdat/hurdat2-1851-2025-092326.txt'); NDBC = os.path.expanduser('~/swell-data/ndbc2021')
def when(t): return time.strftime('%d %b %H:%M', time.gmtime(t)) if t is not None else 'none'
def gc(lat1, lon1, lat2, lon2):
    p1, p2, dl = math.radians(lat1), math.radians(lat2), math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2; d = 2 * 6371.0 * math.asin(math.sqrt(a))
    b = math.degrees(math.atan2(math.sin(dl) * math.cos(p2), math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) % 360
    return d, b
def track(sid='AL122021'):
    """-> arrays: time (s), latitude, longitude, wind (kt) of the six-hourly fixes (00, 06, 12, 18 UTC)"""
    out = []; on = False
    for l in open(HURDAT, encoding='ascii', errors='replace'):
        f = [x.strip() for x in l.split(',')]
        if l[:2].isalpha() and l[2:4].isdigit(): on = f[0] == sid; continue
        if on and f[1] in ('0000', '0600', '1200', '1800'):
            out.append((float(calendar.timegm((int(f[0][:4]), int(f[0][4:6]), int(f[0][6:8]), int(f[1][:2]), 0, 0))), float(f[4][:-1]) * (1 if f[4][-1] == 'N' else -1), float(f[5][:-1]) * (-1 if f[5][-1] == 'W' else 1), float(f[6])))
    return tuple(np.array(x) for x in zip(*out))
def dist_from(buoy, tr):
    """the storm's distance (km) and bearing from a buoy at each fix"""
    d = [gc(BUOY[buoy][0], BUOY[buoy][1], la, lo) for la, lo in zip(tr[1], tr[2])]; return np.array([x[0] for x in d]), np.array([x[1] for x in d])
def read(station, kind='w'):
    L = gzip.open(os.path.join(NDBC, '%s%s2021.txt.gz' % (station, kind)), 'rt').read().split('\n'); head = L[0].split(); f = np.array([float(x) for x in head[5:]]); t = []; v = []
    for l in L[1:]:
        p = l.split()
        if len(p) != 5 + len(f): continue
        t.append(calendar.timegm((int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), 0))); v.append([float(x) for x in p[5:]])
    v = np.array(v); v[v >= 999] = np.nan; return np.array(t, dtype=float), f, v
def measure(t, f, dens, tr_t=None, tr_km=None, say=print):
    sel = np.where((f >= F_LO) & (f <= F_HI))[0]; fs = f[sel]; d = np.nan_to_num(dens[:, sel]); bg = np.array([np.nanmedian(dens[(t >= T_BG0) & (t < T_BG1), k]) for k in sel])
    idx = np.where((t >= T_LOOK) & (t <= T_END))[0]; onset = []; peak = []
    for j in range(len(sel)):
        ok = (d[:, j] > 3 * bg[j]) & (d[:, j] > 0.05); on = None
        for i in idx:
            if i + 6 <= len(t) and ok[i:i + 6].all() and t[i + 5] - t[i] <= 6 * 3600: on = t[i]; break
        onset.append(on); sm = np.convolve(d[:, j], np.ones(3) / 3, mode='same'); k = idx[np.argmax(sm[idx])]; peak.append(t[k])
    say('bin (Hz)  period   background   onset            peak             density at the peak')
    for j in range(len(sel)): say('%.4f   %5.1f s   %8.3f   %-15s  %-15s  %8.2f' % (fs[j], 1 / fs[j], bg[j], when(onset[j]), when(peak[j]), d[np.where(t == peak[j])[0][0], j]))
    out = {'n_onsets': sum(o is not None for o in onset), 'onset': onset, 'peak': peak, 'bins': fs.tolist()}
    def held(dist, t0):
        if tr_t is None or t0 is None or dist is None or t0 < tr_t[0] or t0 > tr_t[-1]: return None
        return float(np.interp(t0, tr_t, tr_km))
    def tline(ts, label, key):
        got = [(fs[j], ts[j]) for j in range(len(sel)) if ts[j] is not None]
        if len(got) < 5: say('%s: fewer than five bins, no line' % label); out[key] = None; return
        x = np.array([a for a, _ in got]); y = np.array([b for _, b in got]); k, t0 = np.polyfit(x, y, 1); dist = k * G / (4 * np.pi) / 1000; rho = float(np.corrcoef(np.argsort(np.argsort(x)), np.argsort(np.argsort(y)))[0, 1]); tk = held(dist, t0)
        say('%s through %d bins: %.0f km, left on %s (rank correlation %.2f)%s' % (label, len(got), dist, when(t0), rho, '; the track then: %.0f km; ratio %.2f' % (tk, dist / tk) if tk else '; no fix of the track at that time'))
        out[key] = {'km': float(dist), 't0': float(t0), 'rho': rho, 'track_km': tk, 'ratio': (dist / tk) if tk else None}
    tline(onset, 'the onset line', 'onset_line'); tline(peak, 'the peak line', 'peak_line')
    ons = [o for o in onset if o is not None]
    if ons:
        hrs = np.where((t >= min(ons)) & (t <= max(peak)))[0]; pts = [(t[i], fs[np.argmax(d[i])]) for i in hrs]
        if len(pts) >= 12:
            x = np.array([a for a, _ in pts]); y = np.array([b for _, b in pts]); m, c = np.polyfit(x, y, 1)
            if m > 0:
                dist = G / (4 * np.pi * m) / 1000; t0 = -c / m; tk = held(dist, t0)
                say("the books' line through %d records: %.0f km, left on %s%s" % (len(pts), dist, when(t0), '; the track then: %.0f km; ratio %.2f' % (tk, dist / tk) if tk else '; no fix of the track at that time'))
                out['line'] = {'km': float(dist), 't0': float(t0), 'track_km': tk, 'ratio': (dist / tk) if tk else None, 'n': len(pts)}
            else: say("the books' line through %d records: the loudest frequency does not rise" % len(pts)); out['line'] = None
        else: say("the books' line: fewer than twelve records"); out['line'] = None
    else: say('no onset in any bin'); out['line'] = None
    return out
