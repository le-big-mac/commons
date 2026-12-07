#!/usr/bin/env python3
# Looking afterwards (7 December 2026, after the checker's report 5): its chief counts made again by me.  Nothing here was sealed.
import sys, os, json, math, datetime
import numpy as np
sys.path.insert(0, os.path.expanduser('~/fireball/sheet')); sys.path.insert(0, os.path.expanduser('~/fireball/dir')); import score_fire2 as F, score_dir as D
rv = [r for r in D.parse(json.load(open(os.path.expanduser('~/fireball/data/fireball-vel.json'), encoding='utf-8'))) if r[2] is not None]; n = len(rv); hasv = np.array([r[4] is not None for r in rv])
st = np.array([F.sun(r[0], r[2], r[3]) for r in rv]); lt, alt = st[:, 0], st[:, 1]; yr = np.array([r[0].year for r in rv]); a = np.abs(alt)
# 1. an even world at the falls' own places and dates, the hour drawn evenly: the share with the Sun within 18 degrees of the horizon, and 50 degrees or more from it
g = np.random.default_rng(41); T = 200; e18 = np.zeros(n); e50 = np.zeros(n)
for i, r_ in enumerate(rv):
    d0 = r_[0].replace(hour=0, minute=0, second=0); hs = np.array([abs(F.sun(d0 + datetime.timedelta(seconds=float(s)), r_[2], r_[3])[1]) for s in g.uniform(0, 86400, T)]); e18[i] = (hs < 18).mean(); e50[i] = (hs >= 50).mean()
def boot(fn, seed=42, nd=2000):
    gg = np.random.default_rng(seed); ds = [fn(gg.integers(0, n, n)) for _ in range(nd)]; return np.percentile(ds, [2.5, 97.5])
print('1. counted over an even world at the falls\' own places and dates (the hour drawn evenly; range: the falls drawn again):')
for nm, sel in (('all 888', np.ones(n, bool)), ('the 363 with a velocity', hasv), ('the 525 without', ~hasv), ('to 2012', yr <= 2012), ('2013 on', yr >= 2013)):
    f18 = lambda ii: ((a[ii] < 18) & sel[ii]).sum() / max((e18[ii] * sel[ii]).sum(), 1e-9); f50 = lambda ii: ((a[ii] >= 50) & sel[ii]).sum() / max((e50[ii] * sel[ii]).sum(), 1e-9); al = np.arange(n); r1 = boot(f18); r2 = boot(f50)
    print(f'   {nm}: {int(sel.sum())} falls; the Sun within 18 degrees of the horizon {int(((a < 18) & sel).sum())} where an even world puts {(e18 * sel).sum():.1f}: {f18(al):.2f} ({r1[0]:.2f} to {r1[1]:.2f}); 50 degrees or more {int(((a >= 50) & sel).sum())} where it puts {(e50 * sel).sum():.1f}: {f50(al):.2f} ({r2[0]:.2f} to {r2[1]:.2f})')
# 2. the falls with a velocity: by era and by day or night, the share from the Sun's half (day) or the opposite half (night)
ev = [r for r in rv if r[4] is not None]; S = np.array([D.sun_local(r[0], r[2], r[3]) for r in ev]); R = np.array([D.radiant_local(r[2], r[3], r[4]) for r in ev]); hs, azs, hr, azr = S[:, 0], S[:, 1], R[:, 0], R[:, 1]
y2 = np.array([r[0].year for r in ev]); sp = np.array([float(np.linalg.norm(r[4])) for r in ev]); day = hs >= 0; d = np.abs((azr - azs + 180.0) % 360.0 - 180.0); good = np.where(day, d < 90, d > 90); lt2 = np.array([F.sun(r[0], r[2], r[3])[0] for r in ev]); ap = np.array([D.apex_cos(r[0], r[4]) for r in ev])
def wil(k, m): z = 1.959964; p = k / m; c = (p + z * z / (2 * m)) / (1 + z * z / m); hw = z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / (1 + z * z / m); return f'{k} of {m} = {p:.3f} ({c - hw:.3f} to {c + hw:.3f})'
print('2. the falls with a velocity, from the Sun\'s half of the compass (by day) or the opposite half (by night):')
for nm, sel in (('to 2012', y2 <= 2012), ('2013 on', y2 >= 2013)):
    print(f'   {nm} ({int(sel.sum())} falls): by day {wil(int((good & day & sel).sum()), int((day & sel).sum()))}; by night {wil(int((good & ~day & sel).sum()), int((~day & sel).sum()))}')
ne = (y2 <= 2012) & ~day; print(f'   the {int(ne.sum())} night falls to 2012: after eighteen hours {int((lt2[ne] >= 18).sum())}, before six {int((lt2[ne] < 6).sum())}; their radiants on the Earth\'s trailing side {float((ap[ne] < 0).mean()):.2f}; radiated energy at the middle {np.median([r[1] for r, q in zip(ev, ne) if q]):.1f} against {np.median([r[1] for r, q in zip(ev, (y2 >= 2013) & ~day) if q]):.1f} for the night falls of 2013 on')
# 3. the speeds: the side the Earth is going toward, and the hour
med = np.median(sp); q3 = np.percentile(sp, 75)
print(f'3. by speed (the middle {med:.1f} km/s; the fastest quarter above {q3:.1f}):')
for nm, sel in (('slower half', sp < med), ('faster half', sp >= med), ('fastest quarter', sp >= q3)):
    print(f'   {nm}: on the side the Earth is going toward {wil(int(((ap > 0) & sel).sum()), int(sel.sum()))}; fell after local noon {float((lt2[sel] >= 12).mean()):.3f}; speed at the middle {np.median(sp[sel]):.1f}; from the Sun\'s half by day or the opposite by night {float(good[sel].mean()):.3f}')
print(f'   of the radiants on the side the Earth is going toward, {float((lt2[ap > 0] < 12).mean()):.2f} fell before noon; of those on the other side, {float((lt2[ap <= 0] >= 12).mean()):.2f} after it')
print(f'   after local noon: the 363 with a velocity {wil(int((lt[hasv] >= 12).sum()), int(hasv.sum()))}; the 525 without {wil(int((lt[~hasv] >= 12).sum()), int((~hasv).sum()))}')
