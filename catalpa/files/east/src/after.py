# after.py: looks made AFTER the sealed sheet was scored (13 December 2026, from 19:05 UTC), each because the checker's reading (check-self-52) named it.
# Every figure here is made again by this program from the raw reports and is told on the page as looked at afterwards.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after.py     -> ../out/after.out, after.json
import os, sys, json
import numpy as np
H = os.path.expanduser; B = H('~/east/'); sys.path.insert(0, B + 'src')
import east as E
lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}
data = E.read_real(lambda s='': None); C, used, kept = E.select(data); Wm = E.weights_months().reshape(-1, 312)
P = {k: [] for k in ('s', 'year', 'month', 'q', 'deg', 't', 'w24', 'run', 'day')}
for i, st in enumerate(kept):
    c = C[st]; sel = used[st][c['year']]; w24, rn, dy = E.per_case(c)
    for k, v in (('s', np.full(int(sel.sum()), i)), ('year', c['year'][sel]), ('month', c['month'][sel]), ('q', c['q'][sel]), ('deg', c['deg'][sel]), ('t', c['t'][sel]), ('w24', w24[sel]), ('run', rn[sel]), ('day', dy[sel])): P[k].append(v)
P = {k: np.concatenate(v) for k, v in P.items()}; N = len(P['s']); cell = P['year'] * 12 + P['month']; quartered = P['q'] > 0; east = P['q'] == E.EAST; rest = quartered & ~east; season = P['s'] * 12 + P['month']
out(f'cases {N}; east {int(east.sum())}; the rest {int(rest.sum())}; no quarter {int((~quartered).sum())}'); assert N == 45983 and east.sum() == 5497 and rest.sum() == 38422
def D_of(strata, ein, rin, val=None, W=Wm):
    """The sheet's difference for any two groups of cases within any strata: (difference, mean of the first, of the second, range by months, strata with weight)."""
    val = P['w24'] if val is None else val; ns = int(strata.max()) + 1; T = np.zeros((4, ns, 312))
    for j, (m, v) in enumerate(((ein, None), (ein, val), (rin, None), (rin, val))): np.add.at(T[j], (strata[m], cell[m]), 1.0 if v is None else v[m])
    def f(Wf):
        Ne, Se, Nr, Sr = (Wf @ T[j].T for j in range(4)); both = (Ne > 0) & (Nr > 0); wt = np.where(both, Ne * Nr / np.where(both, Ne + Nr, 1.0), 0.0); tot = wt.sum(axis=1)
        return (wt * Se / np.where(Ne > 0, Ne, 1.0)).sum(axis=1) / tot, (wt * Sr / np.where(Nr > 0, Nr, 1.0)).sum(axis=1) / tot, both.sum(axis=1)
    e, r, k = f(np.ones((1, 312))); be, br, _ = f(W); return dict(v=float(e[0] - r[0]), e=float(e[0]), r=float(r[0]), range=E.r95(be - br), strata=int(k[0]), n_e=int(ein.sum()), n_r=int(rin.sum()))
def show(lab, d, dec=2): out(f"    {lab}: {d['v']:+.{dec}f} (range {d['range'][0]:+.{dec}f} to {d['range'][1]:+.{dec}f}); means {d['e']:.{dec}f} and {d['r']:.{dec}f}; cases {d['n_e']} and {d['n_r']}; strata with weight {d['strata']}"); return d
out(); out('(0) The sealed figure made again by this program'); J['D'] = show('D, within airfield and month of the year', D_of(season, east, rest)); assert abs(J['D']['v'] - 2.11) < 0.006
# (1) where the quarters are drawn
out(); out('(1) Where the quarters are drawn (looked at afterwards)'); PT = ('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'); hasdeg = P['deg'] > 0; p8 = np.where(hasdeg, (((P['deg'] % 360) + 22.5) // 45).astype(int) % 8, -1); J['points'] = {}
for k, nm in enumerate(PT): J['points'][nm] = show(f'the point {nm} against all other quartered cases', D_of(season, p8 == k, hasdeg & (p8 != k)))
J['E_SE'] = show('the point E against the point SE alone', D_of(season, p8 == 2, p8 == 3)); J['SE_S'] = show('the point SE against the point S alone', D_of(season, p8 == 3, p8 == 4)); J['NE_N'] = show('the point NE against the point N alone', D_of(season, p8 == 1, p8 == 0))
tq = np.where(hasdeg, (P['deg'] - 1) // 90, -1); TN = ('NE (001 to 090)', 'SE (091 to 180)', 'SW (181 to 270)', 'NW (271 to 360)'); J['turned'] = {}
out('    quarters turned by 45 degrees: ' + '; '.join(f"{nm}: {int((tq == k).sum())} cases, mean of w24 {P['w24'][tq == k].mean():.2f}" for k, nm in enumerate(TN)))
for k, nm in enumerate(TN): J['turned'][nm[:2]] = dict(show(f'turned quarter {nm} against the other three', D_of(season, tq == k, hasdeg & (tq != k))), mean=float(P['w24'][tq == k].mean()))
J['SE_NE'] = show('turned SE against turned NE alone', D_of(season, tq == 1, tq == 0)); J['SE_SW'] = show('turned SE against turned SW alone', D_of(season, tq == 1, tq == 2))
tens = {}; dd = np.where(hasdeg, ((P['deg'] + 5) // 10) * 10, -1); dd = np.where(dd == 0, 360, dd)
for d in range(10, 370, 10): m = dd == d; tens[d] = (int(m.sum()), float(P['w24'][m].mean()))
out('    by tens of degrees (cases; mean of w24): ' + '; '.join(f'{d:03d} {n} {v:.1f}' for d, (n, v) in tens.items())); J['tens'] = tens
top = sorted(tens, key=lambda d: -tens[d][1])[:6]; out(f"    the six highest tens: {sorted(top)}; from 090 to 140 the means run from {min(tens[d][1] for d in range(90, 150, 10)):.1f} to {max(tens[d][1] for d in range(90, 150, 10)):.1f}; the lowest ten {min(tens, key=lambda d: tens[d][1]):03d} ({min(v for _, v in tens.values()):.1f})")
J['arcs'] = {}
for lo, hi in ((30, 110), (50, 130), (70, 150), (90, 170), (110, 190)):
    m = hasdeg & (dd >= lo) & (dd <= hi); J['arcs'][f'{lo:03d} to {hi:03d}'] = show(f'nine tens from {lo:03d} to {hi:03d} against all other directions', D_of(season, m, hasdeg & ~m))
# (2) the letter's 62
out(); out('(2) The letter: cases with all 24 hours wet'); full = P['w24'] == 24; dayno = P['t'] // 1440; J['letter'] = {}
def runs(days): d = np.unique(days); return len(d), int(1 + (np.diff(d) > 1).sum()) if len(d) else 0
for lab, m in (('east', east & full), ('the rest', rest & full)):
    nd, nr = runs(dayno[m]); yrs = np.bincount(P['year'][m], minlength=E.NY); sts = np.bincount(P['s'][m], minlength=len(kept)); d = np.unique(dayno[m]); starts = np.concatenate([[0], np.flatnonzero(np.diff(d) > 1) + 1, [len(d)]]); per = [int(np.isin(dayno[m], d[a:b]).sum()) for a, b in zip(starts[:-1], starts[1:])]
    J['letter'][lab] = dict(n=int(m.sum()), days=nd, runs=nr, most_year=int(E.Y0 + yrs.argmax()), most_year_n=int(yrs.max()), airfields=int((sts > 0).sum()), largest_run=max(per), runs_of_one=sum(1 for x in per if x == 1), most_airfield=E.NAME[kept[int(sts.argmax())]], most_airfield_n=int(sts.max()))
    out(f"    {lab}: {int(m.sum())} cases on {nd} distinct days, in {nr} runs of days; the largest run has {max(per)} cases, {sum(1 for x in per if x == 1)} runs have one; most in {E.Y0 + yrs.argmax()} ({int(yrs.max())}); airfields with at least one: {int((sts > 0).sum())} of {len(kept)}; most at {E.NAME[kept[int(sts.argmax())]]} ({int(sts.max())})")
out(f"    shares: east {full[east].mean():.4f} (one in {1 / full[east].mean():.0f}); the rest {full[rest].mean():.4f} (one in {1 / full[rest].mean():.0f}); ratio {full[east].mean() / full[rest].mean():.1f}"); J['letter']['ratio'] = float(full[east].mean() / full[rest].mean())
# (3) the east cases as weather: days, runs of days, months
nd, nr = runs(dayno[east]); nm = len(np.unique(cell[east])); out(); out(f'(3) The {int(east.sum())} east cases fall on {nd} distinct days, in {nr} runs of days, in {nm} of the 312 months; all {N} cases fall on {runs(dayno)[0]} days'); J['east_days'] = dict(days=nd, runs=nr, months=nm, all_days=runs(dayno)[0])
# (4) what else could make it
out(); out('(4) What else could make it'); hour = (P['t'] % 1440) // 60; h3 = hour // 3
J['hour3'] = show('within airfield, month of the year and three-hour stretch of the onset', D_of(season * 8 + h3, east, rest))
dayt = (hour >= 6) & (hour < 18); J['daytime'] = show('onsets from 06 to 17 h (universal time)', D_of(season, east & dayt, rest & dayt)); J['night'] = show('onsets from 18 to 05 h', D_of(season, east & ~dayt, rest & ~dayt))
sh = [float(east[quartered & (h3 == k)].mean()) for k in range(8)]; mw = [float(P['w24'][quartered & (h3 == k)].mean()) for k in range(8)]; out('    by three-hour stretch from 00 h: the share of quartered cases that are east ' + ' '.join(f'{x:.3f}' for x in sh) + '; mean of w24 ' + ' '.join(f'{x:.2f}' for x in mw)); J['by_h3'] = dict(share=sh, w24=mw)
yv = []
for y in range(E.NY):
    m = P['year'] == y; e_, r_ = east & m, rest & m
    if e_.sum() >= 30: yv.append((E.Y0 + y, D_of(P['s'], e_, r_, W=np.ones((1, 312)))['v'], int(e_.sum())))
out(f"    each year alone, within airfield: above nought in {sum(v > 0 for _, v, _ in yv)} of {len(yv)}; least {min(yv, key=lambda x: x[1])[1]:+.2f} ({min(yv, key=lambda x: x[1])[0]}), most {max(yv, key=lambda x: x[1])[1]:+.2f} ({max(yv, key=lambda x: x[1])[0]}); east cases in a year from {min(n for _, _, n in yv)} to {max(n for _, _, n in yv)}"); J['years'] = dict(above=sum(v > 0 for _, v, _ in yv), n=len(yv), least=min(yv, key=lambda x: x[1]), most=max(yv, key=lambda x: x[1]), rows=yv)
jk = []
for y in range(E.NY): W1 = np.ones((1, E.NY, 12)); W1[0, y] = 0; d = D_of(season, east, rest, W=W1.reshape(1, 312)); jk.append(d['range'][0])
jk = np.array(jk); se = float(np.sqrt((E.NY - 1) / E.NY * ((jk - jk.mean()) ** 2).sum())); out(f"    each year left out in turn: D from {jk.min():+.2f} to {jk.max():+.2f}; the jackknife's range {J['D']['v'] - 2.06 * se:+.2f} to {J['D']['v'] + 2.06 * se:+.2f} (t with 25)"); J['jackknife'] = dict(lo=float(J['D']['v'] - 2.06 * se), hi=float(J['D']['v'] + 2.06 * se), min=float(jk.min()), max=float(jk.max()))
for cap in (18, 12, 8): J[f'cap{cap}'] = show(f'w24 counted only up to {cap}', D_of(season, east, rest, val=np.minimum(P['w24'], cap)))
J['nofull'] = show('without the cases of 24 wet hours', D_of(season, east & ~full, rest & ~full))
for k in (1, 6, 12): out(f"    {k} wet hours or more of the 24: east {(P['w24'][east] >= k).mean():.3f}, the rest {(P['w24'][rest] >= k).mean():.3f}"); J[f'atleast{k}'] = (float((P['w24'][east] >= k).mean()), float((P['w24'][rest] >= k).mean()))
order = np.argsort(np.argsort(P['w24'], kind='stable'), kind='stable'); rank = np.zeros(N)                     # mid-ranks of w24 among all cases, 0 to 1
for v in np.unique(P['w24']): m = P['w24'] == v; rank[m] = (np.searchsorted(np.sort(P['w24']), v, 'left') + np.searchsorted(np.sort(P['w24']), v, 'right')) / 2 / N
J['rank'] = show("each case's rank among all cases (0 to 1)", D_of(season, east, rest, val=rank), 3)
# (5) what fell at the onset: rain, drizzle without rain, snow and the like
out(); out('(5) What fell at the onset'); kind = {}
for i, st in enumerate(kept):
    d = data[st]; lut = dict(zip(d['t'].tolist(), zip(d['rd'].tolist(), d['ra'].tolist())))
    for t in P['t'][P['s'] == i].tolist(): kind[(i, t)] = lut[t]
kd = np.array([kind[(int(s), int(t))] for s, t in zip(P['s'], P['t'])]); israin = kd[:, 1] == 1; isdz = (kd[:, 0] == 1) & ~israin; issnow = kd[:, 0] == 0
out(f"    onsets with a group containing RA: east {israin[east].mean():.3f}, the rest {israin[rest].mean():.3f}; drizzle without rain: {isdz[east].mean():.3f}, {isdz[rest].mean():.3f}; neither (snow and the like): {issnow[east].mean():.3f}, {issnow[rest].mean():.3f}"); J['onset_kind'] = dict(rain=(float(israin[east].mean()), float(israin[rest].mean())), drizzle=(float(isdz[east].mean()), float(isdz[rest].mean())), snow=(float(issnow[east].mean()), float(issnow[rest].mean())))
J['on_rain'] = show('onsets of rain only', D_of(season, east & israin, rest & israin)); J['on_dz'] = show('onsets of drizzle without rain', D_of(season, east & isdz, rest & isdz)); J['on_snow'] = show('onsets of snow and the like', D_of(season, east & issnow, rest & issnow))
# (6) airfield by airfield and each left out in turn (D_place is in real.out; here the scored D)
out(); out('(6) Each airfield alone and each left out in turn (the scored D)'); al = []; lo_ = []
for i, st in enumerate(kept): a = D_of(season, east & (P['s'] == i), rest & (P['s'] == i), W=np.ones((1, 312)))['v']; b = D_of(season, east & (P['s'] != i), rest & (P['s'] != i), W=np.ones((1, 312)))['v']; al.append((E.NAME[st], a)); lo_.append(b)
out('    alone: ' + '; '.join(f'{n} {v:+.2f}' for n, v in al)); out(f'    each left out in turn: from {min(lo_):+.2f} to {max(lo_):+.2f}'); J['alone'] = al; J['left_out'] = (min(lo_), max(lo_))
json.dump(J, open(B + 'out/after.json', 'w'), indent=1, default=float); open(B + 'out/after.out', 'w').write('\n'.join(lines) + '\n')
