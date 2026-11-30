"""measure.py -- the rules by which a record of a buoy (density and mean direction, hour by hour) is read for the waves of a storm that comes from the east.
Fixed on 30 November 2026 BEFORE the buoy's record of 9 to 16 July 2022 was looked at by direction; used alike on a made-up record (sim.py) and on the real one.
   bins:      the buoy's frequencies from 0.0575 to 0.1000 Hz (periods 17.4 to 10 s)
   sector:    the mean direction the waves come from lies between 60 and 130 degrees from north
   window:    from T_LOOK (11 July 00:00 UTC) to T_END (16 July 06:00 UTC, when the storm's centre is still some 200 km off)
   background of a bin: the median of its density from 3 July 00:00 to 9 July 00:00, all directions
   ONSET of a bin:  the first hour of the window from which, for six records running, the density is over three times the background and the direction is in the sector
   PEAK of a bin:   the hour of the largest three-hour mean of the density-in-the-sector, within the window
   the books' LINE: for each hour from the earliest onset to 16 July 00:00, the bin (of these) with the largest density-in-the-sector; a straight line f = m (t - t0)
                    fitted by least squares through those points; the distance is g / (4 pi m), the time of leaving is t0
   the ONSET LINE and the PEAK LINE: a straight line t = t0 + k f through the onsets (the peaks) of the bins; the distance is k g / (4 pi)."""
import calendar, numpy as np
G = 9.81; T = lambda *a: float(calendar.timegm(a + (0,) * (6 - len(a))))
T_BG0, T_BG1, T_LOOK, T_LINE_END, T_END = T(2022, 7, 3), T(2022, 7, 9), T(2022, 7, 11), T(2022, 7, 16), T(2022, 7, 16, 6)
F_LO, F_HI, D_LO, D_HI = 0.0570, 0.1005, 60.0, 130.0
def when(t): 
    import time; return time.strftime('%d July %H:%M', time.gmtime(t))
def measure(t, f, dens, direc, say=print):
    """t: seconds (hourly records); f: Hz; dens, direc: [time x freq].  Returns a dict of what the rules read."""
    sel = np.where((f >= F_LO) & (f <= F_HI))[0]; fs = f[sel]; east = (direc[:, sel] >= D_LO) & (direc[:, sel] <= D_HI); d = np.nan_to_num(dens[:, sel]); de = np.where(east, d, 0.0)
    bg = np.array([np.nanmedian(dens[(t >= T_BG0) & (t < T_BG1), k]) for k in sel]); win = (t >= T_LOOK) & (t <= T_END); idx = np.where(win)[0]
    onset = []; peak = []
    for j in range(len(sel)):
        ok = (d[:, j] > 3 * bg[j]) & east[:, j]; on = None
        for i in idx:
            if i + 6 <= len(t) and ok[i:i + 6].all() and t[i + 5] - t[i] <= 6 * 3600: on = t[i]; break
        onset.append(on)
        sm = np.convolve(de[:, j], np.ones(3) / 3, mode='same'); k = idx[np.argmax(sm[idx])]; peak.append(t[k] if sm[k] > 0 else None)
    say('bin (Hz)  period   background   onset            peak             density at the peak')
    for j in range(len(sel)): say('%.4f   %5.1f s   %8.3f   %-15s  %-15s  %8.2f' % (fs[j], 1 / fs[j], bg[j], when(onset[j]) if onset[j] else 'none', when(peak[j]) if peak[j] else 'none', d[np.where(t == peak[j])[0][0], j] if peak[j] else 0))
    out = {'bins': fs.tolist(), 'onset': onset, 'peak': peak, 'n_onsets': sum(o is not None for o in onset)}
    def tline(ts, label):
        got = [(fs[j], ts[j]) for j in range(len(sel)) if ts[j] is not None]
        if len(got) < 4: say('%s: fewer than four bins, no line' % label); return None
        x = np.array([a for a, _ in got]); y = np.array([b for _, b in got]); k, t0 = np.polyfit(x, y, 1); dist = k * G / (4 * np.pi) / 1000; rho = np.corrcoef(np.argsort(np.argsort(x)), np.argsort(np.argsort(y)))[0, 1]
        say('%s through %d bins: distance %.0f km, left on %s; rank correlation of time with frequency %.2f' % (label, len(got), dist, when(t0), rho)); return {'km': float(dist), 't0': float(t0), 'rho': float(rho), 'n': len(got)}
    out['onset_line'] = tline(onset, 'the onset line'); out['peak_line'] = tline(peak, 'the peak line')
    ons = [o for o in onset if o is not None]
    if ons:
        hrs = np.where((t >= min(ons)) & (t <= T_LINE_END))[0]; pts = [(t[i], fs[np.argmax(de[i])]) for i in hrs if de[i].max() > 0]
        if len(pts) >= 12:
            x = np.array([a for a, _ in pts]); y = np.array([b for _, b in pts]); m, c = np.polyfit(x, y, 1)
            if m > 0:
                dist = G / (4 * np.pi * m) / 1000; t0 = -c / m; say("the books' line through %d hours: distance %.0f km, left on %s" % (len(pts), dist, when(t0))); out['line'] = {'km': float(dist), 't0': float(t0), 'n': len(pts)}
            else: say("the books' line through %d hours: the loudest frequency does not rise" % len(pts)); out['line'] = {'km': None, 't0': None, 'n': len(pts)}
        else: say("the books' line: fewer than twelve hours with waves in the sector"); out['line'] = None
        frac = [float(np.mean(east[(t >= T(2022, 7, 14, 12)) & (t <= T_END), j])) for j in range(len(sel))]; out['east_share'] = dict(zip(['%.4f' % x for x in fs], frac))
        say('share of the hours from 14 July 12:00 to 16 July 06:00 with the direction in the sector, bin by bin: ' + ', '.join('%.4f %.2f' % (a, b) for a, b in zip(fs, frac)))
    return out
