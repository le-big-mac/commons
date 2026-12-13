# east.py: "When the rain is from the east, it is for four-and-twenty hours, at least", scored as the sheet says (sheet/expectations-east.md).
#   east.py worlds [n]   the sheet's made-up worlds with their pass marks (n worlds each; the sheet's number is 200)   -> out/worlds.out, worlds.json
#   east.py real         the reports of ~/seven/data/raw, scored                                                    -> out/real.out, real.json
# Time, USABLE and WET are those of ~/seven/src/seven.py as amended (imported, not copied). Every other rule is this sheet's.
import os, sys, csv, glob, json, re, datetime
import numpy as np
H = os.path.expanduser; B = H('~/east/'); sys.path.insert(0, H('~/seven/src'))
import seven as S7
STATIONS = S7.STATIONS; Y0, Y1, NY, D0, NDAYS = S7.Y0, S7.Y1, S7.NY, S7.D0, S7.NDAYS; SEED = 20261214; NBOOT = 2000
QN = ['none', 'north', 'east', 'south', 'west']; EAST = 2
WIND = re.compile(r'(?:^|\s)(\d{3}|VRB)\d{2,3}(?:G\d{2,3})?KT(?=\s|$)')
DATES = [D0 + datetime.timedelta(days=d) for d in range(NDAYS + 3)]; YEAR_OF = np.array([min(max(d.year - Y0, 0), NY - 1) for d in DATES]); MONTH_OF = np.array([d.month - 1 for d in DATES])

def quarter(deg):
    """EAST 050 to 130, SOUTH 140 to 220, WEST 230 to 310, NORTH 320 to 360 and 010 to 040; 0 = no quarter (VRB, 000, no group)."""
    if deg is None or deg <= 0 or deg > 360: return 0
    if 45 < deg < 135: return 2
    if 135 < deg < 225: return 3
    if 225 < deg < 315: return 4
    return 1

def wind_of(metar):
    m = WIND.search(metar)
    if not m or m.group(1) == 'VRB': return -1
    return int(m.group(1))

def read_real(out):
    """{station: dict(t universal minutes since 1 Jan 2000, rain (-1, 0, 1), anyp, deg (-1 none))}; the time is reckoned as in the amended seven.py and held to the Z group."""
    data = {}
    for st in STATIONS:
        rec = {}; nbad = nall = nowind = 0
        for f in sorted(glob.glob(H('~/seven/data/raw/') + f'{st}-*.csv')):
            with open(f, newline='', encoding='utf-8', errors='replace') as fh:
                r = csv.reader(fh); head = next(r); assert head[:4] == ['station', 'valid', 'wxcodes', 'metar'], head
                for row in r:
                    if len(row) < 4: continue
                    d = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); day = (d.date() - D0).days
                    if not -1 <= day <= NDAYS: continue
                    tc = day * 1440 + d.hour * 60 + d.minute; wx, metar = row[2], row[3]; nall += 1
                    usable = not (metar in ('', 'M') or 'IEM_DS3505' in metar or '//' in metar.split()); m = S7.ZG.search(metar); t = None
                    for off in (60, 0):
                        cand = tc - off; summer = any(a <= cand < b for a, b in S7.BST)
                        if summer != (off == 60): continue
                        u = S7.D0_DT + datetime.timedelta(minutes=cand)
                        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (u.day, u.hour, u.minute): t = cand; break
                        if t is None: t = cand
                    if t is None: t = tc
                    if usable:
                        u = S7.D0_DT + datetime.timedelta(minutes=t)
                        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (u.day, u.hour, u.minute): usable = False; nbad += 1
                    if usable:
                        _, w1 = S7.classify(wx, S7.RAIN); _, w2 = S7.classify(wx, S7.ANY, True); dg = wind_of(metar); nowind += dg < 0; v = (1 if w1 else 0, 1 if w2 else 0, dg)
                    else: v = (-1, -1, -1)
                    if t in rec:
                        o = rec[t]; rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (max(o[0], v[0]), max(o[1], v[1]), o[2] if o[2] >= 0 else v[2]))
                    else: rec[t] = v
        assert nbad <= nall / 1000, (st, nbad, nall)
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, rain=v[:, 0], anyp=v[:, 1], deg=v[:, 2])
        out(f"   {st}: {len(ts)} reports; usable {int((v[:, 0] >= 0).sum())}; usable with no wind direction (no group, VRB) {int(nowind)}; with direction 000 {int(((v[:, 2] == 0) & (v[:, 0] >= 0)).sum())}")
    return data

def cases(d, kind='rain', dry_hours=6, wind='onset', horizon=24):
    """The onsets of one station that are cases: dict of arrays (t, quarter, deg, wet[k] for k = 1..horizon as a 0/1 matrix). The sheet's rules."""
    ok = d[kind] >= 0; tt = d['t'][ok]; ss = (d[kind][ok] == 1).astype(np.int64); dg = d['deg'][ok]; cw = np.concatenate([[0], np.cumsum(ss)]); idx = np.flatnonzero(ss == 1)
    need = {3: 5, 6: 10, 12: 20}[dry_hours]; i0 = np.searchsorted(tt, tt[idx] - dry_hours * 60, 'left'); on = idx[((idx - i0) >= need) & ((cw[idx] - cw[i0]) == 0)]
    t0 = tt[on]; K = horizon; a = np.searchsorted(tt, t0[:, None] + 60 * np.arange(K)[None, :], 'right'); b = np.searchsorted(tt, t0[:, None] + 60 * (np.arange(K)[None, :] + 1), 'right')
    n = b - a; wet = (cw[b] - cw[a]) > 0; case = (n[:, :24] >= 1).all(axis=1) & (n[:, :24].sum(axis=1) >= 40)
    if K > 24: case &= (n >= 1).all(axis=1)
    if wind == 'onset': wd = dg[on]
    else: wd = np.where(on > 0, dg[np.maximum(on - 1, 0)], -1)          # the last usable report before the onset
    q = np.array([quarter(int(x)) if x >= 0 else 0 for x in wd], dtype=np.int64)
    return dict(t=t0[case], q=q[case], deg=wd[case], wet=wet[case], n_onsets=int(len(on)), n_cases=int(case.sum()))

def select(data, **kw):
    """Cases of every station; used years (>= 30 cases); kept stations (>= 10 used years)."""
    C = {}; used = {}
    for st, d in data.items():
        c = cases(d, **kw); day = np.clip(c['t'] // 1440, 0, NDAYS + 2); c['year'] = YEAR_OF[day]; c['month'] = MONTH_OF[day]; inspan = (c['t'] >= 0) & (c['t'] < NDAYS * 1440)
        for k in ('t', 'q', 'deg', 'wet', 'year', 'month'): c[k] = c[k][inspan]
        used[st] = np.bincount(c['year'], minlength=NY) >= 30; C[st] = c
    kept = [st for st in C if used[st].sum() >= 10]
    return C, used, kept

def table(C, used, kept):
    """A[s, y, m, q, k]: per station, year, month of the year and quarter: k = 0 cases, 1 sum of w24, 2 sum of run, 3 sum of day, 4 cases with all 24 hours wet."""
    A = np.zeros((len(kept), NY, 12, 5, 5))
    for i, st in enumerate(kept):
        c = C[st]; sel = used[st][c['year']]; w = c['wet'][sel][:, :24]; w24 = w.sum(axis=1); run = np.where(w.all(axis=1), 24, np.argmin(w, axis=1)); day = w[:, 23].astype(int); full = (w24 == 24).astype(int)
        for k, val in enumerate((np.ones(len(w24)), w24, run, day, full)): np.add.at(A[i, :, :, :, k], (c['year'][sel], c['month'][sel], c['q'][sel]), val)
    return A

def strat(A, q, W=None):
    """For quarter q against the other three: stratified means of w24, run, day (within station and month of the year, weights n_q n_rest / (n_q + n_rest)); the pooled means; the share of q-cases with all 24 hours wet.
    A: [S, Y, 12, 5, 5]. W: None, or weights [B, Y, 12]. Returns dict of arrays over B (or of floats)."""
    s = A.sum(axis=1)[None] if W is None else np.einsum('bym,symqk->bsmqk', W, A); e = s[:, :, :, q, :]; r = s[:, :, :, [x for x in (1, 2, 3, 4) if x != q], :].sum(axis=3)
    ne, nr = e[..., 0], r[..., 0]; both = (ne > 0) & (nr > 0); wt = np.where(both, ne * nr / np.where(both, ne + nr, 1), 0); tot = wt.sum(axis=(1, 2)); out = {}
    for name, k in (('w', 1), ('run', 2), ('day', 3)):
        me = np.where(both, e[..., k] / np.where(ne > 0, ne, 1), 0); mr = np.where(both, r[..., k] / np.where(nr > 0, nr, 1), 0)
        with np.errstate(divide='ignore', invalid='ignore'): out[name + '_q'] = (wt * me).sum(axis=(1, 2)) / tot; out[name + '_rest'] = (wt * mr).sum(axis=(1, 2)) / tot
        with np.errstate(divide='ignore', invalid='ignore'): out[name + '_q_pooled'] = e[..., k].sum(axis=(1, 2)) / ne.sum(axis=(1, 2)); out[name + '_rest_pooled'] = r[..., k].sum(axis=(1, 2)) / nr.sum(axis=(1, 2))
    with np.errstate(divide='ignore', invalid='ignore'): out['letter'] = e[..., 4].sum(axis=(1, 2)) / ne.sum(axis=(1, 2))
    out['n_q'] = ne.sum(axis=(1, 2)); out['n_rest'] = nr.sum(axis=(1, 2)); out['n_full'] = e[..., 4].sum(axis=(1, 2))
    return out if W is not None else {k: float(v[0]) for k, v in out.items()}

def weights(seed=SEED, nboot=None):
    rng = np.random.default_rng(seed); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float).reshape(-1, NY, 12)
def r95(x): x = np.asarray(x, float); x = x[np.isfinite(x)]; return (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))) if len(x) else (float('nan'), float('nan'))

def measures(A, W):
    """The figures of the lines, with ranges: D, Q, the run and day differences for the east; D_q for the four quarters."""
    f = strat(A, EAST); b = strat(A, EAST, W); M = dict(n_east=f['n_q'], n_rest=f['n_rest'], n_full=f['n_full'], letter=f['letter'], W_east=f['w_q'], W_rest=f['w_rest'], D=f['w_q'] - f['w_rest'], D_range=r95(b['w_q'] - b['w_rest']), Q=f['w_q'] / f['w_rest'], Q_range=r95(b['w_q'] / b['w_rest']),
                                            W_east_pooled=f['w_q_pooled'], W_rest_pooled=f['w_rest_pooled'], Run_east=f['run_q'], Run_rest=f['run_rest'], Run_D=f['run_q'] - f['run_rest'], Run_range=r95(b['run_q'] - b['run_rest']),
                                            Day_east=f['day_q'], Day_rest=f['day_rest'], Day_D=f['day_q'] - f['day_rest'], Day_range=r95(b['day_q'] - b['day_rest']))
    M['Dq'] = {}; bq = {}
    for q in (1, 2, 3, 4):
        fq = strat(A, q); bb = strat(A, q, W); bq[q] = bb['w_q'] - bb['w_rest']; M['Dq'][QN[q]] = dict(D=fq['w_q'] - fq['w_rest'], range=r95(bq[q]), n=fq['n_q'], mean=fq['w_q_pooled'])
    M['east_top_share'] = float((np.argmax(np.array([bq[q] for q in (1, 2, 3, 4)]), axis=0) == 1).mean())
    return M

def score(data, out, W=None, lines=True, beside=True):
    W = weights() if W is None else W; C, used, kept = select(data); J = {}
    out(f"   kept stations ({len(kept)} of {len(data)}): " + ', '.join(f"{st} ({int(used[st].sum())} years, {int(sum(used[st][C[st]['year']]))} cases)" for st in kept) + ('; not kept: ' + ', '.join(st for st in data if st not in kept) if len(kept) < len(data) else ''))
    J['kept'] = {st: int(used[st].sum()) for st in kept}
    if len(kept) < 4: out('   fewer than four stations kept: by the sheet there is no study'); return J
    A = table(C, used, kept); M = measures(A, W); J.update(M); ncase = int(A[..., 0].sum()); nq = [int(A[:, :, :, q, 0].sum()) for q in range(5)]
    out(f"   cases: {ncase}; by the onset's quarter: north {nq[1]}, east {nq[2]}, south {nq[3]}, west {nq[4]}, none {nq[0]}"); J['ncase'] = ncase; J['by_quarter'] = dict(zip(QN, nq))
    out(f"   to the letter: east cases with 24 wet hours in a row: {int(M['n_full'])} of {int(M['n_east'])} ({M['letter']:.4f})")
    out(f"   wet hours of the next 24, within airfield and month: east {M['W_east']:.2f}, the rest {M['W_rest']:.2f}; D = {M['D']:+.2f} (range {M['D_range'][0]:+.2f} to {M['D_range'][1]:+.2f}); Q = {M['Q']:.3f} ({M['Q_range'][0]:.3f} to {M['Q_range'][1]:.3f}); pooled, not told: east {M['W_east_pooled']:.2f}, rest {M['W_rest_pooled']:.2f}")
    out(f"   the first run of wet hours: east {M['Run_east']:.2f}, the rest {M['Run_rest']:.2f}; difference {M['Run_D']:+.2f} ({M['Run_range'][0]:+.2f} to {M['Run_range'][1]:+.2f})")
    out(f"   hour 24 wet: east {M['Day_east']:.3f}, the rest {M['Day_rest']:.3f}; difference {M['Day_D']:+.3f} ({M['Day_range'][0]:+.3f} to {M['Day_range'][1]:+.3f})")
    out('   each quarter against the other three (D_q, range, cases, pooled mean of w24): ' + '; '.join(f"{q} {v['D']:+.2f} ({v['range'][0]:+.2f} to {v['range'][1]:+.2f}), {int(v['n'])}, {v['mean']:.2f}" for q, v in M['Dq'].items()) + f"; the east's is the largest in {M['east_top_share']:.3f} of the redrawings")
    if lines:
        out('   THE LINES:'); J['lines'] = {}
        def line(k, ok, what): out(f"     {k}: {'HELD' if ok else 'FAILED'}. {what}"); J['lines'][k] = bool(ok)
        line('E1', M['letter'] < 0.01, f"the share is {M['letter']:.4f} ({int(M['n_full'])} of {int(M['n_east'])}) (the line: below 0.01)")
        line('E2', M['D'] > 0 and M['D_range'][0] > 0, f"D = {M['D']:+.2f}, range from {M['D_range'][0]:+.2f} (the line: above nought, range clear)")
        line('E3', M['Q'] >= 1.25, f"Q = {M['Q']:.3f} (the line: at least 1.25)")
        line('E4', M['Run_D'] > 0 and M['Run_range'][0] > 0, f"the run's difference = {M['Run_D']:+.2f}, range from {M['Run_range'][0]:+.2f} (the line: above nought, range clear)")
        line('E5', M['Day_D'] > 0 and M['Day_range'][0] > 0, f"the difference a day later = {M['Day_D']:+.3f}, range from {M['Day_range'][0]:+.3f} (the line: above nought, range clear)")
        top = max(M['Dq'], key=lambda q: M['Dq'][q]['D']); line('E6', top == 'east', f"the quarter with the largest D_q is the {top} (the line: the east)")
    if beside:
        out('   PRINTED BESIDE (these score nothing):'); J['beside'] = {}
        for lab, kw in (('the wind of the last usable report before the onset', dict(wind='before')), ('a dry stretch of 3 hours before an onset', dict(dry_hours=3)), ('a dry stretch of 12 hours', dict(dry_hours=12)), ('every kind of falling precipitation', dict(kind='anyp'))):
            C2, u2, k2 = select(data, **kw); M2 = measures(table(C2, u2, k2), W); out(f"     {lab}: east cases {int(M2['n_east'])}; D = {M2['D']:+.2f} ({M2['D_range'][0]:+.2f} to {M2['D_range'][1]:+.2f}); Q = {M2['Q']:.3f}; run {M2['Run_D']:+.2f}; a day later {M2['Day_D']:+.3f}; largest D_q: {max(M2['Dq'], key=lambda q: M2['Dq'][q]['D'])}"); J['beside'][lab] = M2
        C3, u3, k3 = select(data, horizon=36); cur = {}
        for lab, sel in (('east', lambda q: q == EAST), ('rest', lambda q: (q > 0) & (q != EAST))):
            tot = np.zeros(36); n = 0
            for st in k3:
                c = C3[st]; m = sel(c['q']) & u3[st][c['year']]; tot += c['wet'][m].sum(axis=0); n += int(m.sum())
            cur[lab] = (tot / n).tolist(); cur[lab + '_n'] = n
        out('     the curve, hour by hour to 36 (the share of cases whose hour k is wet): east ' + ' '.join(f'{x:.2f}' for x in cur['east']) + f" ({cur['east_n']} cases)"); out('       the rest ' + ' '.join(f'{x:.2f}' for x in cur['rest']) + f" ({cur['rest_n']} cases)"); J['beside']['curve'] = cur
        pts = {}
        for st in kept:
            c = C[st]; m = used[st][c['year']] & (c['deg'] > 0); p8 = (((c['deg'][m] % 360) + 22.5) // 45).astype(int) % 8; w24 = c['wet'][m][:, :24].sum(axis=1)
            for k in range(8): a_, b_ = pts.get(k, (0, 0.0)); pts[k] = (a_ + int((p8 == k).sum()), b_ + float(w24[p8 == k].sum()))
        out('     the eight points (cases, pooled mean of w24): ' + '; '.join(f"{nm} {pts[k][0]} {pts[k][1] / max(pts[k][0], 1):.2f}" for k, nm in enumerate(('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW')))); J['beside']['points'] = {nm: (pts[k][0], pts[k][1] / max(pts[k][0], 1)) for k, nm in enumerate(('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'))}
        for lab, months in (('April to September', list(range(3, 9))), ('October to March', [0, 1, 2, 9, 10, 11])):
            Am = np.zeros_like(A); Am[:, :, months] = A[:, :, months]; Mm = measures(Am, W); out(f"     {lab}: east cases {int(Mm['n_east'])}; D = {Mm['D']:+.2f} ({Mm['D_range'][0]:+.2f} to {Mm['D_range'][1]:+.2f}); Q = {Mm['Q']:.3f}"); J['beside'][lab] = Mm
        for i, st in enumerate(kept):
            Ms = measures(A[i:i + 1], W); out(f"     {st}: east cases {int(Ms['n_east'])} of {int(Ms['n_east'] + Ms['n_rest'])} ({Ms['n_east'] / (Ms['n_east'] + Ms['n_rest']):.3f}); D = {Ms['D']:+.2f} ({Ms['D_range'][0]:+.2f} to {Ms['D_range'][1]:+.2f})"); J['beside'][st] = Ms
    return J

# ---------- made-up worlds: rain in spells, chance drawn spell by spell ----------
T_ALL = np.sort(np.concatenate([np.arange(NDAYS * 24) * 60 + 20, np.arange(NDAYS * 24) * 60 + 50]))
def wet_from_spells(starts, lengths):
    diff = np.zeros(len(T_ALL) + 1); ia = np.searchsorted(T_ALL, starts, 'left'); ie = np.searchsorted(T_ALL, starts + lengths, 'left'); np.add.at(diff, ia, 1); np.add.at(diff, ie, -1); return (np.cumsum(diff[:-1]) > 0).astype(np.int64)
def wind_runs(rng, block=720, probs=(0.20, 0.15, 0.30, 0.35), n=None):
    """A quarter for every block of minutes (north, east, south, west with these chances); returns the degrees at every report time."""
    nb = NDAYS * 1440 // block + 2; q = rng.choice(4, size=nb, p=probs); deg = np.array([360, 90, 180, 270])[q]; return deg[T_ALL // block], q
def world(kind, seed, nst=6):
    rng = np.random.default_rng(seed); data = {}; rate = 0.6          # spells a day
    if kind == 'V4':
        state = np.zeros(NDAYS, int); x = rng.random(NDAYS); cur = 0
        for d in range(NDAYS):
            if x[d] < 0.2: cur = 1 - cur
            state[d] = cur
        und = np.flatnonzero(state == 1); nsp = rng.poisson(2 * rate, len(und)); st0 = np.repeat(und, nsp) * 1440 + rng.random(nsp.sum()) * 1440; ln0 = rng.exponential(180, nsp.sum())
        chg = np.concatenate([[0], np.cumsum(np.diff(state) != 0)]); qrun = rng.choice(4, size=chg.max() + 1, p=(0.20, 0.15, 0.30, 0.35)); deg_all = np.array([360, 90, 180, 270])[qrun[chg[np.clip(T_ALL // 1440, 0, NDAYS - 1)]]]
    for i in range(nst):
        if kind == 'V4': s = wet_from_spells(st0 + 60 * i, ln0); deg = deg_all
        else:
            wetter = kind == 'V2' and i < 2; probs = (0.14, 0.45, 0.20, 0.21) if wetter else (0.20, 0.15, 0.30, 0.35); deg, _ = wind_runs(rng, probs=probs)
            if kind == 'V2':          # winter: more east wind as well as longer spells
                mon = MONTH_OF[np.clip(T_ALL // 1440, 0, NDAYS - 1)]; winter = (mon <= 2) | (mon >= 9); flip = winter & (rng.random(len(T_ALL) // 24 + 1)[T_ALL // 720 % (len(T_ALL) // 24 + 1)] < 0.25); deg = np.where(flip, 90, deg)
            nsp = rng.poisson(rate * NDAYS); st = np.sort(rng.random(nsp) * NDAYS * 1440); mean = np.full(nsp, 180.0)
            if kind == 'V2':
                mon_s = MONTH_OF[np.clip((st // 1440).astype(int), 0, NDAYS - 1)]; mean = np.where((mon_s <= 2) | (mon_s >= 9), 270.0, 180.0) * (1.6 if wetter else 1.0)
            if kind == 'V3':
                dstart = deg[np.clip(np.searchsorted(T_ALL, st, 'left'), 0, len(T_ALL) - 1)]; mean = np.where(dstart == 90, 360.0, 180.0)
            s = wet_from_spells(st, rng.exponential(mean))
        data[STATIONS[i]] = dict(t=T_ALL.copy(), rain=s, anyp=s.copy(), deg=deg.astype(np.int64))
    return data
def world_v5():
    days = np.arange(0, NDAYS, 2); st = days * 1440 + 9 * 60 + 20; s = wet_from_spells(st.astype(float), np.full(len(st), 181.0)); dom = np.array([(D0 + datetime.timedelta(days=int(d))).day for d in range(NDAYS)]); deg = np.where(dom[np.clip(T_ALL // 1440, 0, NDAYS - 1)] % 2 == 1, 90, 270)
    return {STATIONS[i]: dict(t=T_ALL.copy(), rain=s.copy(), anyp=s.copy(), deg=deg.astype(np.int64)) for i in range(6)}, days, dom

def worlds(out, n=200):
    res = {}; ok_all = True; Wc = weights(nboot=400)
    def verdict(name, ok, what):
        nonlocal ok_all; ok_all &= bool(ok); out(f"   >>> {name}: {'PASS' if ok else 'FAIL'}. {what}"); res[name] = dict(ok=bool(ok), what=what)
    lo, hi = int(round(0.90 * n)), int(round(0.99 * n))
    def quick(d): C, u, k = select(d); return measures(table(C, u, k), Wc)
    for kind, title in (('V1', 'nothing there: spells at random, the wind in runs of half a day and nothing to do with the rain'), ('V4', 'weather in runs of days, the wind changing with the runs, spells crossing the stations an hour apart; nothing between wind and rain')):
        out(f'{kind}, {title} ({n} worlds)'); h = dict(D=0, Run=0, Day=0)
        for k in range(n):
            M = quick(world(kind, 1000 * (1 if kind == 'V1' else 4) + k)); h['D'] += M['D_range'][0] <= 0 <= M['D_range'][1]; h['Run'] += M['Run_range'][0] <= 0 <= M['Run_range'][1]; h['Day'] += M['Day_range'][0] <= 0 <= M['Day_range'][1]
        verdict(kind, all(lo <= v <= hi for v in h.values()), f"the range holds nought in {h['D']} (D), {h['Run']} (run), {h['Day']} (a day later) of {n} (pass: {lo} to {hi} each)"); out()
    out(f'V2, a confound: two wetter stations with three times the east wind, and winter with longer spells and more east wind ({n} worlds)'); h = 0; pooled = []
    for k in range(n):
        M = quick(world('V2', 2000 + k)); h += M['D_range'][0] <= 0 <= M['D_range'][1]; pooled.append(M['W_east_pooled'] - M['W_rest_pooled'])
    verdict('V2', lo <= h <= hi and np.mean(pooled) > 0.3, f"the pooled difference of w24 is {np.mean(pooled):+.2f} hours on average (pass: above 0.3); the stratified D's range holds nought in {h} of {n} (pass: {lo} to {hi})"); out()
    out('V3, an effect of known size: spells that begin with the wind in the east are twice as long'); tot = None
    for k in range(77):
        C, u, kp = select(world('V3', 3000 + k)); A = table(C, u, kp).sum(axis=1, keepdims=True); tot = A if tot is None else tot + A
    f = strat(tot, EAST); tD, tQ, tR = f['w_q'] - f['w_rest'], f['w_q'] / f['w_rest'], f['run_q'] - f['run_rest']; out(f"   the truth from 2,002 years: D = {tD:+.3f}, Q = {tQ:.3f}, the run's difference = {tR:+.3f}")
    h = dict(D=0, Q=0, Run=0, clear=0)
    for k in range(n):
        M = quick(world('V3', 3500 + k)); h['D'] += M['D_range'][0] <= tD <= M['D_range'][1]; h['Q'] += M['Q_range'][0] <= tQ <= M['Q_range'][1]; h['Run'] += M['Run_range'][0] <= tR <= M['Run_range'][1]; h['clear'] += M['D_range'][0] > 0
    verdict('V3', all(lo <= h[k] <= hi for k in ('D', 'Q', 'Run')) and h['clear'] >= int(round(0.95 * n)), f"the ranges hold the truth in {h['D']} (D), {h['Q']} (Q), {h['Run']} (run) of {n} (pass: {lo} to {hi}); D's range is clear of nought in {h['clear']} (pass: at least {int(round(0.95 * n))})"); out()
    out('V5, the definitions: one spell of three hours every second day from 09:20, the wind in the east on odd days of the month'); d5, days, dom = world_v5(); C, u, kp = select(d5); c = C[STATIONS[0]]; w = c['wet'][:, :24]
    exp_n = int(((days * 1440 + 560 + 24 * 60) < NDAYS * 1440).sum()); east_share = float((c['q'] == EAST).mean()); want = float((dom[(c['t'] // 1440)] % 2 == 1).mean())
    verdict('V5', c['n_onsets'] in (len(days), len(days) - 1) and abs(len(c['t']) - exp_n) <= 1 and (w.sum(axis=1) == 3).all() and (w[:, :3].all(axis=1)).all() and not w[:, 23].any() and abs(east_share - want) < 1e-12 and (c['t'] % 1440 == 560).all(),
            f"spells {len(days)}, onsets {c['n_onsets']}, cases {len(c['t'])}; w24 is 3 for all: {(w.sum(axis=1) == 3).all()}; the first three hours wet for all: {w[:, :3].all(axis=1).all()}; hour 24 dry for all: {not w[:, 23].any()}; every onset at 09:20: {(c['t'] % 1440 == 560).all()}; the share of east cases {east_share:.4f} (the share of odd days among them {want:.4f})")
    out(); out('ALL WORLDS PASS' if ok_all else 'A WORLD FAILED: the program or the sheet is to be mended and all run again before the seal'); res['all'] = bool(ok_all); return res

if __name__ == '__main__':
    mode = sys.argv[1]; lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'worlds':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 200; out(f"The scoring program on the sheet's made-up worlds ({n} of each)."); res = worlds(out, n); tag = '' if n == 200 else f'-{n}'
        json.dump(res, open(B + f'out/worlds{tag}.json', 'w'), indent=1, default=float); open(B + f'out/worlds{tag}.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'real':
        sealed = open(B + 'SEALED-AT').read().strip(); out(f'The sheet and this program were fingerprinted at {sealed}. The reports, scored.'); data = read_real(out)
        res = score(data, out); json.dump(res, open(B + 'out/real.json', 'w'), indent=1, default=float); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n')
