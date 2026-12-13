# after2.py: more looks made AFTER the scoring, each because a reader of the draft asked (check-self-50, R1; the phone reader's points 3 and 6).
# (A) the plain share by hour set against what NO LINK between hours would give, reckoned within each airfield and month of the year
#     (the hour four hours on taken to be dry as often after rain as on any day of that airfield and month); the checker's reckoning, made again here.
# (B) the stricter "fine" (nothing reported in the vicinity either) for mornings without early rain and for all mornings, beside the 55.7 of after.py.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after2.py > ../out/after2.out
import os, sys, csv, glob, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/seven/'); sys.path.insert(0, B + 'src')
import seven as S
lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}; data = S.read_real(lambda s='': None); W = S.weights(); T, used, rtc, kept, rnd = S.select(data)
def plain_and_nolink(cnt, Wt=None):
    s = cnt.sum(axis=2)[None] if Wt is None else np.einsum('bym,ksym->bksm', Wt, cnt); R, RF, Nn, NF = s[:, 0], s[:, 1], s[:, 2], s[:, 3]; tot = R + Nn
    with np.errstate(divide='ignore', invalid='ignore'): b = np.where(tot > 0, (RF + NF) / np.where(tot > 0, tot, 1), 0); p = RF.sum(axis=(1, 2)) / R.sum(axis=(1, 2)); pn = (R * b).sum(axis=(1, 2)) / R.sum(axis=(1, 2))
    return p, pn
P = np.zeros(24); PN = np.zeros(24); BP = np.zeros((24, W.shape[0])); BN = np.zeros((24, W.shape[0]))
for h in range(24):
    c = S.counts(T, h, rnd, rtc); p, pn = plain_and_nolink(c); P[h], PN[h] = p[0], pn[0]; BP[h], BN[h] = plain_and_nolink(c, W)
oth = [h for h in range(24) if h != 7]; day = list(range(6, 21)); night = [21, 22, 23, 0, 1, 2, 3, 4, 5]; dayo = [h for h in day if h != 7]; L = P - PN; BL = BP - BN
def tell(name, val, boot, key):
    lo, hi = S.r95(boot); out(f"    {name}: {100 * val:+.2f} in 100 (range {100 * lo:+.2f} to {100 * hi:+.2f}; above nought in {float((boot > 0).mean()):.3f} of the redrawings)"); J[key] = dict(v=float(val), lo=lo, hi=hi, above=float((boot > 0).mean()))
out('(A) The plain share by hour against what no link between the hours would give, within airfield and month of the year (round-the-clock station-years)')
out('    hour | plain share | with no link | the plain share less that')
for h in range(24): out(f"     {h:2d} | {P[h]:.3f} | {PN[h]:.3f} | {L[h]:+.3f}")
tell('the gap in the real reports, p7 less the mean of the other 23', P[7] - P[oth].mean(), BP[7] - BP[oth].mean(axis=0), 'gap')
tell('the same gap with no link between the hours', PN[7] - PN[oth].mean(), BN[7] - BN[oth].mean(axis=0), 'nolink')
tell('left over (seven less the other 23, each set against its no-link share)', L[7] - L[oth].mean(), BL[7] - BL[oth].mean(axis=0), 'left')
tell('left over, the hours 6 to 20 less the hours 21 to 5 (a contrast the checker chose after seeing the list)', L[day].mean() - L[night].mean(), BL[day].mean(axis=0) - BL[night].mean(axis=0), 'daynight')
tell('left over, seven less the other hours from 6 to 20 (chosen likewise)', L[7] - L[dayo].mean(), BL[7] - BL[dayo].mean(axis=0), 'seven_day')
order = sorted(range(24), key=lambda h: -L[h]); out('    the hours in order of the plain share less its no-link share, from the least below: ' + ' '.join(str(h) for h in order)); J['order'] = order; J['L'] = [float(x) for x in L]; J['P'] = [float(x) for x in P]; J['PN'] = [float(x) for x in PN]
out(f"    the plain share: seven {P[7]:.3f}; the next highest hour {int(np.argsort(-P)[1])} ({np.sort(P)[-2]:.3f})"); J['second'] = dict(h=int(np.argsort(-P)[1]), p=float(np.sort(P)[-2]))
# (B) the stricter fine
out(); out('(B) "Fine" as nothing reported at the airfield AND nothing in the vicinity, from 11:00 to 11:59')
tot = np.zeros(4)
for st in kept:
    rec = {}
    for f in sorted(glob.glob(B + f'data/raw/{st}-*.csv')):
        with open(f, newline='', encoding='utf-8', errors='replace') as fh:
            r = csv.reader(fh); next(r)
            for row in r:
                if len(row) < 4 or row[2] in ('', 'M'): continue
                if any(g.lstrip('+-').startswith('VC') for g in row[2].split()):
                    dt = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); rec[((dt.date() - S.D0).days) * 1440 + dt.hour * 60 + dt.minute] = 1
    d = data[st]; tl = S.civil(d['t']); vc = np.array([rec.get(int(x), 0) for x in tl]); o = np.argsort(tl, kind='stable'); tt = tl[o]; us = d['rain'][o] >= 0; cw = np.concatenate([[0], np.cumsum(vc[o][us])]); t2 = tt[us]; days = np.arange(S.NDAYS)
    i = np.searchsorted(t2, days * 1440 + 660, 'left'); j = np.searchsorted(t2, days * 1440 + 720, 'left'); v = (cw[j] - cw[i]) > 0
    c, r, f = T[st][7]; c = c & used[st][S.YEAR]; tot += np.array([(c & r).sum(), (c & r & f & ~v).sum(), (c & ~r).sum(), (c & ~r & f & ~v).sum()])
ps, qs, bs = tot[1] / tot[0], tot[3] / tot[2], (tot[1] + tot[3]) / (tot[0] + tot[2])
out(f"    after rain before seven {ps:.3f}; without rain before seven {qs:.3f}; all mornings {bs:.3f} (cases {int(tot[0])} and {int(tot[2])})"); J['strict'] = dict(p=float(ps), q=float(qs), b=float(bs), nrain=int(tot[0]), nno=int(tot[2]))
json.dump(J, open(B + 'out/after2.json', 'w'), indent=1, default=float); open(B + 'out/after2.out', 'w').write('\n'.join(lines) + '\n')
