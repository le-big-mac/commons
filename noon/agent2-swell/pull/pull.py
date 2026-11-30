"""Blind sizing of the spectral 'pull' on the classical ridge-line distance, buoy 51004, July 2022.
Reads only the NDBC file. Everything printed goes to pull.out."""
import gzip, sys, numpy as np, datetime as dt
G = 9.81
P = '/home/agent2/swell-data/ndbc/51004w2022.txt.gz'
TS = dt.datetime(2022, 7, 10, 21, 49)          # storm's strongest winds
D_TRUE = 8566e3
C = 4 * np.pi * D_TRUE / G / 3600.0            # hours of travel per Hz
NREC = 40
SM = 7                                          # boxcar hours for smoothing

def load():
    with gzip.open(P, 'rt') as fh:
        hdr = fh.readline().split()
        fr = np.array([float(x) for x in hdr[5:]])
        T, E = [], []
        for ln in fh:
            p = ln.split()
            if len(p) != 5 + len(fr): continue
            T.append(dt.datetime(int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4])))
            E.append([float(x) for x in p[5:]])
    E = np.array(E); E[E >= 999] = np.nan
    return T, E, fr

def hrs(t): return (t - TS).total_seconds() / 3600.0

def smooth(x, n=SM):
    k = np.ones(n) / n
    return np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, x)

def half_stretch(th, y, win):
    """y: smoothed, background removed. Peak inside win; walk out to first half-height crossings.
    returns fwhm, centre, peak time, peak value"""
    idx = np.where(win)[0]
    ip = idx[np.argmax(y[idx])]; pk = y[ip]
    if not (pk > 0): return np.nan, np.nan, th[ip], pk
    h = 0.5 * pk
    i = ip
    while i > 0 and y[i - 1] >= h: i -= 1
    if i == 0: return np.nan, np.nan, th[ip], pk
    tl = th[i - 1] + (h - y[i - 1]) / (y[i] - y[i - 1]) * (th[i] - th[i - 1])
    j = ip
    while j < len(y) - 1 and y[j + 1] >= h: j += 1
    if j == len(y) - 1: return np.nan, np.nan, th[ip], pk
    tr = th[j] + (y[j] - h) / (y[j] - y[j + 1]) * (th[j + 1] - th[j])
    return tr - tl, 0.5 * (tl + tr), th[ip], pk

# ---------- the reader (same program for made-up and real records) ----------
def read_record(th, E, fb, allowed, pre, gate=0.0075, mode='global', refine=False):
    """th hours since TS; E[nt, nb] over bins fb (full low band); allowed: bool mask of bins the line may use;
    pre: bool mask of hours used as the bin's background (for the second reading).
    Returns d_line (m), t0 (h), n used, d_second (m), n bins used"""
    w = (th >= hrs(dt.datetime(2022, 7, 15))) & (th < hrs(dt.datetime(2022, 7, 25)))
    tw = th[w]; Ew = E[w]
    ia = np.where(allowed)[0]
    def peaks(sel_fn):
        tt, ff = [], []
        for i in range(len(tw)):
            cand = sel_fn(i)
            if len(cand) == 0: continue
            k = cand[np.argmax(Ew[i, cand])]
            v = Ew[i, k]
            if not (v > 0): continue
            lo = Ew[i, k - 1] if k > 0 else -1; hi = Ew[i, k + 1] if k < len(fb) - 1 else -1
            if v < lo or v < hi: continue          # must be a local maximum of the full spectrum
            f = fb[k]
            if refine and k > 0 and k < len(fb) - 1:
                c = np.polyfit(fb[k - 1:k + 2], Ew[i, k - 1:k + 2], 2)
                if c[0] < 0:
                    fv = -c[1] / (2 * c[0])
                    if fb[k - 1] <= fv <= fb[k + 1]: f = fv
            tt.append(tw[i]); ff.append(f)
        return np.array(tt), np.array(ff)
    tt, ff = peaks(lambda i: ia)
    # start: the line with most hourly peaks within 0.006 Hz
    best = (-1, None, None)
    t0s = np.arange(-240.0, 121.0, 3.0)
    for dkm in np.arange(3000.0, 25001.0, 100.0):
        m = G / (4 * np.pi * dkm * 1e3) * 3600.0
        pred = m * (tt[None, :] - t0s[:, None])
        cnt = (np.abs(pred - ff[None, :]) <= 0.006).sum(1)
        j = np.argmax(cnt)
        if cnt[j] > best[0]: best = (cnt[j], m, t0s[j])
    m, t0 = best[1], best[2]
    inl = None
    for it in range(60):
        if mode == 'gated' and it >= 1:
            tt, ff = peaks(lambda i: ia[np.abs(fb[ia] - m * (tw[i] - t0)) <= 0.0125])
        new = np.abs(ff - m * (tt - t0)) <= gate
        if new.sum() < 5: break
        if inl is not None and len(new) == len(inl) and (new == inl).all(): break
        inl = new
        c = np.polyfit(tt[inl], ff[inl], 1)
        if c[0] <= 0: break
        m = c[0]; t0 = -c[1] / c[0]
    d_line = G / (4 * np.pi * m / 3600.0)
    nline = int(inl.sum()) if inl is not None else 0
    # second reading: centre of each bin's stretch above half its peak.
    # 'guided': peak sought within +-36 h of the line's hour for that bin; 'free': anywhere in 15-25 Jul.
    sm = smooth(E)
    bg = np.median(E[pre], axis=0)
    outs = {}
    for sec in ('guided', 'free'):
        fs, cs = [], []
        for k in ia:
            if fb[k] < 0.042: continue
            if sec == 'guided': win = np.abs(th - (t0 + fb[k] / m)) <= 36
            else: win = w
            if win.sum() < 10: continue
            fw, ctr, tp, pk = half_stretch(th, sm[:, k] - bg[k], win)
            if np.isfinite(ctr): fs.append(fb[k]); cs.append(ctr)
        if len(fs) >= 4:
            c2 = np.polyfit(fs, cs, 1); d_sec = G * c2[0] * 3600.0 / (4 * np.pi)
        else: d_sec = np.nan
        outs[sec] = (d_sec, np.array(fs), np.array(cs))
    return d_line, t0, nline, outs['guided'][0], len(outs['guided'][1]), (tt, ff, inl, outs['guided'][1], outs['guided'][2], outs['free'][0], outs['free'][1], outs['free'][2])

# ---------- the maker of made-up records ----------
def hist(tau, W, shape):
    if shape == 'gauss':
        s = W / 2.3548200450309493
        return np.exp(-0.5 * (tau / s) ** 2)
    if shape == 'box':
        return (np.abs(tau) <= W / 2).astype(float)
    if shape == 'fastrise':                       # x e^(1-x): fast rise, slow decay; FWHM = 2.446 tr
        tr = W / 2.4464
        x = tau / tr + 1.4549                     # middle of its half-height stretch sits at tau = 0
        return np.where(x > 0, x * np.exp(1 - np.clip(x, 0, None)), 0.0)
    raise ValueError(shape)

def build(th, fb, bw, S, B, W, shape, binavg, rng, nsub=41, dof=30):
    E = np.empty((len(th), len(fb)))
    for k in range(len(fb)):
        if binavg: fsub = fb[k] - bw[k] / 2 + bw[k] * (np.arange(nsub) + 0.5) / nsub
        else: fsub = np.array([fb[k]])
        Wk = W[k] if np.ndim(W) else W
        a = hist(th[:, None] - C * fsub[None, :], Wk, shape).mean(1)
        if binavg and a.max() > 0: a = a / a.max()
        E[:, k] = B[k] + S[k] * a
    return E * rng.chisquare(dof, size=E.shape) / dof

def main():
    out = open('/home/agent2/swell-pull/pull.out', 'w')
    def pr(*a):
        s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n'); out.flush()
    T, Eall, fr = load()
    th_all = np.array([hrs(t) for t in T])
    sel = (th_all >= hrs(dt.datetime(2022, 7, 7))) & (th_all < hrs(dt.datetime(2022, 7, 28)))
    nb = 16
    th = th_all[sel]; E = Eall[sel][:, :nb]; fb = fr[:nb]
    bw = np.where(fb < 0.095, 0.005, 0.01); bw[0] = 0.005
    pr('records', len(th), 'missing', int(np.isnan(E).sum()), 'max gap h', np.diff(th).max())
    pr('C hours per Hz', round(C, 2))
    band = (fb > 0.035) & (fb < 0.105)
    hi = band & (fb >= 0.0525 - 1e-9)
    pre = (th >= hrs(dt.datetime(2022, 7, 7))) & (th < hrs(dt.datetime(2022, 7, 11)))
    # ---- step 1: S and width from the real record ----
    sm = smooth(E)
    bg = np.median(E[pre], axis=0)
    S_sm = np.zeros(nb); S_raw = np.zeros(nb); S_sm_nobg = np.zeros(nb); S_raw_nobg = np.zeros(nb)
    FW = np.full(nb, np.nan); FWint = np.full(nb, np.nan)
    pr('STEP 1. real record. bin, expected arrival (h after storm), background (median 7-10 Jul), smoothed peak, raw peak, S=smoothed-bg, peak time - expected (h), FWHM h (walk-out), centre - expected (h), integral/peak/1.0645 h')
    for k in np.where(band)[0]:
        ta = C * fb[k]
        win = np.abs(th - ta) <= 36
        ps = sm[win, k].max(); prw = E[win, k].max()
        S_sm[k] = max(ps - bg[k], 0); S_raw[k] = max(prw - bg[k], 0); S_sm_nobg[k] = ps; S_raw_nobg[k] = prw
        fw, ctr, tp, pk = half_stretch(th, sm[:, k] - bg[k], win)
        FW[k] = fw
        win2 = np.abs(th - ta) <= 60
        FWint[k] = np.clip(E[win2, k] - bg[k], None, None).sum() / max(pk, 1e-9) / 1.0645
        pr('%.4f  arr %6.1f  bg %5.2f  smpk %6.2f  rawpk %6.2f  S %6.2f  dtpk %6.1f  FWHM %5.1f  dctr %6.1f  intW %5.1f' % (fb[k], ta, bg[k], ps, prw, S_sm[k], tp - ta, fw, ctr - ta, FWint[k]))
    clear = band & (S_sm > 3 * np.maximum(bg, 0.2))
    pr('bins with S > 3 x background:', fb[clear])
    W0 = float(np.nanmedian(FW[clear])); pr('WIDTH USED: median walk-out FWHM over those bins = %.1f h; mean %.1f; min %.1f max %.1f; over all band bins median %.1f' % (W0, np.nanmean(FW[clear]), np.nanmin(FW[clear]), np.nanmax(FW[clear]), np.nanmedian(FW[band])))
    pr('integral widths: median over clear bins %.1f h' % np.nanmedian(FWint[clear]))
    Wdec = float(np.sqrt(max(W0 ** 2 - (2.3548 ** 2) * ((C * 0.005) ** 2 / 12 + SM ** 2 / 12), 1.0)))
    pr('width with the bin (%.1f h box) and the %d-h smoothing taken out in quadrature: %.1f h' % (C * 0.005, SM, Wdec))
    B = bg.copy()
    S_exp = np.zeros(nb)
    for k in np.where(band)[0]: S_exp[k] = max(E[np.abs(th - C * fb[k]) <= 6, k].mean() - bg[k], 0)
    pr('S taken AT THE EXPECTED HOUR (mean of the 13 hourly values within 6 h of it, less background):', ' '.join('%.4f:%.2f' % (f, x) for f, x in zip(fb[band], S_exp[band])))
    rec = open('/home/agent2/swell-pull/pull-records.csv', 'w'); rec.write('case,i,line_over_true,second_guided_over_true,second_free_over_true,hours_used\n')
    pr('background per bin used in made-up records:', ' '.join('%.4f:%.2f' % (f, b) for f, b in zip(fb, B)))
    # ---- step 6: reader check, impulsive source ----
    def run(name, S, W, shape, allowed, binavg=False, mode='global', refine=False, Bv=None, seed=1, keep=False, gate=0.0075, dof=30):
        rng = np.random.default_rng(seed)
        Bq = B if Bv is None else Bv
        r1, r2, r3, n1, n2, fws = [], [], [], [], [], []
        for i in range(NREC):
            Em = build(th, fb, bw, S, Bq, W, shape, binavg, rng, dof=dof)
            d1, t0, nl, d2, nbn, det = read_record(th, Em, fb, allowed, pre, mode=mode, refine=refine, gate=gate)
            r1.append(d1 / D_TRUE); r2.append(d2 / D_TRUE); r3.append(det[5] / D_TRUE); n1.append(nl); n2.append(nbn)
            rec.write('%s,%d,%.4f,%.4f,%.4f,%d\n' % (name.replace(',', ';'), i, r1[-1], r2[-1], r3[-1], nl))
            if keep:
                smm = smooth(Em); bgm = np.median(Em[pre], axis=0)
                for k in np.where(clear)[0]:
                    fws.append(half_stretch(th, smm[:, k] - bgm[k], np.abs(th - C * fb[k]) <= 36)[0])
        r1 = np.array(r1); r2 = np.array(r2); r3 = np.array(r3)
        q = np.percentile(r1, [25, 75])
        pr('%-56s LINE/true med %.3f range [%.3f, %.3f] quartiles [%.3f, %.3f] | SECOND/true free med %.3f [%.3f, %.3f]; guided med %.3f [%.3f, %.3f] | hours used %d' % (
            name, np.median(r1), r1.min(), r1.max(), q[0], q[1], np.nanmedian(r3), np.nanmin(r3), np.nanmax(r3), np.nanmedian(r2), np.nanmin(r2), np.nanmax(r2), np.median(n1)))
        if keep: pr('    width recovered from these made-up records by the step-1 routine: median %.1f h (put in %.1f)' % (np.nanmedian(fws), W))
        return np.median(r1), np.nanmedian(r2)
    pr('\nSTEP 6. reader check: impulsive source (Gaussian history, FWHM 2 h; bin-averaged so each bin is lit for its own %.1f h), %d records each' % (C * 0.005, NREC))
    run('impulsive, S as measured, all bins', S_sm, 2.0, 'gauss', band, binavg=True, seed=11)
    run('impulsive, S as measured, bins >= 0.0525', S_sm, 2.0, 'gauss', hi, binavg=True, seed=12)
    Sflat = np.where(band & (fb > 0.04), 10.0, 0.0)
    run('impulsive, S flat (10 in every swell bin), all bins', Sflat, 2.0, 'gauss', band, binavg=True, seed=13)
    run('impulsive, S as measured, refined peak', S_sm, 2.0, 'gauss', band, binavg=True, refine=True, seed=14)
    run('impulsive, S as measured, gated reader', S_sm, 2.0, 'gauss', band, binavg=True, mode='gated', seed=15)
    run('CONTROL flat S in swell bins only, Gaussian W measured', Sflat, W0, 'gauss', band, seed=16)
    run('CONTROL flat S in ALL 16 bins (no band edge), W measured', np.full(nb, 10.0), W0, 'gauss', band, seed=17)
    run('CONTROL flat S in ALL 16 bins, W x1.5', np.full(nb, 10.0), 1.5 * W0, 'gauss', band, seed=18)
    run('CONTROL flat S in ALL 16 bins, fast rise slow decay', np.full(nb, 10.0), W0, 'fastrise', band, seed=19)
    # ---- steps 2-5 ----
    pr('\nSTEPS 2-5. made-up records at d = 8566 km, chi-square 30 dof, background = median of 7-10 Jul per bin, %d records each' % NREC)
    res = {}
    res['base'] = run('BASELINE gauss W=%.1f, all bins, S smoothed-bg' % W0, S_sm, W0, 'gauss', band, seed=21, keep=True)
    run('width x0.5 (%.1f h)' % (0.5 * W0), S_sm, 0.5 * W0, 'gauss', band, seed=22)
    run('width x1.5 (%.1f h)' % (1.5 * W0), S_sm, 1.5 * W0, 'gauss', band, seed=23)
    run('width x0.75 (%.1f h)' % (0.75 * W0), S_sm, 0.75 * W0, 'gauss', band, seed=41)
    run('width x1.25 (%.1f h)' % (1.25 * W0), S_sm, 1.25 * W0, 'gauss', band, seed=42)
    Wbin = np.where(clear & np.isfinite(FW), FW, W0)
    pr('    per-bin widths for the next row:', ' '.join('%.4f:%.1f' % (f, x) for f, x in zip(fb[band], Wbin[band])))
    run('each bin its OWN measured width (not one history)', S_sm, Wbin, 'gauss', band, seed=43)
    run('each bin its own width, bins >= 0.0525', S_sm, Wbin, 'gauss', hi, seed=44)
    run('box history, same FWHM', S_sm, W0, 'box', band, seed=24)
    run('fast rise slow decay, same FWHM', S_sm, W0, 'fastrise', band, seed=25)
    run('line uses only bins >= 0.0525', S_sm, W0, 'gauss', hi, seed=26)
    run('S smoothed peak, background NOT removed', S_sm_nobg, W0, 'gauss', band, seed=27)
    run('S raw peak less background', S_raw, W0, 'gauss', band, seed=28)
    run('S raw peak, background NOT removed', S_raw_nobg, W0, 'gauss', band, seed=29)
    run('bin-averaged build, width %.1f h (bin+smoothing removed)' % Wdec, S_sm, Wdec, 'gauss', band, binavg=True, seed=30)
    run('reader: refined (3-point parabola) peak frequency', S_sm, W0, 'gauss', band, refine=True, seed=31)
    run('reader: gated (line +-0.0125 Hz) local maximum', S_sm, W0, 'gauss', band, mode='gated', seed=32)
    run('no background in the made-up record (B=0)', S_sm, W0, 'gauss', band, Bv=np.zeros(nb), seed=33)
    run('bins >= 0.0525 and width x1.5', S_sm, 1.5 * W0, 'gauss', hi, seed=34)
    run('bins >= 0.0525 and width x0.5', S_sm, 0.5 * W0, 'gauss', hi, seed=35)
    run('S = density at the expected hour less background', S_exp, W0, 'gauss', band, seed=51)
    run('S at expected hour, width x1.25', S_exp, 1.25 * W0, 'gauss', band, seed=52)
    run('S at expected hour, width x1.5', S_exp, 1.5 * W0, 'gauss', band, seed=60)
    run('S at expected hour, each bin its own width', S_exp, Wbin, 'gauss', band, seed=53)
    run('reader gate +-0.0125 Hz, baseline', S_sm, W0, 'gauss', band, gate=0.0125, seed=54)
    run('reader NO gate (every hourly peak), baseline', S_sm, W0, 'gauss', band, gate=1.0, seed=55)
    run('reader gate +-0.0125 Hz, width x1.25', S_sm, 1.25 * W0, 'gauss', band, gate=0.0125, seed=56)
    run('reader NO gate, width x1.25', S_sm, 1.25 * W0, 'gauss', band, gate=1.0, seed=57)
    run('noise-free (dof 1e6), baseline', S_sm, W0, 'gauss', band, dof=1e6, seed=58)
    run('noise-free, width x1.25', S_sm, 1.25 * W0, 'gauss', band, dof=1e6, seed=59)
    run('noise-free, width x1.5', S_sm, 1.5 * W0, 'gauss', band, dof=1e6, seed=61)
    run('noise-free, each bin its own width', S_sm, Wbin, 'gauss', band, dof=1e6, seed=62)
    run('gate +-0.0125, width x1.5', S_sm, 1.5 * W0, 'gauss', band, gate=0.0125, seed=71)
    run('NO gate, width x1.5', S_sm, 1.5 * W0, 'gauss', band, gate=1.0, seed=72)
    run('gate +-0.0125, fast rise slow decay', S_sm, W0, 'fastrise', band, gate=0.0125, seed=73)
    run('NO gate, fast rise slow decay', S_sm, W0, 'fastrise', band, gate=1.0, seed=74)
    run('gate +-0.0125, each bin its own width', S_sm, Wbin, 'gauss', band, gate=0.0125, seed=75)
    run('NO gate, each bin its own width', S_sm, Wbin, 'gauss', band, gate=1.0, seed=76)
    run('gate +-0.0125, S at expected hour', S_exp, W0, 'gauss', band, gate=0.0125, seed=77)
    run('gate +-0.0125, bins >= 0.0525', S_sm, W0, 'gauss', hi, gate=0.0125, seed=78)
    run('gate +-0.0125, width x0.5', S_sm, 0.5 * W0, 'gauss', band, gate=0.0125, seed=79)
    run('gate +-0.0125, impulsive check (FWHM 2 h, bin-averaged)', S_sm, 2.0, 'gauss', band, binavg=True, gate=0.0125, seed=80)
    run('gate +-0.0125, CONTROL flat S in all 16 bins', np.full(nb, 10.0), W0, 'gauss', band, gate=0.0125, seed=81)
    # ---- step 7: real record ----
    pr('\nSTEP 7. the REAL record, same reader')
    for nm, al, md, rf in [('all bins', band, 'global', False), ('bins >= 0.0525', hi, 'global', False),
                           ('all bins, refined peak', band, 'global', True), ('all bins, gated reader', band, 'gated', False),
                           ('bins >= 0.0525, gated reader', hi, 'gated', False), ('all bins, gate 0.0125', band, 'g0125', False), ('all bins, no gate', band, 'g1', False)]:
        d1, t0, nl, d2, nbn, det = read_record(th, E, fb, al, pre, mode=('gated' if md == 'gated' else 'global'), refine=rf, gate={'g0125': 0.0125, 'g1': 1.0}.get(md, 0.0075))
        t0d = TS + dt.timedelta(hours=float(t0))
        pr('%-30s LINE %.0f km (/8566 = %.3f), t0 %s, hours used %d of %d peaks | SECOND guided %.0f km (/8566 = %.3f), bins %d; free %.0f km (/8566 = %.3f), bins %d' % (
            nm, d1 / 1e3, d1 / D_TRUE, t0d.strftime('%d Jul %H:%M'), nl, len(det[0]), d2 / 1e3, d2 / D_TRUE, nbn, det[5] / 1e3, det[5] / D_TRUE, len(det[6])))
        if nm in ('all bins', 'bins >= 0.0525'):
            pr('   guided centres (bin: hours after storm (minus expected)):', ' '.join('%.4f:%.1f(%+.1f)' % (f, c, c - C * f) for f, c in zip(det[3], det[4])))
            pr('   free centres:', ' '.join('%.4f:%.1f(%+.1f)' % (f, c, c - C * f) for f, c in zip(det[6], det[7])))
            tt, ff, inl = det[0], det[1], det[2]
            pr('   used hourly peaks per bin:', ' '.join('%.4f:%d' % (f, int(((ff == f) & inl).sum())) for f in fb[al]))
            pr('   first and last used hour per bin (h after storm):', ' '.join('%.4f:%.0f-%.0f' % (f, tt[(ff == f) & inl].min(), tt[(ff == f) & inl].max()) for f in fb[al] if ((ff == f) & inl).any()))
            if nm == 'all bins':
                for lab, lo_, hi_ in [('bins 0.0425-0.0775 (S > 3 x background)', 0.042, 0.078), ('bins 0.0475-0.0775', 0.047, 0.078), ('bins 0.0525-0.0775', 0.052, 0.078)]:
                    mk = (det[3] > lo_) & (det[3] < hi_)
                    c2 = np.polyfit(det[3][mk], det[4][mk], 1)
                    pr('   SECOND reading, guided, only %s: %.0f km (/8566 = %.3f)' % (lab, G * c2[0] * 3600 / (4 * np.pi) / 1e3, G * c2[0] * 3600 / (4 * np.pi) / D_TRUE))
                # the line through hourly peaks, only hours before the expected arrival of 0.08 Hz (to keep the 24-26 Jul sea out)
                for lab, tmax in [('hours up to 21 Jul 00:00', hrs(dt.datetime(2022, 7, 21))), ('hours up to 23 Jul 00:00', hrs(dt.datetime(2022, 7, 23)))]:
                    mk = inl & (tt < tmax)
                    c1 = np.polyfit(tt[mk], ff[mk], 1)
                    dd = G / (4 * np.pi * c1[0] / 3600.0)
                    pr('   LINE refitted through the used hourly peaks, %s (%d hours): %.0f km (/8566 = %.3f)' % (lab, mk.sum(), dd / 1e3, dd / D_TRUE))
    rec.close(); out.close()

if __name__ == '__main__':
    main()
