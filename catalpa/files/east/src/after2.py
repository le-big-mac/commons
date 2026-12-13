# after2.py: more looks made AFTER the scoring (13 December 2026, from 19:35 UTC), each because a reader of the draft page named it
# (the checker's check-self-53 and one fresh reader). Every figure here is made by this program from the raw reports.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after2.py     -> ../out/after2.out, after2.json
import os, sys, json
import numpy as np
H = os.path.expanduser; B = H('~/east/'); sys.path.insert(0, B + 'src')
import east as E
lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}
data = E.read_real(lambda s='': None); C, used, kept = E.select(data); Wm = E.weights_months().reshape(-1, 312); Wy = E.weights_years().reshape(-1, 312)
P = {k: [] for k in ('s', 'year', 'month', 'q', 't', 'w24', 'run')}
for i, st in enumerate(kept):
    c = C[st]; sel = used[st][c['year']]; w24, rn, dy = E.per_case(c)
    for k, v in (('s', np.full(int(sel.sum()), i)), ('year', c['year'][sel]), ('month', c['month'][sel]), ('q', c['q'][sel]), ('t', c['t'][sel]), ('w24', w24[sel]), ('run', rn[sel])): P[k].append(v)
P = {k: np.concatenate(v) for k, v in P.items()}; N = len(P['s']); cell = P['year'] * 12 + P['month']; quartered = P['q'] > 0; east = P['q'] == E.EAST; rest = quartered & ~east; season = P['s'] * 12 + P['month']; full = P['w24'] == 24
assert N == 45983 and east.sum() == 5497 and rest.sum() == 38422
# (1) the whole day of rain: the ratio of the two shares, with ranges
out('(1) All 24 hours wet: the share after an easterly beginning over the share after another')
T = np.zeros((4, 312))
for j, m in enumerate((east, east & full, rest, rest & full)): np.add.at(T[j], cell[m], 1.0)
def ratio(W): ne, fe, nr, fr = (W @ T[j] for j in range(4)); return (fe / ne) / (fr / nr)
r0 = float(ratio(np.ones((1, 312)))[0]); rm = E.r95(ratio(Wm)); ry = E.r95(ratio(Wy)); bm = ratio(Wm); by = ratio(Wy)
out(f"    as counted: {int((east & full).sum())} of {int(east.sum())} against {int((rest & full).sum())} of {int(rest.sum())}: ratio {r0:.2f}; range by redrawing the months {rm[0]:.1f} to {rm[1]:.1f}, the years {ry[0]:.1f} to {ry[1]:.1f}; the least in 4,000 redrawings {min(bm.min(), by.min()):.2f}; under 3 in {int((bm < 3).sum() + (by < 3).sum())}")
ns = int(season.max()) + 1; S4 = np.zeros((4, ns))
for j, m in enumerate((east, east & full, rest, rest & full)): np.add.at(S4[j], season[m], 1.0)
both = (S4[0] > 0) & (S4[2] > 0); wt = np.where(both, S4[0] * S4[2] / np.where(both, S4[0] + S4[2], 1.0), 0.0); se = (wt * S4[1] / np.where(S4[0] > 0, S4[0], 1.0)).sum() / wt.sum(); sr = (wt * S4[3] / np.where(S4[2] > 0, S4[2], 1.0)).sum() / wt.sum()
out(f"    within airfield and month of the year (the page's way): shares {se:.4f} and {sr:.4f}, ratio {se / sr:.1f}")
m12 = P['year'] != 12; a, b, c_, d = int((east & full & m12).sum()), int((east & m12).sum()), int((rest & full & m12).sum()), int((rest & m12).sum()); out(f"    without 2012: {a} of {b} against {c_} of {d}: ratio {(a / b) / (c_ / d):.1f}")
J['ratio'] = dict(v=r0, months=rm, years=ry, least=float(min(bm.min(), by.min())), under3=int((bm < 3).sum() + (by < 3).sum()), strat=float(se / sr), no2012=dict(e=a, ne=b, r=c_, nr=d, ratio=(a / b) / (c_ / d)))
# (2) the first run of wet hours: how often it is nought, and its length where it is not
out(); out('(2) The first run of wet hours (the plan\'s "run": nought where the hour after the beginning is dry)')
z_e, z_r = float((P['run'][east] == 0).mean()), float((P['run'][rest] == 0).mean()); l_e, l_r = float(P['run'][east & (P['run'] > 0)].mean()), float(P['run'][rest & (P['run'] > 0)].mean())
out(f"    the first hour dry: east {z_e:.3f}, the rest {z_r:.3f}; the mean run where the first hour is wet: east {l_e:.2f}, the rest {l_r:.2f}; the mean run over all: east {P['run'][east].mean():.2f}, the rest {P['run'][rest].mean():.2f}"); J['run'] = dict(zero_e=z_e, zero_r=z_r, len_e=l_e, len_r=l_r)
# (3) the plain means by quarter
out(); out('(3) Wet hours of the next 24 by the quarter of the beginning (all cases of a quarter together)'); J['quarters'] = {}
for q in (1, 2, 3, 4): m = P['q'] == q; J['quarters'][E.QN[q]] = dict(n=int(m.sum()), mean=float(P['w24'][m].mean()), full=int((m & full).sum())); out(f"    {E.QN[q]}: {int(m.sum())} cases, mean of w24 {P['w24'][m].mean():.2f}, with all 24 hours wet {int((m & full).sum())}")
# (4) snow and the like, by the wind
out(); out('(4) Snow and the like (wet, and neither rain nor drizzle), by the wind'); kd = {}
for i, st in enumerate(kept):
    d = data[st]; lut = dict(zip(d['t'].tolist(), d['rd'].tolist()))
    for t in P['t'][P['s'] == i].tolist(): kd[(i, t)] = lut[t]
snow_on = np.array([kd[(int(s), int(t))] == 0 for s, t in zip(P['s'], P['t'])]); J['snow_onsets'] = {}
for q in (1, 2, 3, 4): m = P['q'] == q; J['snow_onsets'][E.QN[q]] = float(snow_on[m].mean()); out(f"    beginnings in the {E.QN[q]}: {snow_on[m].mean():.3f} are of snow and the like ({int((snow_on & m).sum())} of {int(m.sum())})")
tot = np.zeros(5); sn = np.zeros(5)
for st in kept:
    d = data[st]; us = d['wet'] >= 0; q = E.quarters(d['deg']); tot += np.bincount(q[us], minlength=5); sn += np.bincount(q[us & (d['wet'] == 1) & (d['rd'] == 0)], minlength=5)
en_s = (sn[1] + sn[2]) / sn[1:].sum(); en_a = (tot[1] + tot[2]) / tot[1:].sum(); out(f"    all usable reports with a quarter at the eleven airfields: {int(tot[1:].sum())}; of them wet without rain or drizzle {int(sn[1:].sum())}; of those, on winds of the north and east quarters {en_s:.3f}; of all reports with a quarter, on those winds {en_a:.3f}"); J['snow_reports'] = dict(n=int(sn[1:].sum()), east_north=float(en_s), all_east_north=float(en_a), by_quarter=[float(x) for x in sn[1:] / tot[1:]])
# (5) the spread of the 26 yearly differences
out(); out('(5) Another sizing of the range: the 26 yearly differences, each within airfield')
yv = []
for y in range(E.NY):
    m = P['year'] == y; e_, r_ = east & m, rest & m; S2 = np.zeros((4, len(kept)))
    for j, (mm, v) in enumerate(((e_, None), (e_, P['w24']), (r_, None), (r_, P['w24']))): np.add.at(S2[j], P['s'][mm], 1.0 if v is None else v[mm])
    bo = (S2[0] > 0) & (S2[2] > 0); w = np.where(bo, S2[0] * S2[2] / np.where(bo, S2[0] + S2[2], 1.0), 0.0); yv.append(float((w * (S2[1] / np.where(S2[0] > 0, S2[0], 1.0) - S2[3] / np.where(S2[2] > 0, S2[2], 1.0))).sum() / w.sum()))
yv = np.array(yv); mu = yv.mean(); sem = yv.std(ddof=1) / np.sqrt(len(yv)); out(f"    mean {mu:+.2f}; t with 25 (2.06): {mu - 2.06 * sem:+.3f} to {mu + 2.06 * sem:+.3f} (width {2 * 2.06 * sem:.3f}); least {yv.min():+.2f}, most {yv.max():+.2f}"); J['yearly'] = dict(mean=float(mu), lo=float(mu - 2.06 * sem), hi=float(mu + 2.06 * sem))
json.dump(J, open(B + 'out/after2.json', 'w'), indent=1, default=float); open(B + 'out/after2.out', 'w').write('\n'.join(lines) + '\n')
