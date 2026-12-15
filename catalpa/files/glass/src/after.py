# after.py: looks made AFTER the sealed sheet was scored (14 December 2026). None of them was promised on the sheet; each is told as an after-look.
#   after.py -> out/after.out, out/after.json
# (1) The next three days: wet hours in hours 1 to 24, 25 to 48, 49 to 72 after the onset, LONG less SHORT and MIDDLE less SHORT in the strata of D_LS; hour by hour, the
#     share of cases in which hour k is wet.   (2) What the glass does after the onset (6 and 12 hours on), by class.   (3) The rate of the fall.
# (4) D_FN, E_LS, E_LM, E_deep by half-year.   (5) D_LS by quarter of the day and by class of dry time.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json
import numpy as np
H = os.path.expanduser; B = H('~/glass/'); sys.path.insert(0, B + 'src')
import glass as G
V, E = G.V, G.E
lines_ = []
def out(s=''): print(s, flush=True); lines_.append(s)
fm = G.fm
def glass_later(tp, pp, t0, minutes, near=30):
    """The pressure `minutes` after t0 less the present pressure (the last at or within 60 minutes before t0); NaN if no report with a pressure within `near` minutes of that time."""
    i = int(np.searchsorted(tp, t0, 'right')) - 1
    if i < 0 or t0 - tp[i] > 60: return np.nan
    j = int(np.searchsorted(tp, t0 + minutes, 'right')) - 1
    cand = [k for k in (j, j + 1) if 0 <= k < len(tp) and abs(tp[k] - (t0 + minutes)) <= near]
    if not cand: return np.nan
    k = min(cand, key=lambda k: abs(tp[k] - (t0 + minutes))); return float(pp[k] - pp[i])

if __name__ == '__main__':
    out('Looks made after the scoring of the sealed sheet; none was promised on it.')
    data = G.load_cache(out); C, used, kept = E.select(data, horizon=72); Wm = G.weights_months(); Wy = G.weights_years(); R = G.rows(data, C, used, kept); c = G.classes(R); am = G.strata_of(R, 'D_LS'); J = {}
    assert len(R['s']) == 45983 and int(c['S'].sum()) == 6308 and int(c['L'].sum()) == 2858, 'the cases are not the sealed ones'
    W = np.concatenate([C[st]['wet'][np.flatnonzero(used[st][C[st]['year']])] for st in kept]); HAS = np.concatenate([C[st]['has'][np.flatnonzero(used[st][C[st]['year']])] for st in kept]); assert W.shape == (len(R['s']), 72)
    assert np.allclose(W[:, :24].sum(axis=1), R['w24']); full = HAS.all(axis=1)
    out(f"\n(1) The next three days. Cases with a usable report in each of the 72 hours after the onset: {int(full.sum())} of {len(full)}; SHORT {int((c['S'] & full).sum())}, MIDDLE {int((c['M'] & full).sum())}, LONG {int((c['L'] & full).sum())}, NOT FALLING {int((c['N'] & full).sum())}")
    J['three_days'] = {}
    for lab, a, b in (('hours 1 to 24', 0, 24), ('hours 25 to 48', 24, 48), ('hours 49 to 72', 48, 72), ('hours 1 to 72', 0, 72)):
        v = W[:, a:b].sum(axis=1).astype(float); d = {}
        for nm, x, y in (('LONG less SHORT', 'L', 'S'), ('MIDDLE less SHORT', 'M', 'S'), ('LONG less MIDDLE', 'L', 'M'), ('falling less NOT FALLING', 'G', 'N')): d[nm] = V.diff(R, am, c[x] & full, c[y] & full, v, Wm, Wy)
        J['three_days'][lab] = d; out(f"   wet hours in {lab}: plain means SHORT {v[c['S'] & full].mean():.2f}, MIDDLE {v[c['M'] & full].mean():.2f}, LONG {v[c['L'] & full].mean():.2f}, NOT FALLING {v[c['N'] & full].mean():.2f}")
        for nm in d: out(f"      {nm}, within the strata of D_LS: {fm(d[nm])}")
    out('   hour by hour: the share of cases in which hour k is wet, as weighted in the strata of D_LS: LONG, SHORT (LONG less SHORT); then plain shares SHORT, MIDDLE, LONG, NOT FALLING')
    W2 = G.weights_months(2); Y2 = G.weights_years(2); J['hourly'] = []
    for k in range(72):
        v = W[:, k].astype(float); d = V.diff(R, am, c['L'] & full, c['S'] & full, v, W2, Y2); pl = [float(v[c[x] & full].mean()) for x in ('S', 'M', 'L', 'N')]; J['hourly'].append(dict(hour=k + 1, long=d['e'], short=d['r'], plain=pl))
        if k < 24 or k % 6 == 5: out(f"      hour {k + 1:2d}: {d['e']:.3f} {d['r']:.3f} ({d['e'] - d['r']:+.3f}) | {pl[0]:.3f} {pl[1]:.3f} {pl[2]:.3f} {pl[3]:.3f}")
    out('\n(2) What the glass does after the onset: the pressure 6 and 12 hours on, less the pressure at the onset (hPa), plain means by class; and LONG less SHORT in the strata of D_LS')
    later = {m: np.full(len(R['s']), np.nan) for m in (360, 720)}; pos = 0
    for i, st in enumerate(kept):
        tp, pp = G.series(data[st]); t0s = R['t'][R['s'] == i]
        for m in later: later[m][pos:pos + len(t0s)] = [glass_later(tp, pp, int(t), m) for t in t0s]
        pos += len(t0s)
    J['glass_after'] = {}
    for m in later:
        v = later[m]; ok = np.isfinite(v); d = V.diff(R, am, c['L'] & ok, c['S'] & ok, np.nan_to_num(v), Wm, Wy); J['glass_after'][str(m // 60)] = dict(plain={x: float(v[c[x] & ok].mean()) for x in ('S', 'M', 'L', 'N', 'STALE', 'LATER')}, still={x: float((v[c[x] & ok] <= -2).mean()) for x in ('S', 'M', 'L')}, diff=d)
        out(f"   {m // 60:2d} hours on: SHORT {v[c['S'] & ok].mean():+.2f}, MIDDLE {v[c['M'] & ok].mean():+.2f}, LONG {v[c['L'] & ok].mean():+.2f}, NOT FALLING {v[c['N'] & ok].mean():+.2f}, STALE {v[c['STALE'] & ok].mean():+.2f}, LATER {v[c['LATER'] & ok].mean():+.2f}; "
            f"the share of cases in which the glass stands 2 hPa or more lower: SHORT {(v[c['S'] & ok] <= -2).mean():.3f}, MIDDLE {(v[c['M'] & ok] <= -2).mean():.3f}, LONG {(v[c['L'] & ok] <= -2).mean():.3f}; LONG less SHORT {fm(d)}")
    out('\n(3) The rate of the fall: its depth over the time since its top (hPa an hour), among SHORT, MIDDLE and LONG together: cases, mean wet hours of the 24, mean depth, mean notice in hours')
    g = c['G']; rate = np.where(g, R['depth'] / np.maximum(R['top'], 30) * 60.0, np.nan); edges = [0, 0.125, 0.25, 0.5, 1.0, 99]; J['rate'] = {}
    for a, b in zip(edges[:-1], edges[1:]):
        m = g & (rate >= a) & (rate < b); J['rate'][f'{a} to {b}'] = dict(n=int(m.sum()), w24=float(R['w24'][m].mean()), depth=float(R['depth'][m].mean()), notice=float(R['since'][m].mean() / 60))
        out(f"   {a:5.3f} to under {b:5.3f}: {int(m.sum()):6d}  {R['w24'][m].mean():5.2f}  {R['depth'][m].mean():5.1f}  {R['since'][m].mean() / 60:5.1f}")
    d = V.diff(R, am, g & (rate >= 0.5), g & (rate < 0.25), R['w24'], Wm, Wy); J['rate']['quick less slow'] = d; out(f"   falls of half a hectopascal an hour or more less falls under a quarter, in the strata of D_LS: {fm(d)}")
    dq = g & (R['depth'] >= 8) & (rate >= 0.5); d = V.diff(R, am, dq, g & ~dq, R['w24'], Wm, Wy); J['rate']['considerable and rapid less the rest'] = d; out(f"   'considerable and rapid' (8 hPa or more, at half a hectopascal an hour or more) less every other fall, in the strata of D_LS: {fm(d)}")
    out('\n(4) The other figures by half-year (April to September; October to March)')
    J['halves'] = {}
    for nm in ('D_MS', 'D_LM', 'D_FN', 'E_LS', 'E_LM', 'E_deep', 'D_wind'):
        d = {h: G.figure(R, nm, R['w24'], Wm, Wy, only=R['half'] == h) for h in (1, 0)}; J['halves'][nm] = {str(h): v for h, v in d.items()}; out(f"   {nm}: April to September {fm(d[1])}; October to March {fm(d[0])}")
    out('\n(5) D_LS by quarter of the day of the onset, and by class of dry time')
    J['dayq'] = {}; J['dry'] = {}
    for k, lab in enumerate(('00 to 05 h', '06 to 11', '12 to 17', '18 to 23')): d = G.figure(R, 'D_LS', R['w24'], Wm, Wy, only=R['dayq'] == k); J['dayq'][lab] = d; out(f"   {lab}: {fm(d)}")
    dc = G.dry_class(R)
    for k in range(3, 8): d = G.figure(R, 'D_LS', R['w24'], Wm, Wy, only=dc == k); J['dry'][G.DRY_LAB[k]] = d; out(f"   dry time {G.DRY_LAB[k]}: {fm(d)}")
    open(B + 'out/after.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/after.json', 'w'), indent=1, default=float)
