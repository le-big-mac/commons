# squall.py: "When rise begins, after low, / Squalls expect and clear blow" (FitzRoy), counted for GUSTS on the half-hourly reports of English airfields.
#   squall.py count        -> out/count.out      how the reports give gusts, the strata of the usual gust share and their sizes, the events. NOTHING of a gust beside a turn.
#   squall.py worlds       -> out/worlds.out     made-up worlds: the real gusts beside the turns of ANOTHER year's barometer (sixty shifts), with nothing planted and with plants.
#   squall.py rehearse K   -> out/rehearse.out   everything the real mode prints, on the turns of the barometer K years away (K not 0).
#   squall.py real         -> out/real.out       the real pairing. It refuses to run until ~/squall/SEALED-AT exists.
# The turns of the barometer, the events and the windows are those of ~/blow/src/blow.py (sealed 14 December 2026), loaded BY PATH and not changed.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, re, csv, glob, datetime, importlib.util
import numpy as np
H = os.path.expanduser; B = H('~/squall/')
_spec = importlib.util.spec_from_file_location('blow_sealed', H('~/blow/src/blow.py')); BL = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(BL)
G = BL.G; E = BL.E; S7 = BL.S7; NAME = BL.NAME; NY = BL.NY; NDAYS = BL.NDAYS; YEAR_OF, MONTH_OF = BL.YEAR_OF, BL.MONTH_OF; DAY = BL.DAY
fm = BL.fm; clean = BL.clean; mean_of = BL.mean_of; less = BL.less; within = BL.within; up = BL.up; down = BL.down; hold = BL.hold
GW = re.compile(r'^(\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT$'); THREE = ('Newcastle', 'Leeds Bradford', 'Liverpool')

# ---------- the gust of a report ----------
def gust_of(metar):
    """(gust speed in knots or -1 if the wind group has no gust; 1 if the report is marked AUTO, else 0) of a report that east.parse calls usable and that has a wind group."""
    tok = metar.split(); i = next(k for k, x in enumerate(tok) if E.TIMEG.match(x)); j = i + 1
    while j < len(tok) and tok[j] in ('AUTO', 'COR'): j += 1
    m = GW.match(tok[j]); return (int(m.group(3)) if m and m.group(3) else -1), int('AUTO' in tok[i + 1:j])
def read_gusts(out):
    """Every report read again as ~/glass/src/glass.py reads it (the same rules for the time, for what is usable, and for two rows with one time: the wind of the first that has
    one), keeping with the wind its gust and whether the report is marked AUTO. Returns for each station the times, directions, speeds, gusts (-1: none) and AUTO marks."""
    D0 = G.D0; data = {}; seen = [(datetime.date(2015, 3, 10) - D0).days, (datetime.date(2015, 3, 11) - D0).days]
    for st in G.STATIONS:
        rec = {}
        for f in sorted(glob.glob(H('~/seven/data/raw/') + f'{st}-*.csv')):
            with open(f, newline='', encoding='utf-8', errors='replace') as fh:
                r = csv.reader(fh); head = next(r); assert head[:4] == ['station', 'valid', 'wxcodes', 'metar'], head
                for row in r:
                    if len(row) < 4: continue
                    d = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); day = (d.date() - D0).days
                    if not -1 <= day <= NDAYS: continue
                    tc = day * 1440 + d.hour * 60 + d.minute; metar = row[3]
                    usable, deg, spd = E.parse(metar); m = S7.ZG.search(metar); t = None
                    for off in (60, 0):
                        cand = tc - off; summer = any(a <= cand < b for a, b in S7.BST)
                        if summer != (off == 60): continue
                        u = S7.D0_DT + datetime.timedelta(minutes=cand)
                        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (u.day, u.hour, u.minute): t = cand; break
                        if t is None: t = cand
                    if t is None: t = tc
                    if usable:
                        u = S7.D0_DT + datetime.timedelta(minutes=t)
                        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (u.day, u.hour, u.minute): usable = False
                    if usable and st == 'EGLL' and day in seen: usable = False
                    v = ((1, deg, spd) + (gust_of(metar) if deg != E.NOGROUP else (-1, 0))) if usable else (-1, E.NOGROUP, -1, -1, 0)
                    if t in rec:
                        o = rec[t]; rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (o if o[1] != E.NOGROUP else (1,) + v[1:]))
                    else: rec[t] = v
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, deg=v[:, 1], spd=v[:, 2], gst=v[:, 3], auto=v[:, 4])
        out(f"   {st}: reports {len(ts)}; with a mean speed {int((v[:, 2] >= 0).sum())}; of those, with a gust {int((v[:, 3] >= 0).sum())}; marked AUTO {int(((v[:, 4] == 1) & (v[:, 2] >= 0)).sum())}")
    return data
def save_cache(gd): os.makedirs(B + 'cache', exist_ok=True); np.savez_compressed(B + 'cache/gust.npz', mark=np.array(G.raw_mark()), **{f'{st}__{k}': v for st, d in gd.items() for k, v in d.items()})
def load_all(out):
    """The reports as ~/glass read them (its cache), with the gust and the AUTO mark of each from this program's own reading, held to be the same reports: times, directions and speeds equal one by one."""
    data = G.load_cache(out); z = np.load(B + 'cache/gust.npz'); assert str(z['mark']) == G.raw_mark(), 'the gust cache is not of these raw files: run the count mode again'
    for st in G.STATIONS:
        d = data[st]; assert np.array_equal(d['t'], z[f'{st}__t']) and np.array_equal(d['deg'], z[f'{st}__deg']) and np.array_equal(d['spd'], z[f'{st}__spd']), st; d['gst'] = z[f'{st}__gst']; d['auto'] = z[f'{st}__auto']
    return data

# ---------- the usual share of gusts, and the anomaly ----------
NS = 28
def speed_class(sp): sp = np.asarray(sp).astype(int); return np.where(sp <= 24, sp, np.where(sp <= 26, 25, np.where(sp <= 29, 26, 27)))          # single knots to 24; 25 to 26; 27 to 29; 30 or more
def cell_of(t, sp): h = ((MONTH_OF[np.clip(t // 1440, 0, NDAYS - 1)] >= 3) & (MONTH_OF[np.clip(t // 1440, 0, NDAYS - 1)] <= 8)).astype(int); return (h * 8 + (t % 1440) // 180) * NS + speed_class(sp)
def usual(data, used, kept):
    """For each kept station: the share of its usable reports with a mean speed, in its used years, that carry a gust, by half-year (April to September; October to March),
    3-hour block of the day (universal time) and class of the mean speed (single knots to 24; 25 to 26; 27 to 29; 30 or more). Reckoned once, from the reports as they are."""
    U = {}
    for st in kept:
        d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); t = d['t'][ok]; u = used[st][YEAR_OF[t // 1440]]; key = cell_of(t[u], d['spd'][ok][u]); g = (d['gst'][ok][u] >= 0).astype(float)
        n = np.bincount(key, minlength=16 * NS); U[st] = (np.bincount(key, weights=g, minlength=16 * NS) / np.maximum(n, 1), n)
    return U
def raw_gusts(data, kept):
    R = {}
    for st in kept: d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); R[st] = (d['t'][ok], d['spd'][ok].astype(float), d['deg'][ok], (d['gst'][ok] >= 0).astype(float))
    return R
def gusts(Rg, kept, U, flags=None, speeds=None, sector_means=None):
    """Cumulative sums over each station's reports: the count, the gust flags, the anomaly (flag less the usual share for the station, half-year, 3-hour block and speed class).
    `flags` and `speeds` replace those of the reports (for the plants; the usual share is not reckoned anew). With `sector_means` the station's mean anomaly for the report's
    twelfth of the compass (calm and variable a class of their own) is taken off as well."""
    W = {}; c0 = lambda x: np.concatenate([[0.0], np.cumsum(x)])
    for st in kept:
        t, sp, dg, g = Rg[st]; g = g if flags is None else flags[st]; sp = sp if speeds is None else speeds[st]; an = g - U[st][0][cell_of(t, sp)]
        if sector_means is not None: an = an - sector_means[st][sector(dg)]
        W[st] = dict(t=t, cn=c0(np.ones(len(t))), cg=c0(g), can=c0(an))
    return W
def sector(dg): dg = np.asarray(dg); return np.where((dg >= 10) & (dg <= 360), ((dg + 15) % 360) // 30, 12)
def sector_means_of(Rg, kept, U, used):
    M = {}
    for st in kept:
        t, sp, dg, g = Rg[st]; u = used[st][YEAR_OF[np.clip(t // 1440, 0, NDAYS - 1)]]; an = g - U[st][0][cell_of(t, sp)]; s = sector(dg); M[st] = np.bincount(s[u], weights=an[u], minlength=13) / np.maximum(np.bincount(s[u], minlength=13), 1)
    return M
def about(R, W, kept, need=8, need_at=3, curves=False):
    """For each event: the mean gust anomaly of the reports BEFORE (b: the six hours up to the eve), AFTER (a: the six hours after the sign) and AT (at: the two hours up to and
    including the sign); the plain share of reports with a gust in each; whether any report of the window has a gust (gb, ga). ok: BEFORE and AFTER rest on `need` reports or more."""
    n = len(R['s']); nan = lambda: np.full(n, np.nan); O = {k: nan() for k in ('b_an', 'a_an', 'at_an', 'b_g', 'a_g', 'at_g', 'gb', 'ga')}; O['ok'] = np.zeros(n, dtype=bool)
    if curves: O['curve_b'] = np.full((n, 24), np.nan); O['curve_s'] = np.full((n, 24), np.nan); O['curve_gb'] = np.full((n, 24), np.nan)
    for si, st in enumerate(kept):
        m = np.flatnonzero(R['s'] == si)
        if not len(m): continue
        w = W[st]; te = R['te'][m]; tb = R['tb'][m]; ts = R['ts'][m]; keys = ('cn', 'cg', 'can')
        with np.errstate(divide='ignore', invalid='ignore'):
            cb, gb, ab = BL.win(w, te - 360, te, keys); ca, ga, aa = BL.win(w, ts, ts + 360, keys); ct, gt, a_t = BL.win(w, ts - 120, ts, keys)
            O['b_an'][m] = np.where(cb >= need, ab / cb, np.nan); O['a_an'][m] = np.where(ca >= need, aa / ca, np.nan); O['at_an'][m] = np.where(ct >= need_at, a_t / ct, np.nan)
            O['b_g'][m] = np.where(cb >= need, gb / cb, np.nan); O['a_g'][m] = np.where(ca >= need, ga / ca, np.nan); O['at_g'][m] = np.where(ct >= need_at, gt / ct, np.nan)
            O['gb'][m] = np.where(cb >= need, gb > 0, np.nan); O['ga'][m] = np.where(ca >= need, ga > 0, np.nan)
            if curves:
                for k in range(24):                                       # column 0: the hour 12 before; column 11: the hour up to and including the moment; column 12: the first hour after
                    for key, t0 in (('curve_b', tb), ('curve_s', ts)): c, an_ = BL.win(w, t0 + 60 * (k - 12), t0 + 60 * (k - 11), ('cn', 'can')); O[key][m, k] = np.where(c >= 1, an_ / c, np.nan)
                    c, g_ = BL.win(w, tb + 60 * (k - 12), tb + 60 * (k - 11), ('cn', 'cg')); O['curve_gb'][m, k] = np.where(c >= 1, g_ / c, np.nan)
        O['ok'][m] = (cb >= need) & (ca >= need)
    return O

# ---------- figures ----------
def within_w(v, cell, strata, m1, m2, Wm, Wy, w=None):
    """As the sealed within() of blow.py, with a weight for each event (1 if None): in each stratum the two classes' weighted means; the strata combined with W1 W2 / (W1 + W2)."""
    k = (m1 | m2) & np.isfinite(v); u, inv = np.unique(strata[k], return_inverse=True); ns = len(u); a = m1[k]; x = v[k]; c = cell[k]; ww = np.ones(int(k.sum())) if w is None else w[k]; T = np.zeros((4, ns, 312))
    np.add.at(T[0], (inv[a], c[a]), ww[a]); np.add.at(T[1], (inv[a], c[a]), (x * ww)[a]); np.add.at(T[2], (inv[~a], c[~a]), ww[~a]); np.add.at(T[3], (inv[~a], c[~a]), (x * ww)[~a])
    def est(N1, S1, N2, S2):
        b = (N1 > 0) & (N2 > 0); wt = np.where(b, N1 * N2 / np.where(b, N1 + N2, 1.0), 0.0); tot = wt.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return (wt * S1 / np.where(N1 > 0, N1, 1.0)).sum(axis=-1) / tot - (wt * S2 / np.where(N2 > 0, N2, 1.0)).sum(axis=-1) / tot
    Ty = T.reshape(4, ns, NY, 12).sum(axis=3); reps = dict(months=est(*(Wm @ T[j].T for j in range(4))), years=est(*(Wy @ Ty[j].T for j in range(4))))
    return dict(v=float(est(*T.sum(axis=2))), n=int(a.sum()), n2=int((~a).sum()), reps=reps, range=BL.rng_of(reps))
def alike(v, cell, sidx, mask, nst, Wm, Wy):
    """The mean of the stations' own means of v over the events of the mask (every station weighted alike), with its range by redrawing months and years; the stations' values."""
    vals, rm, ry = [], [], []
    for i in range(nst):
        k = mask & (sidx == i) & np.isfinite(v); S = np.bincount(cell[k], weights=v[k], minlength=312); N = np.bincount(cell[k], minlength=312).astype(float); vals.append(float(S.sum() / N.sum()) if N.sum() else float('nan'))
        with np.errstate(divide='ignore', invalid='ignore'): rm.append((Wm @ S) / (Wm @ N)); ry.append((Wy @ S.reshape(NY, 12).sum(axis=1)) / (Wy @ N.reshape(NY, 12).sum(axis=1)))
    reps = dict(months=np.nanmean(rm, axis=0), years=np.nanmean(ry, axis=0)); return dict(v=float(np.nanmean(vals)), n=int((mask & np.isfinite(v)).sum()), reps=reps, range=BL.rng_of(reps)), vals
def figures(R, O, Wm, Wy, w=None, only=None):
    """The sheet's figures, in reports in 100 (shares times 100). CHANGE: the gust anomaly AFTER less BEFORE; GAIN: AFTER less AT. Q: mean CHANGE; A: mean GAIN; K: CHANGE, very low
    and low less middling within the month of the year; P: the share of events with a gust report AFTER less the share with one BEFORE (plain: no usual share taken off)."""
    pc = BL.pclass(R); ok = O['ok'] if only is None else O['ok'] & only; low = ok & (pc <= 1); vlow = ok & (pc == 0); mid = ok & (pc == 2); ch = 100 * (O['a_an'] - O['b_an']); ga = 100 * (O['a_an'] - O['at_an']); c = R['cell']; F = {}
    F['Q_low'] = mean_of(ch, c, low, Wm, Wy, w); F['Q_verylow'] = mean_of(ch, c, vlow, Wm, Wy, w); F['Q_mid'] = mean_of(ch, c, mid, Wm, Wy, w); F['Q_high'] = mean_of(ch, c, ok & (pc == 3), Wm, Wy, w)
    F['A_low'] = mean_of(ga, c, low, Wm, Wy, w); F['A_verylow'] = mean_of(ga, c, vlow, Wm, Wy, w); F['A_mid'] = mean_of(ga, c, mid, Wm, Wy, w)
    F['K'] = within_w(ch, c, R['month'], low, mid, Wm, Wy, w); F['P_low'] = mean_of(100 * (O['ga'] - O['gb']), c, low, Wm, Wy, w); F['P_mid'] = mean_of(100 * (O['ga'] - O['gb']), c, mid, Wm, Wy, w)
    return F
FIGS = ('Q_low', 'Q_verylow', 'Q_mid', 'A_low', 'A_verylow', 'K', 'P_low')

# ---------- count ----------
def count(out):
    out('Count mode: how the reports give gusts, the strata of the usual gust share, and the events. Nothing here sets a gust beside a turn of the barometer.')
    gd = read_gusts(out); save_cache(gd); data = load_all(out); C, used, kept = E.select(data)
    out(f"\n(1) Airfields kept and years used as in the study of the couplet's other form ({len(kept)}): " + ', '.join(NAME[s] for s in kept))
    U = usual(data, used, kept); Rg = raw_gusts(data, kept); tot = np.zeros(16 * NS); totg = np.zeros(16 * NS); thin = 0; allrep = 0
    for st in kept: p, n = U[st]; tot += n; totg += p * n; thin += int(n[n < 20].sum()); allrep += int(n.sum())
    out(f"\n(2) Reports of the used years with a mean speed: {allrep}; with a gust {int(round(totg.sum()))} ({100 * totg.sum() / tot.sum():.2f} in 100). A gust is given when it is 10 knots or more above the mean speed.")
    out('   by airfield, in 100: ' + '; '.join(f"{NAME[st]} {100 * (U[st][0] * U[st][1]).sum() / U[st][1].sum():.2f}" for st in kept))
    sc = tot.reshape(16, NS).sum(axis=0); sg = totg.reshape(16, NS).sum(axis=0); labs = [str(k) for k in range(25)] + ['25-26', '27-29', '30+']
    out('   by class of the mean speed, in 100 (reports): ' + '; '.join(f"{labs[k]}: {100 * sg[k] / max(sc[k], 1):.1f} ({int(sc[k])})" for k in range(NS)))
    hb = tot.reshape(2, 8, NS).sum(axis=2); hg = totg.reshape(2, 8, NS).sum(axis=2)
    for h, lab in ((1, 'April to September'), (0, 'October to March')): out(f"   {lab}, by 3-hour block of the day (00 to 02 h and so on), in 100: " + ' '.join(f"{100 * hg[h, b] / hb[h, b]:.2f}" for b in range(8)))
    out('   the same at a mean speed of 15 to 19 knots only (so that the hour is seen apart from the speed): ' + ' | '.join(lab + ': ' + ' '.join(f"{100 * totg.reshape(2, 8, NS)[h, b, 15:20].sum() / max(tot.reshape(2, 8, NS)[h, b, 15:20].sum(), 1):.1f}" for b in range(8)) for h, lab in ((1, 'April to September'), (0, 'October to March'))))
    out(f"   the strata of the usual share: station x half-year x 3-hour block x speed class = {len(kept)} x 2 x 8 x {NS} = {len(kept) * 16 * NS} cells; reports in cells of fewer than 20 reports: {thin} ({100 * thin / allrep:.3f} in 100)")
    # AUTO against not, at equal speed class, station, half-year and block
    num = den = 0.0; na = ng_a = nn = ng_n = 0
    for st in kept:
        d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); t = d['t'][ok]; u = used[st][YEAR_OF[t // 1440]]; key = cell_of(t[u], d['spd'][ok][u]); g = (d['gst'][ok][u] >= 0).astype(float); a = d['auto'][ok][u] == 1
        n1 = np.bincount(key[a], minlength=16 * NS); n2 = np.bincount(key[~a], minlength=16 * NS); g1 = np.bincount(key[a], weights=g[a], minlength=16 * NS); g2 = np.bincount(key[~a], weights=g[~a], minlength=16 * NS); b = (n1 > 0) & (n2 > 0); wt = np.where(b, n1 * n2 / np.maximum(n1 + n2, 1), 0.0)
        num += (wt * (g1 / np.maximum(n1, 1) - g2 / np.maximum(n2, 1))).sum(); den += wt.sum(); na += int(a.sum()); ng_a += int(g[a].sum()); nn += int((~a).sum()); ng_n += int(g[~a].sum())
    out(f"   reports marked AUTO: {na} ({100 * ng_a / na:.2f} in 100 with a gust); not: {nn} ({100 * ng_n / nn:.2f}); AUTO less not within the strata of the usual share: {100 * num / den:+.3f} in 100")
    by_year = np.zeros((NY, 2))
    for st in kept:
        t, sp, dg, g = Rg[st]; y = YEAR_OF[t // 1440]; u = used[st][y]; by_year[:, 0] += np.bincount(y[u], minlength=NY); by_year[:, 1] += np.bincount(y[u], weights=g[u], minlength=NY)
    out('   by year, in 100: ' + ' '.join(f"{100 * by_year[y, 1] / max(by_year[y, 0], 1):.2f}" for y in range(NY)))
    bots = BL.find_bottoms(data, kept); R = BL.events_from(bots, used, kept); pc = BL.pclass(R)
    out(f"\n(3) The events are those of the other study (its count, sealed): {len(R['s'])}; by class (very low, low, middling, high): " + ', '.join(str(int((pc == k).sum())) for k in range(4)))
    out('   (no report\'s gust has been looked at beside any of them)')

# ---------- the deciding checks ----------
def checks(R, O, Wm, Wy, kept, key='Q_low'):
    """For one of the chief figures (Q_low: very low and low; Q_mid: middling): the figure with every half-day counted once, with every airfield weighted alike, with each
    airfield left out in turn, and the airfields' own values (those with 300 events or more of the class)."""
    pc = BL.pclass(R); ok = O['ok']; m = ok & ((pc <= 1) if key == 'Q_low' else (pc == 2)); ch = 100 * (O['a_an'] - O['b_an']); c = R['cell']
    blk = R['ts'] // 720; wb = 1.0 / np.bincount(blk - blk.min())[blk - blk.min()]; once = mean_of(ch, c, m, Wm, Wy, wb); al, vals = alike(ch, c, R['s'], m, len(kept), Wm, Wy)
    out_ = {NAME[st]: mean_of(ch, c, m & (R['s'] != i), Wm, Wy) for i, st in enumerate(kept)}; each = {NAME[st]: mean_of(ch, c, m & (R['s'] == i), Wm, Wy) for i, st in enumerate(kept)}
    big = [n for n, d in each.items() if d['n'] >= 300]; return dict(once=once, alike=al, left_out=out_, each=each, big=big, above=int(sum(each[n]['v'] > 0 for n in big)), wb=wb)
def verdict_checks(F, Ck):
    """The four checks of the first reading rule, each True or False: (a) every half-day once, (b) airfields alike, (c) each left out in turn, (d) at least eight of the airfields with events enough above nought."""
    return dict(a=up(Ck['once']), b=up(Ck['alike']), c=all(up(d) for d in Ck['left_out'].values()), d=Ck['above'] >= 8)

# ---------- made-up worlds: the real gusts beside the turns of another year's barometer ----------
SHIFTS = BL.SHIFTS; SEL_W = BOT_W = U_W = RG_W = WG_W = WM_W = WY_W = None
def planted(R, Rg, kept, U, kind, seed):
    """For every station the gust flags and the speeds with a plant laid on the REPORTS about the very low and low events. 'squalls': every tenth report (the 1st, 11th, ... in
    time) of the six hours after the sign is made a gust report. 'two': every fiftieth. 'wind': the mean speed of every report of the six hours after the sign is raised by 3
    knots, and whether it is a gust report is drawn anew with the chance of the usual share of its new cell."""
    pc = BL.pclass(R); flags = {}; speeds = {}; rng = np.random.default_rng(seed)
    for si, st in enumerate(kept):
        t, sp, dg, g = Rg[st]; g = g.copy(); sp = sp.copy()
        for e in np.flatnonzero((R['s'] == si) & (pc <= 1)):
            i, j = np.searchsorted(t, [R['ts'][e], R['ts'][e] + 360], 'right')
            if kind == 'squalls': g[i:j:10] = 1.0
            elif kind == 'two': g[i:j:50] = 1.0
            else: sp[i:j] += 3.0; g[i:j] = (rng.random(j - i) < U[st][0][cell_of(t[i:j], sp[i:j])]).astype(float)
        flags[st] = g; speeds[st] = sp
    return flags, speeds
def one_world(job):
    k, off = job; C, used, kept = SEL_W; R = BL.events_from(BOT_W, used, kept, shift=(365 * k + off) * DAY); O = about(R, WG_W, kept); o = dict(k=k, off=off, n=int(O['ok'].sum()))
    o['W0'] = {n_: clean(F) for n_, F in figures(R, O, WM_W, WY_W).items()}; Ck = checks(R, O, WM_W, WY_W, kept); o['checks'] = dict(once=clean(Ck['once']), alike=clean(Ck['alike']), above=Ck['above'], nbig=len(Ck['big']), left_clear=int(sum(up(d) for d in Ck['left_out'].values())), all4=bool(up(o['W0']['Q_low']) and all(verdict_checks(o['W0'], Ck).values())))
    for kind in ('squalls', 'two', 'wind'):
        fl, spd = planted(R, RG_W, kept, U_W, kind, 20261230 + 100 * (k + 10) + off); O2 = about(R, gusts(RG_W, kept, U_W, flags=fl, speeds=spd), kept); F2 = figures(R, O2, WM_W, WY_W); o[kind] = {n_: clean(F2[n_]) for n_ in ('Q_low', 'A_low', 'P_low')}
    return o
def worlds(out, procs=4, nboot=None):
    global SEL_W, BOT_W, U_W, RG_W, WG_W, WM_W, WY_W
    import multiprocessing as mp
    out('Made-up worlds: the real gusts beside the turns of the barometer of ANOTHER year (the same airfield, 365 k days later or earlier, k from 1 to 10, each with a week added or taken away: sixty). The unshifted pairing is not reckoned here.')
    okc = True
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}"); okc &= ok
    data = load_all(out); SEL_W = E.select(data); C, used, kept = SEL_W; BOT_W = BL.find_bottoms(data, kept); U_W = usual(data, used, kept); RG_W = raw_gusts(data, kept); WG_W = gusts(RG_W, kept, U_W); WM_W = BL.weights_months(nboot); WY_W = BL.weights_years(nboot)
    assert all((365 * k + off) != 0 for k, off in SHIFTS)
    with mp.get_context('fork').Pool(procs) as pool: res = pool.map(one_world, SHIFTS)
    J = dict(worlds=res); n = len(res); allok = okc
    def verdict(name, ok, what):
        nonlocal allok
        allok &= bool(ok); out(f"   {name}: {'PASSES' if ok else 'FAILS'}: {what}"); J.setdefault('marks', {})[name] = bool(ok)
    out(f"\n{n} worlds; events with both windows from {min(o['n'] for o in res)} to {max(o['n'] for o in res)}")
    for o in res: out(f"   k={o['k']:+d} off={o['off']:+d}: " + '; '.join(f"{f_} {o['W0'][f_]['v']:+.2f} ({o['W0'][f_]['range'][0]:+.2f} to {o['W0'][f_]['range'][1]:+.2f})" for f_ in FIGS))
    verdict('the small checks', okc, 'all pass' if okc else 'one fails')
    for f_ in FIGS:
        v = np.array([o['W0'][f_]['v'] for o in res]); h = sum(hold(o['W0'][f_]) for o in res); se = v.std(ddof=1) / np.sqrt(n); wd = np.mean([o['W0'][f_]['range'][1] - o['W0'][f_]['range'][0] for o in res])
        verdict(f'W0 {f_}', h >= 52 and abs(v.mean()) <= 3 * se, f"the range holds nought in {h} of {n} (mark: 52); the mean of the values {v.mean():+.4f}, {v.mean() / se:+.1f} of its standard errors across the worlds (mark: within 3; beyond 2 it is chased); their spread {v.std(ddof=1):.3f}; mean width of the range {wd:.2f}")
    a4 = sum(o['checks']['all4'] for o in res); ab = [o['checks']['above'] for o in res]
    out(f"   (printed, no mark) with nothing planted: L1 and all four checks pass together in {a4} of {n} worlds; airfields above nought, of {res[0]['checks']['nbig']} with events enough: " + ' '.join(str(x) for x in ab) + f"; eight or more in {sum(x >= 8 for x in ab)} worlds; every half-day once clear above in {sum(up(o['checks']['once']) for o in res)}; alike clear above in {sum(up(o['checks']['alike']) for o in res)}")
    dq = np.array([o['squalls']['Q_low']['v'] - o['W0']['Q_low']['v'] for o in res]); da = np.array([o['squalls']['A_low']['v'] - o['W0']['A_low']['v'] for o in res]); cl = sum(up(o['squalls']['Q_low']) for o in res)
    verdict('W1, squalls planted after the sign', dq.min() >= 8.5 and dq.max() <= 10.0 and da.min() >= 8.5 and da.max() <= 10.0 and cl == n, f"Q_low rises by {dq.min():.2f} to {dq.max():.2f} and A_low by {da.min():.2f} to {da.max():.2f} (mark: each between 8.5 and 10.0); Q_low clear above nought in {cl} of {n} (mark: all)")
    dq = np.array([o['wind']['Q_low']['v'] - o['W0']['Q_low']['v'] for o in res]); dp = np.array([o['wind']['P_low']['v'] - o['W0']['P_low']['v'] for o in res])
    verdict('W2, the confound alone (a stronger wind with its usual gusts)', np.abs(dq).max() <= 0.6 and dp.min() > 0, f"Q_low changes by {dq.min():+.2f} to {dq.max():+.2f} (mark: within 0.6 either way in every world); P_low rises by {dp.min():+.2f} to {dp.max():+.2f} (mark: rises in every world)")
    dq = np.array([o['two']['Q_low']['v'] - o['W0']['Q_low']['v'] for o in res]); out(f"   (printed, no mark) with every fiftieth report after the sign made a gust report (a rise of {dq.min():.2f} to {dq.max():.2f} in 100), Q_low is clear above nought in {sum(up(o['two']['Q_low']) for o in res)} of {n} worlds")
    out(f"\nALL MARKS {'PASS' if allok else 'DO NOT PASS'}"); J['all_pass'] = bool(allok); return J

# ---------- small checks ----------
def self_checks():
    res = []
    def chk(name, ok): res.append((name, bool(ok)))
    chk('the gust of a wind group: 24015G27KT gives 27, 24015KT none, VRB03KT none', gust_of('EGLL 010050Z 24015G27KT 9999') == (27, 0) and gust_of('EGLL 010050Z 24015KT 9999') == (-1, 0) and gust_of('EGLL 010050Z AUTO VRB03KT 9999') == (-1, 1))
    chk('speed classes: 0 and 24 their own; 25 and 26 one; 27 to 29 one; 30 and 45 one', list(speed_class([0, 24, 25, 26, 27, 29, 30, 45])) == [0, 24, 25, 25, 26, 26, 27, 27])
    t = np.array([0, 179, 180, 1439, 100 * 1440 + 30]); chk('the cell of a report: the 3-hour block and the half-year of its time', list(cell_of(t, np.zeros(5)) // NS) == [0, 0, 1, 7, 8 * int(3 <= MONTH_OF[100] <= 8)])
    chk('sectors: 350, 360 and 010 one; 020 the next; a calm and a variable wind a class of their own', list(sector(np.array([350, 360, 10, 20, 0, -2]))) == [0, 0, 0, 1, 12, 12])
    return res

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    os.makedirs(B + 'out', exist_ok=True); lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'count':
        for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
        count(out); open(B + 'out/count.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'worlds':
        J = worlds(out); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/worlds.json', 'w'), indent=1, default=float)
    else: print('squall.py count | worlds | rehearse K | real (the last three are written after the plan is mended)'); sys.exit(2)
