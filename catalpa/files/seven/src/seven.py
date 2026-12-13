# seven.py: "Rain before seven, fine by eleven", scored as the sheet says (sheet/expectations-seven.md, the mended form).
#   seven.py worlds      the six made-up worlds of the sheet, with their pass marks        -> out/worlds.out, out/worlds.json
#   seven.py real        the fetched reports (data/raw/STATION-YEAR.csv), scored           -> out/real.out, out/real.json
# The first draft's program is src/first-seven.py. Every rule here is the sheet's; where the sheet is silent the program stops.
import os, sys, csv, glob, json, re, datetime, zoneinfo
import numpy as np
H = os.path.expanduser; B = H('~/seven/')
STATIONS = ['EGLL', 'EGKK', 'EGSS', 'EGBB', 'EGNX', 'EGCC', 'EGGP', 'EGNM', 'EGNT', 'EGGD', 'EGTE', 'EGSH', 'EGHI']
Y0, Y1 = 2000, 2025; NY = Y1 - Y0 + 1; D0 = datetime.date(Y0, 1, 1); NDAYS = (datetime.date(Y1, 12, 31) - D0).days + 1; SEED = 20261213; NBOOT = 2000
RAIN = ('RA', 'DZ'); ANY = ('RA', 'DZ', 'SN', 'SG', 'PL', 'GR', 'GS', 'IC', 'UP')
DATES = [D0 + datetime.timedelta(days=d) for d in range(NDAYS)]; YEAR = np.array([d.year - Y0 for d in DATES]); MONTH = np.array([d.month - 1 for d in DATES]); YM = YEAR * 12 + MONTH

def last_sunday(y, m):
    d = datetime.date(y, m, 31)
    while d.weekday() != 6: d -= datetime.timedelta(days=1)
    return d
CHANGE = {(last_sunday(y, m) - D0).days for y in range(Y0, Y1 + 1) for m in (3, 10)}          # the days on which the clocks change
# summer time runs from 01:00 universal time on the last Sunday of March to 01:00 on the last Sunday of October; held to the machine's zone table below
BST = [(((last_sunday(y, 3) - D0).days) * 1440 + 60, ((last_sunday(y, 10) - D0).days) * 1440 + 60) for y in range(Y0, Y1 + 1)]
_z = zoneinfo.ZoneInfo('Europe/London')
for (a, b), y in zip(BST, range(Y0, Y1 + 1)):
    for m_, want in ((a - 1, 0), (a, 60), (b - 1, 60), (b, 0)):
        dt = datetime.datetime(Y0, 1, 1, tzinfo=datetime.timezone.utc) + datetime.timedelta(minutes=int(m_)); assert dt.astimezone(_z).utcoffset() == datetime.timedelta(minutes=want), (y, m_)

def civil(t_utc):
    off = np.zeros(len(t_utc), dtype=np.int64)
    for a, b in BST: off[(t_utc >= a) & (t_utc < b)] = 60
    return t_utc + off

def classify(wx, kinds, any_kind=False):
    """wxcodes -> (has a weather group, wet). M or empty: no weather. Split on spaces; strip one leading + or -; VC.. and RE.. are not counted; for the second reckoning DR.. and BL.. are not counted either."""
    if wx in ('', 'M'): return False, False
    wet = False
    for g in wx.split():
        if g[:1] in '+-': g = g[1:]
        if g.startswith(('VC', 'RE')): continue
        if any_kind and g.startswith(('DR', 'BL')): continue
        if any(k in g for k in kinds): wet = True
    return True, wet

ZG = re.compile(r'(?:^|\s)(\d\d)(\d\d)(\d\d)Z(?:\s|$)')
D0_DT = datetime.datetime(Y0, 1, 1)
def read_real(out):
    """{station: dict(t (universal minutes since 1 Jan 2000), rain, anyp (-1 unusable, 0 dry, 1 wet), auto, haswx)}; duplicates of one time merged; the list of groups printed."""
    data = {}; groups = {}
    for st in STATIONS:
        files = sorted(glob.glob(B + f'data/raw/{st}-*.csv')); assert len(files) == NY, (st, len(files)); rec = {}; nbad = 0; nall = 0
        for f in files:
            with open(f, newline='', encoding='utf-8', errors='replace') as fh:
                r = csv.reader(fh); head = next(r); assert head[:4] == ['station', 'valid', 'wxcodes', 'metar'], head
                for row in r:
                    if len(row) < 4: continue
                    d = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); day = (d.date() - D0).days
                    if not -1 <= day <= NDAYS: continue
                    tc = day * 1440 + d.hour * 60 + d.minute; wx, metar = row[2], row[3]; nall += 1          # amendment 1: the files give civil time; the universal time is reckoned from it and held to the text
                    usable = not (metar in ('', 'M') or 'IEM_DS3505' in metar or '//' in metar.split()); m = ZG.search(metar); t = None
                    for off in (60, 0):
                        cand = tc - off; summer = any(a <= cand < b for a, b in BST)
                        if summer != (off == 60): continue
                        u = D0_DT + datetime.timedelta(minutes=cand)
                        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (u.day, u.hour, u.minute): t = cand; break
                        if t is None: t = cand          # kept as the time of an unusable report if the text does not agree
                    if t is None: t = tc
                    if usable and (not m or (lambda u: (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (u.day, u.hour, u.minute))(D0_DT + datetime.timedelta(minutes=t))): usable = False; nbad += 1
                    if usable:
                        hw, w1 = classify(wx, RAIN); _, w2 = classify(wx, ANY, True)
                        for g in (wx.split() if wx not in ('', 'M') else []): k = groups.setdefault(g, [0, classify(g, RAIN)[1], classify(g, ANY, True)[1]]); k[0] += 1
                        v = (1 if w1 else 0, 1 if w2 else 0, 1 if ' AUTO ' in metar else 0, 1 if hw else 0)
                    else: v = (-1, -1, 0, 0)
                    if t in rec:
                        o = rec[t]; rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (max(o[0], v[0]), max(o[1], v[1]), max(o[2], v[2]), max(o[3], v[3])))
                    else: rec[t] = v
        assert nbad <= nall / 1000, f'{st}: {nbad} of {nall} reports disagree with the time in their own text'
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, rain=v[:, 0], anyp=v[:, 1], auto=v[:, 2], haswx=v[:, 3])
        out(f"   {st}: {nall} rows, {len(ts)} reports after merging repeats; usable {int((v[:, 0] >= 0).sum())}; times that disagree with their own text {nbad}; automatic {int(v[:, 2].sum())}; wet (rain or drizzle) {int((v[:, 0] == 1).sum())}; wet by any kind {int((v[:, 1] == 1).sum())}")
    if 'EGLL' in data:          # the two days of Heathrow that I have seen
        d = data['EGLL']; tl = civil(d['t']); seen = [(datetime.date(2015, 3, 10) - D0).days, (datetime.date(2015, 3, 11) - D0).days]; mask = np.isin(tl // 1440, seen); d['rain'][mask] = -1; d['anyp'][mask] = -1
    out('   every distinct weather group in the usable reports: count | wet as rain or drizzle | wet as any kind')
    for g, (n, a, b) in sorted(groups.items(), key=lambda kv: -kv[1][0]): out(f"      {g:12s} {n:8d} | {'wet' if a else 'not'} | {'wet' if b else 'not'}")
    return data

def station_tables(d, kind='rain', clock='civil', after=4):
    """For one station: C[h] = (case, rain, fine) boolean arrays over days, with the sheet's rules: windows, at least two usable reports in each, the station-year SEES at both clock hours, neither window on a clock-change day."""
    t = civil(d['t']) if clock == 'civil' else d['t']; o = np.argsort(t, kind='stable'); t = t[o]; s = d[kind][o]; hw = d['haswx'][o]
    ok = s >= 0; tt = t[ok]; ss = s[ok]; hh = hw[ok]; cw = np.concatenate([[0], np.cumsum(ss)]); days = np.arange(NDAYS)
    # SEES: per year and clock hour, at least 2 in 100 of the usable reports carry a weather group
    dd = tt // 1440; inspan = (dd >= 0) & (dd < NDAYS); yy = YEAR[np.clip(dd, 0, NDAYS - 1)]; hr = (tt % 1440) // 60
    nus = np.zeros((NY, 24)); nwx = np.zeros((NY, 24)); np.add.at(nus, (yy[inspan], hr[inspan]), 1); np.add.at(nwx, (yy[inspan], hr[inspan]), hh[inspan]); sees = (nus > 0) & (nwx >= 0.02 * nus)
    def win(lo, hi):
        i = np.searchsorted(tt, days * 1440 + lo, 'left'); j = np.searchsorted(tt, days * 1440 + hi, 'left'); return j - i, cw[j] - cw[i]
    chg = np.zeros(NDAYS + 2, bool)
    for c in CHANGE: chg[c + 1] = True          # chg[d + 1] is day d
    C = {}
    for h in range(24):
        nb, wb = win(h * 60 - 60, h * 60); na, wa = win(h * 60 + after * 60, h * 60 + after * 60 + 60)
        case = (nb >= 2) & (na >= 2) & sees[YEAR, (h - 1) % 24] & sees[YEAR, (h + after) % 24]
        touched = chg[days + 1].copy()
        if h == 0: touched |= chg[days]
        if h * 60 + after * 60 + 60 > 1440: touched |= chg[days + 2]
        C[h] = (case & ~touched, wb > 0, wa == 0)
    return C

def year_counts(case): return np.bincount(YEAR[case], minlength=NY)

def select(data, kind='rain', clock='civil', after=4):
    """Tables for every station, with the used years (>= 250 cases for seven), kept stations (>= 10 used years), round-the-clock years (>= 250 cases at every hour) and stations (>= 10 such years)."""
    T = {}; used = {}; rtc = {}
    for st, d in data.items():
        C = station_tables(d, kind, clock, after); T[st] = C; used[st] = year_counts(C[7][0]) >= 250; rtc[st] = np.all([year_counts(C[h][0]) >= 250 for h in range(24)], axis=0)
    kept = [st for st in T if used[st].sum() >= 10]; round_ = [st for st in kept if rtc[st].sum() >= 10]
    return T, used, rtc, kept, round_

def counts(T, h, stations, years):
    """R, RF, N, NF as arrays [station, year, month]: cases with rain before h, of them fine; cases without rain, of them fine. years[st]: which years of the station count."""
    out = np.zeros((4, len(stations), NY, 12))
    for i, st in enumerate(stations):
        c, r, f = T[st][h]; c = c & years[st][YEAR]
        for k, m in enumerate((c & r, c & r & f, c & ~r, c & ~r & f)): out[k, i] = np.bincount(YM[m], minlength=NY * 12).reshape(NY, 12)
    return out

def figures(cnt, W=None):
    """p, q, b and the Mantel-Haenszel ratio r over the strata station x month of the year. cnt: [4, S, Y, 12]. W: None or weights [B, Y, 12] (how often each calendar month is drawn). Returns arrays over B (or scalars)."""
    if W is None: s = cnt.sum(axis=2)[None]          # [1, 4, S, 12]
    else: s = np.einsum('bym,ksym->bksm', W, cnt)          # [B, 4, S, 12]
    R, RF, N, NF = s[:, 0], s[:, 1], s[:, 2], s[:, 3]; tot = R + N
    with np.errstate(divide='ignore', invalid='ignore'):
        p = RF.sum(axis=(1, 2)) / R.sum(axis=(1, 2)); q = NF.sum(axis=(1, 2)) / N.sum(axis=(1, 2)); b = (RF + NF).sum(axis=(1, 2)) / tot.sum(axis=(1, 2))
        num = np.where(tot > 0, (R - RF) * N / np.where(tot > 0, tot, 1), 0).sum(axis=(1, 2)); den = np.where(tot > 0, (N - NF) * R / np.where(tot > 0, tot, 1), 0).sum(axis=(1, 2)); r = num / den
    return (p, q, b, r) if W is not None else (float(p[0]), float(q[0]), float(b[0]), float(r[0]))

def weights(seed=SEED, nboot=None):
    rng = np.random.default_rng(seed); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float).reshape(-1, NY, 12)

def r95(x): x = np.asarray(x, float); x = x[np.isfinite(x)]; return (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))) if len(x) else (float('nan'), float('nan'))

def score(data, out, W=None, lines=True, beside=True):
    W = weights() if W is None else W; J = {}
    T, used, rtc, kept, round_ = select(data)
    out(f"   kept stations ({len(kept)} of {len(data)}): " + ', '.join(f"{st} ({int(used[st].sum())} years used)" for st in kept) + ('; not kept: ' + ', '.join(f"{st} ({int(used[st].sum())})" for st in data if st not in kept) if len(kept) < len(data) else ''))
    out(f"   round the clock ({len(round_)}): " + ', '.join(f"{st} ({int(rtc[st].sum())} years)" for st in round_))
    J['kept'] = {st: int(used[st].sum()) for st in kept}; J['round'] = {st: int(rtc[st].sum()) for st in round_}; J['years_used'] = {st: [int(y) + Y0 for y in np.flatnonzero(used[st])] for st in kept}
    if len(kept) < 4: out('   fewer than four stations kept: by the sheet there is no study'); return J
    c7 = counts(T, 7, kept, used); p7, q7, b7, r7 = figures(c7); bp, bq, bb, br = figures(c7, W); nrain = int(c7[0].sum()); ncase = int(c7[0].sum() + c7[2].sum())
    out(f"   cases for seven: {ncase}; with rain before seven: {nrain} ({nrain / ncase:.3f})")
    out(f"   p7 = {p7:.3f} (range {r95(bp)[0]:.3f} to {r95(bp)[1]:.3f}); q7 = {q7:.3f} ({r95(bq)[0]:.3f} to {r95(bq)[1]:.3f}); b7 = {b7:.3f} ({r95(bb)[0]:.3f} to {r95(bb)[1]:.3f}); r7 = {r7:.2f} ({r95(br)[0]:.2f} to {r95(br)[1]:.2f})")
    J.update(ncase=ncase, nrain=nrain, p7=p7, p7_range=r95(bp), q7=q7, q7_range=r95(bq), b7=b7, b7_range=r95(bb), r7=r7, r7_range=r95(br))
    per = {}
    for st in kept:
        cs = counts(T, 7, [st], used); per[st] = figures(cs) + (int(cs[0].sum()),)
    out('   station by station (p7, q7, b7, rainy mornings): ' + '; '.join(f"{st} {per[st][0]:.3f} {per[st][1]:.3f} {per[st][2]:.3f} {per[st][4]}" for st in kept)); J['stations'] = {st: per[st] for st in kept}
    hours = None
    if len(round_) >= 4:
        hours = {}; out(f"   hour by hour, on the round-the-clock station-years: h | cases | with rain before h | p_h | q_h | b_h | r_h (range)")
        BR = np.zeros((24, W.shape[0]))
        for h in range(24):
            ch = counts(T, h, round_, rtc); f = figures(ch); bf = figures(ch, W); BR[h] = bf[3]; hours[h] = f + (r95(bf[3]), int(ch[0].sum()), int(ch[0].sum() + ch[2].sum()), r95(bf[0]))
            out(f"     {h:2d} | {hours[h][6]:7d} | {hours[h][5]:6d} | {f[0]:.3f} | {f[1]:.3f} | {f[2]:.3f} | {f[3]:.2f} ({hours[h][4][0]:.2f} to {hours[h][4][1]:.2f})")
        rr = np.array([hours[h][3] for h in range(24)]); others = [h for h in range(24) if h != 7]; d3 = rr[7] - rr[others].mean(); b3 = BR[7] - BR[others].mean(axis=0); aft = list(range(13, 20)); rest = [h for h in range(24) if h not in aft]
        d4 = rr[aft].mean() - rr[rest].mean(); b4 = BR[aft].mean(axis=0) - BR[rest].mean(axis=0)
        out(f"   r7 less the mean of the 23 other r_h: {d3:+.2f} (range {r95(b3)[0]:+.2f} to {r95(b3)[1]:+.2f}); a tenth of that mean is {rr[others].mean() / 10:.2f}")
        out(f"   the mean of r_h over 13 to 19 less the mean over the other 17 hours: {d4:+.2f} (range {r95(b4)[0]:+.2f} to {r95(b4)[1]:+.2f})")
        J.update(hours={h: dict(p=hours[h][0], q=hours[h][1], b=hours[h][2], r=hours[h][3], r_range=hours[h][4], n_rain=hours[h][5], n_cases=hours[h][6], p_range=hours[h][7]) for h in range(24)}, d3=float(d3), d3_range=r95(b3), mean_others=float(rr[others].mean()), d4=float(d4), d4_range=r95(b4))
    if lines:
        out('   THE LINES (scored on rain and drizzle, civil time):'); J['lines'] = {}
        def line(k, ok, what): out(f"     {k}: {'HELD' if ok else 'FAILED'}. {what}"); J['lines'][k] = bool(ok)
        line('S1', p7 > 0.5 and r95(bp)[0] > 0.5, f"p7 = {p7:.3f}, range from {r95(bp)[0]:.3f} (the line: both above 0.50)")
        line('S2', 0.60 <= p7 <= 0.80, f"p7 = {p7:.3f} (the line: from 0.60 to 0.80)")
        line('S5', b7 >= 0.88, f"b7 = {b7:.3f} (the line: at least 0.88)")
        line('S6', r7 >= 3 and r95(br)[0] > 2, f"r7 = {r7:.2f}, range from {r95(br)[0]:.2f} (the line: at least 3, the range above 2)")
        if hours is None: out('     S3, S4: not scored (fewer than four stations round the clock)')
        else:
            line('S3', d3 > 0 and r95(b3)[0] > 0, f"r7 less the mean of the others = {d3:+.2f}, range {r95(b3)[0]:+.2f} to {r95(b3)[1]:+.2f} (the line: above nought, range clear of nought)")
            line('S4', d4 < 0 and r95(b4)[1] < 0, f"afternoon hours less the rest = {d4:+.2f}, range {r95(b4)[0]:+.2f} to {r95(b4)[1]:+.2f} (the line: below nought, range clear of nought)")
        low = min(kept, key=lambda st: per[st][0]); line('S8', all(per[st][0] > 0.5 for st in kept), f"the lowest station's p7 = {per[low][0]:.3f} ({low}, {per[low][4]} rainy mornings); the fewest rainy mornings behind any station: {min(per[st][4] for st in kept)} (the line: every kept station above 0.50)")
    if beside:
        out('   PRINTED BESIDE (these score nothing):'); J['beside'] = {}
        for lab, kw in (('every kind of falling precipitation', dict(kind='anyp')), ('the clock at Greenwich time all year', dict(clock='gmt'))):
            T2, u2, _, k2, _ = select(data, **kw); c2 = counts(T2, 7, k2, u2); f2 = figures(c2); b2 = figures(c2, W)
            out(f"     {lab}: p7 = {f2[0]:.3f} ({r95(b2[0])[0]:.3f} to {r95(b2[0])[1]:.3f}); q7 = {f2[1]:.3f}; b7 = {f2[2]:.3f}; r7 = {f2[3]:.2f} ({r95(b2[3])[0]:.2f} to {r95(b2[3])[1]:.2f}); rainy mornings {int(c2[0].sum())}; kept {len(k2)}"); J['beside'][lab] = dict(p7=f2[0], p7_range=r95(b2[0]), q7=f2[1], b7=f2[2], r7=f2[3], r7_range=r95(b2[3]), nrain=int(c2[0].sum()), kept=len(k2))
        for lab, months in (('April to September', range(3, 9)), ('October to March', [0, 1, 2, 9, 10, 11])):
            cm = np.zeros_like(c7); cm[:, :, :, list(months)] = c7[:, :, :, list(months)]; fm = figures(cm); bm = figures(cm, W)
            out(f"     {lab}: p7 = {fm[0]:.3f} ({r95(bm[0])[0]:.3f} to {r95(bm[0])[1]:.3f}); q7 = {fm[1]:.3f}; r7 = {fm[3]:.2f} ({r95(bm[3])[0]:.2f} to {r95(bm[3])[1]:.2f}); rainy mornings {int(cm[0].sum())}"); J['beside'][lab] = dict(p7=fm[0], p7_range=r95(bm[0]), q7=fm[1], r7=fm[3], r7_range=r95(bm[3]), nrain=int(cm[0].sum()))
        for k in (1, 2, 3, 4, 6):
            Tk, uk, _, kk, _ = select(data, after=k); ck = counts(Tk, 7, [st for st in kept if st in Tk], used); fk = figures(ck); out(f"     fine {k} hours after seven (the hour from {7 + k} o'clock), on the same stations and years: p = {fk[0]:.3f}, q = {fk[1]:.3f}, r = {fk[3]:.2f}; rainy mornings {int(ck[0].sum())}"); J['beside'][f'after{k}'] = dict(p=fk[0], q=fk[1], r=fk[3], nrain=int(ck[0].sum()))
        for st in kept:
            d = data[st]; t = civil(d['t']); us = d['rain'] >= 0; mn = t % 1440; y_ok = used[st][YEAR[np.clip(t // 1440, 0, NDAYS - 1)]] & (t >= 0) & (t < NDAYS * 1440)
            bw = us & y_ok & (mn >= 360) & (mn < 420); aw = us & y_ok & (mn >= 660) & (mn < 720); J['beside'][f'auto {st}'] = (float(d['auto'][bw].mean()) if bw.any() else float('nan'), float(d['auto'][aw].mean()) if aw.any() else float('nan'))
        out('     the share of automatic reports from 06:00 to 06:59 and from 11:00 to 11:59, by station: ' + '; '.join(f"{st} {J['beside'][f'auto {st}'][0]:.2f} {J['beside'][f'auto {st}'][1]:.2f}" for st in kept))
    return J

# ---------- made-up reports ----------
T_ALL = np.sort(np.concatenate([np.arange(NDAYS * 24) * 60 + 20, np.arange(NDAYS * 24) * 60 + 50]))          # universal minutes of the made-up reports
def wrap(s, rng, t=T_ALL): return dict(t=t.copy(), rain=s.copy(), anyp=s.copy(), auto=np.zeros(len(t), int), haswx=np.where(s == 1, 1, (rng.random(len(t)) < 0.10).astype(int)))
def w_independent(seed, shares=(0.05, 0.08, 0.11, 0.14), silent=None):
    rng = np.random.default_rng(seed); tl = civil(T_ALL); hour = (tl % 1440) // 60; mon = MONTH[np.clip(tl // 1440, 0, NDAYS - 1)]; data = {}
    daily = 1 + 0.4 * np.sin((np.arange(24) - 9) / 24 * 2 * np.pi); season = 1 + 0.25 * np.cos(np.arange(12) / 12 * 2 * np.pi)
    for i, sh in enumerate(shares):
        s = (rng.random(len(T_ALL)) < sh * daily[hour] * season[mon]).astype(int)
        if silent is not None and i == silent: s = np.where((hour >= 23) | (hour < 5), -1, s)
        data[STATIONS[i]] = wrap(s, rng)
    return data
def w_spells(seed, L, nst=4, wet=0.08):
    rng = np.random.default_rng(seed); data = {}
    for i in range(nst):
        starts = np.sort(rng.random(int(NDAYS * 1440 * wet / L)) * NDAYS * 1440); k = np.searchsorted(starts, T_ALL, 'right') - 1; s = ((k >= 0) & (T_ALL - starts[np.clip(k, 0, None)] < L)).astype(int); data[STATIONS[i]] = wrap(s, rng)
    return data
def w_regimes(seed, nst=6, ndays=NDAYS, specials=False):
    """Settled and unsettled days in runs (mean run five days); on unsettled days rain spells begin at a rate of 1.5 a day with lengths from an exponential law of mean 180 minutes, crossing the stations an hour apart."""
    rng = np.random.default_rng(seed); state = np.zeros(ndays, int); x = rng.random(ndays); cur = 0
    for d in range(ndays):
        if x[d] < 0.2: cur = 1 - cur
        state[d] = cur
    und = np.flatnonzero(state == 1); n = rng.poisson(1.5, len(und)); st0 = np.repeat(und, n) * 1440 + rng.random(n.sum()) * 1440; ln = rng.exponential(180, n.sum()); data = {}
    for i in range(nst):
        a = st0 + 60 * i; e = a + ln; diff = np.zeros(len(T_ALL) + 1); ia = np.searchsorted(T_ALL, a, 'left'); ie = np.searchsorted(T_ALL, e, 'left'); np.add.at(diff, ia, 1); np.add.at(diff, ie, -1); s = (np.cumsum(diff[:-1]) > 0).astype(int)
        if specials:
            ts = np.floor(a).astype(np.int64); ts = ts[(ts >= 0) & (ts < ndays * 1440)]; t2 = np.concatenate([T_ALL, ts]); s2 = np.concatenate([s, np.ones(len(ts), int)]); o = np.argsort(t2, kind='stable'); t2, s2 = t2[o], s2[o]; keep = np.concatenate([[True], np.diff(t2) > 0]); data[STATIONS[i]] = wrap(s2[keep], rng, t2[keep])
        else: data[STATIONS[i]] = wrap(s, rng)
    return data

def worlds(out):
    res = {}; ok_all = True; W = weights()
    def verdict(name, ok, what):
        nonlocal ok_all; ok_all &= bool(ok); out(f"   >>> {name}: {'PASS' if ok else 'FAIL'}. {what}"); res[name] = dict(ok=bool(ok), what=what)
    out('W1, nothing there: four stations of different wetness, each report wet by chance with a share that follows the daily round and the season'); J = score(w_independent(11), out, W, lines=False, beside=False)
    dev = max(abs(J['hours'][h]['p'] - J['hours'][h]['b']) for h in range(24)); n1 = sum(J['hours'][h]['r_range'][0] <= 1 <= J['hours'][h]['r_range'][1] for h in range(24))
    verdict('W1', 0.93 <= J['r7'] <= 1.07 and n1 >= 21, f"r7 = {J['r7']:.3f} (pass: 0.93 to 1.07); the range of r_h holds 1 at {n1} of 24 hours (pass: 21 or more); p_h differs from b_h by at most {dev:.4f} (no pass mark: pooling wet and dry stations and seasons does this with nothing there)")
    out(); out('W2, spells of two hours'); J = score(w_spells(12, 120), out, W, lines=False, beside=False); dev = max(abs(J['hours'][h]['p'] - J['hours'][h]['b']) for h in range(24)); verdict('W2 two hours', dev <= 0.02, f"p_h differs from b_h by at most {dev:.4f} (pass: 0.02)")
    out(); out('W2, spells of twenty-four hours'); J = score(w_spells(13, 1440), out, W, lines=False, beside=False); want = 1 - 1170 / 1440; dev = max(abs(J['hours'][h]['p'] - want) for h in range(24)); verdict('W2 twenty-four hours', dev <= 0.03, f"p_h differs from {want:.4f} by at most {dev:.4f} (pass: 0.03)")
    out(); out('W3, a silent station: as W1 with a fifth and wettest station that is unusable from 23:00 to 04:59'); full = w_independent(11, shares=(0.05, 0.08, 0.11, 0.14, 0.17), silent=4); J = score(full, out, W, lines=False, beside=False); three = {st: full[st] for st in STATIONS[:4]}; J3 = score(three, lambda s='': None, W, lines=False, beside=False)
    same = max(max(abs(J['hours'][h]['p'] - J3['hours'][h]['p']), abs(J['hours'][h]['r'] - J3['hours'][h]['r'])) for h in range(24))
    verdict('W3', STATIONS[4] in J['kept'] and STATIONS[4] not in J['round'] and same < 1e-12, f"the silent station is kept for seven: {STATIONS[4] in J['kept']}; round the clock: {STATIONS[4] in J['round']}; p_h and r_h differ from those of the other four alone by at most {same:.1e}")
    out(); out('W5, the clock: rain planted only from 06:00 to 06:59 civil time on every day of January and July'); rng = np.random.default_rng(15); tl = civil(T_ALL); hour = (tl % 1440) // 60; mon = MONTH[np.clip(tl // 1440, 0, NDAYS - 1)]; s = ((hour == 6) & ((mon == 0) | (mon == 6))).astype(int); d5 = {STATIONS[i]: wrap(s, rng) for i in range(4)}
    for st in d5: d5[st]['haswx'] = np.maximum(d5[st]['haswx'], (rng.random(len(T_ALL)) < 0.1).astype(int))
    T5, u5, _, k5, _ = select(d5); c, r, f = T5[STATIONS[0]][7]; janjul = ((MONTH == 0) | (MONTH == 6)); n7 = int((c & r).sum()); want7 = int((c & janjul).sum()); n6 = int((T5[STATIONS[0]][6][0] & T5[STATIONS[0]][6][1]).sum()); n8 = int((T5[STATIONS[0]][8][0] & T5[STATIONS[0]][8][1]).sum()); notcase = int((janjul & ~c).sum())
    verdict('W5', n7 == want7 and n6 == 0 and n8 == 0 and int((c & r & ~janjul).sum()) == 0, f"days of January and July that are cases for seven: {want7}, all with rain before seven: {n7}; days with rain before six: {n6}; before eight: {n8}; days of those months that are not cases (clock-change days cannot fall in them): {notcase}")
    out(); out('W4, a known answer in the middle: settled and unsettled days in runs, spells of mean three hours crossing six stations an hour apart'); Wc = weights(nboot=400)
    tot = None
    for k in range(77):          # 77 worlds of 26 years: 2,002 years for the truth
        dk = w_regimes(4000 + k); Tk, uk, _, kk, _ = select(dk); ck = counts(Tk, 7, kk, uk).sum(axis=2, keepdims=True); tot = ck if tot is None else tot + ck
    tp, tq, tb, tr = figures(tot); out(f"   the truth from 2,002 years: p7 = {tp:.4f}, q7 = {tq:.4f}, b7 = {tb:.4f}, r7 = {tr:.3f}")
    hp = hr = 0; wid = []
    for k in range(200):
        dk = w_regimes(9000 + k); Tk, uk, _, kk, _ = select(dk); ck = counts(Tk, 7, kk, uk); bp, bq, bb, br = figures(ck, Wc); lo, hi = r95(bp); hp += lo <= tp <= hi; l2, h2 = r95(br); hr += l2 <= tr <= h2; wid.append(hi - lo)
    verdict('W4', 180 <= hp <= 198 and 180 <= hr <= 198, f"of 200 worlds of the study's size, the range of p7 holds the truth in {hp} and the range of r7 in {hr} (pass: 180 to 198 each); the mean width of p7's range is {np.mean(wid):.3f}")
    out(); out('W6, specials (no pass mark): the world of W4 once, with an extra report at the minute each spell begins')
    a = w_regimes(777); bq_ = w_regimes(777, specials=True)
    for lab, dk in (('without the extras', a), ('with the extras', bq_)):
        Tk, uk, _, kk, _ = select(dk); ck = counts(Tk, 7, kk, uk); f = figures(ck); out(f"   {lab}: p7 = {f[0]:.4f}, q7 = {f[1]:.4f}, r7 = {f[3]:.3f}; rainy mornings {int(ck[0].sum())}"); res[f'W6 {lab}'] = dict(p7=f[0], q7=f[1], r7=f[3], nrain=int(ck[0].sum()))
    out(); out('ALL WORLDS PASS' if ok_all else 'A WORLD FAILED: the program is to be mended and all run again before the seal'); res['all'] = bool(ok_all); return res

if __name__ == '__main__':
    mode = sys.argv[1]; lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'worlds':
        out("The scoring program on the sheet's made-up worlds."); res = worlds(out); json.dump(res, open(B + 'out/worlds.json', 'w'), indent=1, default=float); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'real':
        sealed = open(B + 'SEALED-AT').read().strip(); out(f'The sheet and the first form of this program were fingerprinted at {sealed}; this is the program as changed by amendment 1 (sheet/amendment-1.md: the files give civil time), fingerprinted again before this run. The fetched reports, scored.'); data = read_real(out)
        res = score(data, out); json.dump(res, open(B + 'out/real.json', 'w'), indent=1, default=float); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n')
