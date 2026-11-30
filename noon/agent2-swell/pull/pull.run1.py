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
    # second reading: centre of each bin's stretch above half its peak, guided by the line (+-36 h)
    sm = smooth(E)
    bg = np.median(E[pre], axis=0)
    fs, cs = [], []
    for k in ia:
        if fb[k] < 0.042: continue
        tg = t0 + fb[k] / m
        win = np.abs(th - tg) <= 36
        if win.sum() < 10: continue
        fw, ctr, tp, pk = half_stretch(th, sm[:, k] - bg[k], win)
        if np.isfinite(ctr): fs.append(fb[k]); cs.append(ctr)
    if len(fs) >= 4:
        c2 = np.polyfit(fs, cs, 1)
        d_sec = G * c2[0] * 3600.0 / (4 * np.pi)
    else:
        d_sec = np.nan
    return d_line, t0, nline, d_sec, len(fs), (tt, ff, inl, np.array(fs), np.array(cs))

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
        a = hist(th[:, None] - C * fsub[None, :], W, shape).mean(1)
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
    # ---- step 6: reader check, impulsive source ----
    def run(name, S, W, shape, allowed, binavg=False, mode='global', refine=False, Bv=None, seed=1, keep=False):
        rng = np.random.default_rng(seed)
        Bq = B if Bv is None else Bv
        r1, r2, n1, n2, fws = [], [], [], [], []
        for i in range(NREC):
            Em = build(th, fb, bw, S, Bq, W, shape, binavg, rng)
            d1, t0, nl, d2, nbn, _ = read_record(th, Em, fb, allowed, pre, mode=mode, refine=refine)
            r1.append(d1 / D_TRUE); r2.append(d2 / D_TRUE); n1.append(nl); n2.append(nbn)
            if keep:
                smm = smooth(Em); bgm = np.median(Em[pre], axis=0)
                for k in np.where(clear)[0]:
                    fws.append(half_stretch(th, smm[:, k] - bgm[k], np.abs(th - C * fb[k]) <= 36)[0])
        r1 = np.array(r1); r2 = np.array(r2)
        pr('%-58s line/true med %.3f [%.3f, %.3f] | second/true med %.3f [%.3f, %.3f] | hours used med %d, bins %d' % (
            name, np.median(r1), r1.min(), r1.max(), np.nanmedian(r2), np.nanmin(r2), np.nanmax(r2), np.median(n1), np.median(n2)))
        if keep: pr('    width recovered from these made-up records by the step-1 routine: median %.1f h (put in %.1f)' % (np.nanmedian(fws), W))
        return np.median(r1), np.nanmedian(r2)
    pr('\nSTEP 6. reader check: impulsive source (Gaussian history, FWHM 2 h; bin-averaged so each bin is lit for its own %.1f h), %d records each' % (C * 0.005, NREC))
    run('impulsive, S as measured, all bins', S_sm, 2.0, 'gauss', band, binavg=True, seed=11)
    run('impulsive, S as measured, bins >= 0.0525', S_sm, 2.0, 'gauss', hi, binavg=True, seed=12)
    Sflat = np.where(band & (fb > 0.04), 10.0, 0.0)
    run('impulsive, S flat (10 in every swell bin), all bins', Sflat, 2.0, 'gauss', band, binavg=True, seed=13)
    run('impulsive, S as measured, refined peak', S_sm, 2.0, 'gauss', band, binavg=True, refine=True, seed=14)
    run('impulsive, S as measured, gated reader', S_sm, 2.0, 'gauss', band, binavg=True, mode='gated', seed=15)
    run('CONTROL flat S, Gaussian measured width, all bins', Sflat, W0, 'gauss', band, seed=16)
    # ---- steps 2-5 ----
    pr('\nSTEPS 2-5. made-up records at d = 8566 km, chi-square 30 dof, background = median of 7-10 Jul per bin, %d records each' % NREC)
    res = {}
    res['base'] = run('BASELINE gauss W=%.1f, all bins, S smoothed-bg' % W0, S_sm, W0, 'gauss', band, seed=21, keep=True)
    run('width x0.5 (%.1f h)' % (0.5 * W0), S_sm, 0.5 * W0, 'gauss', band, seed=22)
    run('width x1.5 (%.1f h)' % (1.5 * W0), S_sm, 1.5 * W0, 'gauss', band, seed=23)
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
    # ---- step 7: real record ----
    pr('\nSTEP 7. the REAL record, same reader')
    for nm, al, md, rf in [('all bins', band, 'global', False), ('bins >= 0.0525', hi, 'global', False),
                           ('all bins, refined peak', band, 'global', True), ('all bins, gated reader', band, 'gated', False),
                           ('bins >= 0.0525, gated reader', hi, 'gated', False)]:
        d1, t0, nl, d2, nbn, det = read_record(th, E, fb, al, pre, mode=md, refine=rf)
        t0d = TS + dt.timedelta(hours=float(t0))
        pr('%-30s line %.0f km (/8566 = %.3f), t0 %s, hours used %d of %d peaks | second reading %.0f km (/8566 = %.3f), bins %d' % (
            nm, d1 / 1e3, d1 / D_TRUE, t0d.strftime('%d Jul %H:%M'), nl, len(det[0]), d2 / 1e3, d2 / D_TRUE, nbn))
        if nm in ('all bins', 'bins >= 0.0525'):
            pr('   second reading centres (bin: hours after storm, minus expected):', ' '.join('%.4f:%.1f(%+.1f)' % (f, c, c - C * f) for f, c in zip(det[3], det[4])))
            tt, ff, inl = det[0], det[1], det[2]
            pr('   used hourly peaks per bin:', ' '.join('%.4f:%d' % (f, int(((ff == f) & inl).sum())) for f in fb[al]))
    out.close()

if __name__ == '__main__':
    main()
