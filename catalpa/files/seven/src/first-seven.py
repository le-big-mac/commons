# seven.py: "Rain before seven, fine by eleven", scored as the sheet says (sheet/expectations-seven.md).
#   seven.py dry            the scoring run on made-up reports (the sheet's worlds with nothing there), printed to out/dry.out
#   seven.py real           the scoring run on the fetched reports (data/raw/STATION-YEAR.csv), printed to out/real.out
# Every rule here is the sheet's; where the sheet is silent the program stops rather than choose.
import os, sys, csv, glob, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/seven/')
STATIONS = ['EGLL', 'EGKK', 'EGSS', 'EGBB', 'EGNX', 'EGCC', 'EGGP', 'EGNM', 'EGNT', 'EGGD', 'EGTE', 'EGSH', 'EGHI']
Y0, Y1 = 2000, 2025; D0 = datetime.date(Y0, 1, 1); NDAYS = (datetime.date(Y1, 12, 31) - D0).days + 1; SEED = 20261213; NBOOT = 2000
RAIN = ('RA', 'DZ'); ANY = ('RA', 'DZ', 'SN', 'SG', 'PL', 'GR', 'GS', 'IC', 'UP')

def clock_change_days():
    """The last Sundays of March and October: the days on which the clocks change in Britain (the rule since 1996 and before, for these years)."""
    out = set()
    for y in range(Y0, Y1 + 1):
        for m in (3, 10):
            d = datetime.date(y, m, 31)
            while d.weekday() != 6: d -= datetime.timedelta(days=1)
            out.add((d - D0).days)
    return out

def status(wx, metar, kinds):
    """-1 unusable, 0 dry, 1 wet."""
    if 'IEM_DS3505' in metar: return -1
    if '//' in metar.split(): return -1
    if wx in ('', 'M'): return 0
    for g in wx.split():
        if g.startswith('VC'): continue
        if any(k in g for k in kinds): return 1
    return 0

def read_real():
    """Returns {station: (t, s_rain, s_any)}: t in minutes since local midnight of 1 January 2000 (civil time as the archive gives it), the two statuses."""
    out = {}
    for st in STATIONS:
        ts, a, b = [], [], []
        files = sorted(glob.glob(B + f'data/raw/{st}-*.csv'))
        assert len(files) == Y1 - Y0 + 1, (st, len(files))
        for f in files:
            with open(f, newline='', encoding='utf-8', errors='replace') as fh:
                r = csv.reader(fh); head = next(r); assert head[:4] == ['station', 'valid', 'wxcodes', 'metar'], head
                for row in r:
                    if len(row) < 4: continue
                    d = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); day = (d.date() - D0).days
                    if not 0 <= day < NDAYS: continue
                    ts.append(day * 1440 + d.hour * 60 + d.minute); a.append(status(row[2], row[3], RAIN)); b.append(status(row[2], row[3], ANY))
        o = np.argsort(np.array(ts), kind='stable'); out[st] = (np.array(ts)[o], np.array(a)[o], np.array(b)[o])
    return out

def cases(t, s, h, skip):
    """For clock hour h: per day, (is a case, rain before, fine after). Windows: before = [h*60 - 60, h*60), after = [h*60 + 210, h*60 + 270), minutes from the day's midnight."""
    ok = s >= 0; tt = t[ok]; ss = s[ok]; cw = np.concatenate([[0], np.cumsum(ss)]); days = np.arange(NDAYS)
    def win(lo, hi):
        i = np.searchsorted(tt, days * 1440 + lo, 'left'); j = np.searchsorted(tt, days * 1440 + hi, 'left'); return j - i, cw[j] - cw[i]
    nb, wb = win(h * 60 - 60, h * 60); na, wa = win(h * 60 + 210, h * 60 + 270)
    case = (nb >= 2) & (na >= 2)
    for d in skip:
        case[d] = False
        if h * 60 + 270 > 1440 and d - 1 >= 0: case[d - 1] = False          # an after window that reaches into a day of changed clocks
    return case, wb > 0, wa == 0

def tables(data, which, skip):
    """T[st][h] = (case, rain, fine) boolean arrays over days, for the kept stations; kept = at least 3,000 cases for seven."""
    T = {}; dropped = {}
    for st, (t, a, b) in data.items():
        s = a if which == 'rain' else b; c7 = cases(t, s, 7, skip)
        if int(c7[0].sum()) < 3000: dropped[st] = int(c7[0].sum()); continue
        T[st] = {h: cases(t, s, h, skip) for h in range(24)}
    return T, dropped

def counts(T, h, sel=None, stations=None):
    """Per calendar day: n cases with rain, of them fine; n cases without rain, of them fine. sel: a boolean over days (a half-year), or None."""
    R = np.zeros(NDAYS); RF = np.zeros(NDAYS); N = np.zeros(NDAYS); NF = np.zeros(NDAYS)
    for st in (stations or T):
        c, r, f = T[st][h]
        if sel is not None: c = c & sel
        R += c & r; RF += c & r & f; N += c & ~r; NF += c & ~r & f
    return R, RF, N, NF

def shares(R, RF, N, NF, w=None):
    if w is None: w = np.ones(len(R))
    r, rf, n, nf = (w * R).sum(), (w * RF).sum(), (w * N).sum(), (w * NF).sum()
    p = rf / r if r else np.nan; q = nf / n if n else np.nan; b = (rf + nf) / (r + n) if r + n else np.nan
    return p, q, b, r, n

def month_of_day():
    return np.array([(D0 + datetime.timedelta(days=int(d))).month for d in range(NDAYS)])

def score(data, out, label):
    skip = clock_change_days(); J = {}; rng = np.random.default_rng(SEED); W = rng.multinomial(NDAYS, np.full(NDAYS, 1.0 / NDAYS), size=NBOOT).astype(float)
    def rng95(x): x = np.asarray(x); x = x[~np.isnan(x)]; return (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))) if len(x) else (np.nan, np.nan)
    for which in ('rain', 'any'):
        T, dropped = tables(data, which, skip); out(f"== {label}; reckoning: {'rain and drizzle' if which == 'rain' else 'every kind of precipitation'} ==")
        out(f"   stations kept: {' '.join(T)}" + (f"; dropped (cases for seven): {dropped}" if dropped else ''))
        if not T: out('   no station kept'); continue
        C = {h: counts(T, h) for h in range(24)}; P = {h: shares(*C[h]) for h in range(24)}
        boot = {h: np.array([shares(*C[h], w=w)[:3] for w in W]) for h in range(24)}
        p7, q7, b7, r7, n7 = P[7]; lo, hi = rng95(boot[7][:, 0])
        out(f"   cases for seven: {int(r7 + n7)}, with rain before seven {int(r7)} ({r7 / (r7 + n7):.3f})")
        out(f"   p7 = {p7:.3f} (range {lo:.3f} to {hi:.3f}); q7 = {q7:.3f} (range {rng95(boot[7][:, 1])[0]:.3f} to {rng95(boot[7][:, 1])[1]:.3f}); b7 = {b7:.3f} (range {rng95(boot[7][:, 2])[0]:.3f} to {rng95(boot[7][:, 2])[1]:.3f})")
        ratio = (1 - p7) / (1 - q7); rb = (1 - boot[7][:, 0]) / (1 - boot[7][:, 1]); rlo, rhi = rng95(rb)
        out(f"   a wet eleven after rain before seven against one without it: {ratio:.2f} times as likely (range {rlo:.2f} to {rhi:.2f})")
        out("   hour by hour: h | cases | with rain before h | p_h (range) | q_h | b_h")
        for h in range(24):
            l, u = rng95(boot[h][:, 0]); out(f"     {h:2d} | {int(P[h][3] + P[h][4]):7d} | {int(P[h][3]):6d} | {P[h][0]:.3f} ({l:.3f} to {u:.3f}) | {P[h][1]:.3f} | {P[h][2]:.3f}")
        others = np.array([P[h][0] for h in range(24) if h != 7]); ob = np.array([[boot[h][k, 0] for h in range(24) if h != 7] for k in range(NBOOT)]); diff = p7 - others.mean(); db = boot[7][:, 0] - np.nanmean(ob, axis=1); dlo, dhi = rng95(db)
        best = max(range(24), key=lambda h: P[h][0]); out(f"   p7 less the mean of the 23 other hours: {diff:+.3f} (range {dlo:+.3f} to {dhi:+.3f}); the hour with the largest p_h: {best} ({P[best][0]:.3f}); with the smallest: {min(range(24), key=lambda h: P[h][0])}")
        mon = month_of_day(); summer = (mon >= 4) & (mon <= 9); Cs, Cw = counts(T, 7, summer), counts(T, 7, ~summer); ps, pw = shares(*Cs)[0], shares(*Cw)[0]; sb = np.array([shares(*Cs, w=w)[0] - shares(*Cw, w=w)[0] for w in W]); slo, shi = rng95(sb)
        out(f"   by half-years: April to September p7 = {ps:.3f} ({int(shares(*Cs)[3])} cases with rain); October to March {pw:.3f} ({int(shares(*Cw)[3])}); the difference {ps - pw:+.3f} (range {slo:+.3f} to {shi:+.3f})")
        per = {st: shares(*counts(T, 7, stations=[st])) for st in T}
        out("   station by station (p7, cases with rain before seven, b7): " + '; '.join(f"{st} {per[st][0]:.3f} ({int(per[st][3])}, {per[st][2]:.3f})" for st in T))
        J[which] = dict(kept=list(T), dropped=dropped, p7=p7, p7_range=(lo, hi), q7=q7, b7=b7, ratio=ratio, ratio_range=(rlo, rhi), p={h: P[h][0] for h in range(24)}, q={h: P[h][1] for h in range(24)}, b={h: P[h][2] for h in range(24)}, n_rain={h: P[h][3] for h in range(24)}, n_cases={h: P[h][3] + P[h][4] for h in range(24)},
                        p_range={h: rng95(boot[h][:, 0]) for h in range(24)}, diff=diff, diff_range=(dlo, dhi), best=best, summer=ps, winter=pw, half_diff=ps - pw, half_range=(slo, shi), stations={st: (per[st][0], per[st][3], per[st][2]) for st in T})
        if which == 'rain':
            out("   THE LINES:")
            def line(k, ok, what): out(f"     {k}: {'HELD' if ok else 'FAILED'}. {what}"); J.setdefault('lines', {})[k] = bool(ok)
            line('S1', p7 > 0.5 and lo > 0.5, f"p7 = {p7:.3f}, range from {lo:.3f} (the line: both above 0.50)")
            line('S2', 0.60 <= p7 <= 0.80, f"p7 = {p7:.3f} (the line: 0.60 to 0.80)")
            line('S3', diff < 0, f"p7 less the mean of the others = {diff:+.3f} (the line: below nought); range {dlo:+.3f} to {dhi:+.3f}")
            line('S4', 13 <= best <= 19, f"the best hour is {best} (the line: 13 to 19)")
            line('S5', b7 >= 0.88, f"b7 = {b7:.3f} (the line: at least 0.88)")
            line('S6', ratio >= 3 and rlo > 2, f"the ratio = {ratio:.2f}, range from {rlo:.2f} (the line: at least 3, and the range above 2)")
            line('S7', ps > pw and slo > 0, f"April to September less October to March = {ps - pw:+.3f}, range {slo:+.3f} to {shi:+.3f} (the line: above nought, range clear of nought)")
            line('S8', all(per[st][0] > 0.5 for st in T), "the lowest station's p7 = " + f"{min(per[st][0] for st in T):.3f} (the line: every kept station above 0.50)")
    return J

# ---------- made-up reports ----------
def made_up(kind, seed, nst=4):
    """Reports at :20 and :50 of every hour for the whole span at nst stations. kind: 'independent' (wet by the clock hour alone), 'spell2', 'spell24' (rain spells of fixed length begun at random),
    'night' (as independent, but the first station's reports from 00:00 to 08:59 unusable)."""
    rng = np.random.default_rng(seed); t = np.sort(np.concatenate([np.arange(NDAYS * 24) * 60 + 20, np.arange(NDAYS * 24) * 60 + 50])); hour = (t % 1440) // 60; data = {}
    share = 0.07 + 0.05 * np.sin((np.arange(24) - 9) / 24 * 2 * np.pi)          # wetter after noon, drier before dawn: made up
    for i in range(nst):
        if kind in ('independent', 'night'): s = (rng.random(len(t)) < share[hour]).astype(int)
        else:
            L = 120 if kind == 'spell2' else 1440; starts = np.sort(rng.random(int(NDAYS * 1440 * 0.08 / L)) * NDAYS * 1440); k = np.searchsorted(starts, t, 'right') - 1; s = ((k >= 0) & (t - starts[np.clip(k, 0, None)] < L)).astype(int)
        if kind == 'night' and i == 0: s = np.where(hour < 9, -1, s)
        data[STATIONS[i]] = (t, s, s.copy())
    return data, share

if __name__ == '__main__':
    mode = sys.argv[1]; lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    if mode == 'dry':
        out('The scoring program tried on made-up reports: worlds with nothing there, and worlds whose answer can be worked out by hand.'); res = {}
        for kind, expect in (('independent', 'p_h = b_h whatever went before; the ratio 1; the difference of seven from the other hours is only the made-up daily round of rain (0.07 + 0.05 sin)'),
                             ('spell2', 'spells of 2 hours: a spell that is wet in the hour before h has ended by h + 2, so p_h is near 1 less the chance of a new spell (0.08 of the time is wet)'),
                             ('spell24', 'spells of 24 hours: a spell wet in the hour before h began between h - 25 and h; it still rains at h + 3.5 if it began after h - 20.5: 20.5 in 25, so p_h is near 0.18 (a little less: the after window has two reports)'),
                             ('night', 'as the first world, with the first station blind from midnight to nine: it must drop out by the rule of 3,000 cases, and the pooled shares must be those of the other three')):
            out(); out(f'--- {kind}: {expect}'); data, share = made_up(kind, 5 + len(kind)); res[kind] = score(data, out, kind)
        json.dump(res, open(B + 'out/dry.json', 'w'), indent=1, default=float); open(B + 'out/dry.out', 'w').write('\n'.join(lines) + '\n')
    elif mode == 'real':
        sealed = open(B + 'SEALED-AT').read().strip(); out(f'The sheet was sealed at {sealed}. The fetched reports, scored.'); data = read_real()
        for st, (t, a, b) in data.items(): out(f"   {st}: {len(t)} reports in span, usable {int((a >= 0).sum())} ({(a >= 0).mean():.3f}), wet {int((a == 1).sum())} ({(a == 1).sum() / max(1, (a >= 0).sum()):.3f} of the usable), wet by any kind {int((b == 1).sum())}")
        res = score(data, out, 'the fetched reports'); json.dump(res, open(B + 'out/real.json', 'w'), indent=1, default=float); open(B + 'out/real.out', 'w').write('\n'.join(lines) + '\n')
