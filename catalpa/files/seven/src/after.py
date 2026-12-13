# after.py: looks made AFTER the sheet was scored (13 December 2026, from 17:25 UTC), each because the checker's reading (check-self-49)
# named it; every figure here is made again by this program from the raw reports and is told on the page as looked at afterwards.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after.py > ../out/after.out
import os, sys, csv, glob, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/seven/'); sys.path.insert(0, B + 'src')
import seven as S
lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}
data = S.read_real(lambda s='': None); W = S.weights(); T, used, rtc, kept, rnd = S.select(data)
NAME = {'EGLL': 'Heathrow', 'EGKK': 'Gatwick', 'EGSS': 'Stansted', 'EGBB': 'Birmingham', 'EGNX': 'East Midlands', 'EGCC': 'Manchester', 'EGGP': 'Liverpool', 'EGNM': 'Leeds Bradford', 'EGNT': 'Newcastle', 'EGGD': 'Bristol', 'EGTE': 'Exeter', 'EGSH': 'Norwich', 'EGHI': 'Southampton'}
# (1) station by station with ranges
out('(1) Airfield by airfield: p7 with its own range (2,000 redrawings of months), r7, rainy mornings, b7'); J['stations'] = {}
for st in kept:
    c = S.counts(T, 7, [st], used); f = S.figures(c); b = S.figures(c, W); J['stations'][st] = dict(p=f[0], p_range=S.r95(b[0]), r=f[3], r_range=S.r95(b[3]), b=f[2], nrain=int(c[0].sum()))
    out(f"    {NAME[st]:15s} p7 {f[0]:.3f} ({S.r95(b[0])[0]:.3f} to {S.r95(b[0])[1]:.3f}); r7 {f[3]:.2f} ({S.r95(b[3])[0]:.2f} to {S.r95(b[3])[1]:.2f}); rainy mornings {int(c[0].sum())}; b7 {f[2]:.3f}")
# (2) the plain share hour by hour on the round-the-clock set
out(); out('(2) The plain share by hour, on the round-the-clock station-years'); BP = np.zeros((24, W.shape[0])); P = np.zeros(24); Q = np.zeros(24); Bb = np.zeros(24)
for h in range(24):
    c = S.counts(T, h, rnd, rtc); f = S.figures(c); b = S.figures(c, W); P[h], Q[h], Bb[h] = f[0], f[1], f[2]; BP[h] = b[0]
oth = [h for h in range(24) if h != 7]; d = P[7] - P[oth].mean(); db = BP[7] - BP[oth].mean(axis=0); top = float((BP.argmax(axis=0) == 7).mean())
out(f"    p7 {P[7]:.3f}; the mean of the other 23 {P[oth].mean():.3f}; the difference {d:+.3f} (range {S.r95(db)[0]:+.3f} to {S.r95(db)[1]:+.3f}); seven is the highest hour in {top:.3f} of the redrawings")
out(f"    the ordinary share b_h runs from {Bb.min():.3f} to {Bb.max():.3f} (spread {Bb.max() - Bb.min():.3f}); p_h from {P.min():.3f} (hour {int(P.argmin())}) to {P.max():.3f} (hour {int(P.argmax())}) (spread {P.max() - P.min():.3f})")
out(f"    still raining, 1 - p_h: least at hour {int((1 - P).argmin())} ({(1 - P).min():.3f}); rain arriving, 1 - q_h: least at hour {int((1 - Q).argmin())} ({(1 - Q).min():.3f}); the rank of r at seven among the 24, from the lowest: see real.out")
J['plain'] = dict(p7=float(P[7]), others=float(P[oth].mean()), diff=float(d), diff_range=S.r95(db), top=top, b_min=float(Bb.min()), b_max=float(Bb.max()), p_min=float(P.min()), p_min_h=int(P.argmin()), p_max=float(P.max()), p_max_h=int(P.argmax()), still_min_h=int((1 - P).argmin()), arrive_min_h=int((1 - Q).argmin()), still7=float(1 - P[7]), arrive7=float(1 - Q[7]))
# (3) the same contrast in made-up worlds with nothing there but the real daily round: every real report kept at its time and usability, made wet by chance with its station's real share for that clock hour and month
out(); out('(3) The contrast of (2) with nothing there: the real reports at their real times, each made wet by chance with the share of wet reports of its station, clock hour and month of the year (20 worlds)')
dn = []
for k in range(20):
    rng = np.random.default_rng(700 + k); fake = {}
    for st in rnd:
        dd = data[st]; t = S.civil(dd['t']); us = dd['rain'] >= 0; hr = (t % 1440) // 60; mo = S.MONTH[np.clip(t // 1440, 0, S.NDAYS - 1)]; cell = hr * 12 + mo
        nw = np.bincount(cell[us], weights=(dd['rain'][us] == 1), minlength=288); nn = np.bincount(cell[us], minlength=288); share = np.where(nn > 0, nw / np.maximum(nn, 1), 0)
        s = np.where(us, (rng.random(len(t)) < share[cell]).astype(int), -1); fake[st] = dict(t=dd['t'], rain=s, anyp=s, auto=dd['auto'], haswx=np.maximum(dd['haswx'], (s == 1).astype(int)))
    Tf, uf, rf, kf, rdf = S.select(fake); pf = np.array([S.figures(S.counts(Tf, h, rdf, rf))[0] for h in range(24)]); dn.append(pf[7] - pf[oth].mean())
out(f"    p7 less the mean of the others in those worlds: mean {np.mean(dn):+.4f}, from {min(dn):+.4f} to {max(dn):+.4f}; in the real reports {d:+.3f}"); J['plain_null'] = dict(mean=float(np.mean(dn)), lo=float(min(dn)), hi=float(max(dn)))
# (4) showers in the vicinity in the hour from eleven
out(); out('(4) Fine elevens with something reported in the vicinity: among mornings with rain before seven and no rain or drizzle reported from 11:00 to 11:59')
def vicinity_tables(d):
    t = S.civil(d['t']); o = np.argsort(t, kind='stable'); t = t[o]; us = d['rain'][o] >= 0; vc = d['vc'][o]; cw = np.concatenate([[0], np.cumsum(vc[us])]); tt = t[us]; days = np.arange(S.NDAYS)
    i = np.searchsorted(tt, days * 1440 + 660, 'left'); j = np.searchsorted(tt, days * 1440 + 720, 'left'); return (cw[j] - cw[i]) > 0
# the vicinity flag needs the raw files once more
vcflag = {}
for st in kept:
    rec = {}
    for f in sorted(glob.glob(B + f'data/raw/{st}-*.csv')):
        with open(f, newline='', encoding='utf-8', errors='replace') as fh:
            r = csv.reader(fh); next(r)
            for row in r:
                if len(row) < 4 or row[2] in ('', 'M'): continue
                if any(g.lstrip('+-').startswith('VC') for g in row[2].split()):
                    dt = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); rec[((dt.date() - S.D0).days) * 1440 + dt.hour * 60 + dt.minute] = 1
    tl = S.civil(data[st]['t']); vcflag[st] = np.array([rec.get(int(x), 0) for x in tl]); data[st]['vc'] = vcflag[st]
nf = nv = nr = 0
for st in kept:
    c, r, f = T[st][7]; c = c & used[st][S.YEAR]; v = vicinity_tables(data[st]); nr += int((c & r).sum()); nf += int((c & r & f).sum()); nv += int((c & r & f & v).sum())
out(f"    rainy mornings {nr}; fine by eleven {nf} ({nf / nr:.3f}); of those with a group 'in the vicinity' in the hour from eleven {nv} ({nv / nf:.3f} of the fine ones, {nv / nr:.3f} of all); fine and nothing in the vicinity {nf - nv} ({(nf - nv) / nr:.3f})")
J['vicinity'] = dict(nrain=nr, fine=nf, vc=nv, share_of_fine=nv / nf, share_of_all=nv / nr, strict=(nf - nv) / nr)
# (5) the ratio's own daily round: a contrast chosen after seeing the table
out(); out('(5) The ratio by day and by night, a contrast chosen AFTER seeing the table: the mean of r_h for rain before 19 to 01 h less the mean for rain before 9 to 14 h')
BR = np.zeros((24, W.shape[0])); Rr = np.zeros(24)
for h in range(24):
    c = S.counts(T, h, rnd, rtc); Rr[h] = S.figures(c)[3]; BR[h] = S.figures(c, W)[3]
night = [19, 20, 21, 22, 23, 0, 1]; day = [9, 10, 11, 12, 13, 14]; dnd = Rr[night].mean() - Rr[day].mean(); bnd = BR[night].mean(axis=0) - BR[day].mean(axis=0)
out(f"    night {Rr[night].mean():.2f}, day {Rr[day].mean():.2f}, difference {dnd:+.2f} (range {S.r95(bnd)[0]:+.2f} to {S.r95(bnd)[1]:+.2f}); the rank of seven's r among the 24 from the lowest: {int((Rr < Rr[7]).sum()) + 1}"); J['night_day'] = dict(night=float(Rr[night].mean()), day=float(Rr[day].mean()), diff=float(dnd), diff_range=S.r95(bnd), rank7=int((Rr < Rr[7]).sum()) + 1)
# (6) year by year
out(); out('(6) Year by year (all kept stations, used years): p7, b7, rainy mornings, airfields in the year'); J['years'] = {}
c7 = S.counts(T, 7, kept, used)
for y in range(S.NY):
    cy = np.zeros_like(c7); cy[:, :, y, :] = c7[:, :, y, :]
    if cy[0].sum() == 0: continue
    f = S.figures(cy); nst = int(sum(used[st][y] for st in kept)); out(f"    {S.Y0 + y}: p7 {f[0]:.3f}, b7 {f[2]:.3f}, rainy mornings {int(cy[0].sum())}, airfields {nst}"); J['years'][S.Y0 + y] = dict(p=f[0], b=f[2], nrain=int(cy[0].sum()), nst=nst)
out('    years used, airfield by airfield: ' + '; '.join(f"{NAME[st]} {int(used[st].sum())}" + ('' if used[st].all() else ' (not ' + ', '.join(str(S.Y0 + y) for y in range(S.NY) if not used[st][y]) + ')') for st in kept))
J['all26'] = [st for st in kept if used[st].all()]; J['not_used'] = {st: [S.Y0 + y for y in range(S.NY) if not used[st][y]] for st in kept}
# (7) the guard on blind hours taken out
out(); out('(7) The rule SEES taken out altogether (every clock hour of every station-year taken to be watched)')
for st in data: data[st]['haswx_keep'] = data[st]['haswx']; data[st]['haswx'] = np.ones(len(data[st]['t']), int)
T2, u2, r2, k2, rd2 = S.select(data); c2 = S.counts(T2, 7, k2, u2); f2 = S.figures(c2); f0 = S.figures(c7)
out(f"    cases with rain before seven {int(c2[0].sum())} (with the rule {int(c7[0].sum())}); p7 {f2[0]:.4f} ({f0[0]:.4f}); r7 {f2[3]:.3f} ({f0[3]:.3f}); kept {len(k2)}, round the clock {len(rd2)}"); J['sees_off'] = dict(nrain=int(c2[0].sum()), p7=f2[0], r7=f2[3], same=bool(int(c2[0].sum()) == int(c7[0].sum()) and abs(f2[0] - f0[0]) < 1e-12))
json.dump(J, open(B + 'out/after.json', 'w'), indent=1, default=float); open(B + 'out/after.out', 'w').write('\n'.join(lines) + '\n')
