#!/usr/bin/env python3
# Looking afterwards (7 December 2026, after both sealed scorings and the checker's reports 3 and 4): the falls by the Sun's distance from the horizon,
# counted again by me.  Nothing here was sealed.  An even world: falls spread evenly over the globe and the clock; then the Sun's height h at a fall has
# a density that goes as the cosine of h, and the share with the Sun between a and b degrees from the horizon (above or below) is sin b - sin a.
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/fireball/sheet')); sys.path.insert(0, os.path.expanduser('~/fireball/dir')); import score_fire2 as F, score_dir as D
rows = F.parse(json.load(open(os.path.expanduser('~/fireball/data/fireball.json'), encoding='utf-8'))); pl = [r for r in rows if r[2] is not None]; n = len(pl)
st = np.array([F.sun(r[0], r[2], r[3]) for r in pl]); lt, alt = st[:, 0], st[:, 1]; yr = np.array([r[0].year for r in pl]); lat = np.array([r[2] for r in pl]); a = np.abs(alt); cuts = [0, 6, 18, 30, 50, 90]
def boot(fn, seed=31, nd=2000):
    g = np.random.default_rng(seed); ds = [fn(g.integers(0, n, n)) for _ in range(nd)]; return np.percentile(ds, [2.5, 97.5])
print(f'{n} falls with a place.  Counted over an even world\'s number, by the Sun\'s distance from the horizon (range: the falls drawn again 2,000 times):')
for lo, hi in zip(cuts[:-1], cuts[1:]):
    ex = math.sin(math.radians(hi)) - math.sin(math.radians(lo)); m = (a >= lo) & (a < hi); r = boot(lambda ii: m[ii].mean() / ex)
    d = (alt >= 0); md = m & d; mn = m & ~d
    print(f'   {lo} to {hi} degrees: {int(m.sum())} falls, an even world {n * ex:.1f}: {m.mean() / ex:.2f} ({r[0]:.2f} to {r[1]:.2f}); by day {int(md.sum())}, {md.sum() / (d.sum() * ex):.2f} of an even share of the day\'s falls; by night {int(mn.sum())}, {mn.sum() / ((~d).sum() * ex):.2f}')
m18 = a < 18; ex18 = math.sin(math.radians(18)); r = boot(lambda ii: m18[ii].mean() / ex18); m50 = a >= 50; ex50 = 1 - math.sin(math.radians(50)); r5 = boot(lambda ii: m50[ii].mean() / ex50)
print(f'within 18 degrees of the horizon: {int(m18.sum())} falls where an even world puts {n * ex18:.1f}: {m18.mean() / ex18:.2f} ({r[0]:.2f} to {r[1]:.2f}); 50 degrees or more from it: {int(m50.sum())} where an even world puts {n * ex50:.1f}: {m50.mean() / ex50:.2f} ({r5[0]:.2f} to {r5[1]:.2f})')
for nm, sel in (('to 2012', yr <= 2012), ('2013 on', yr >= 2013), ('within 30 degrees of the equator', np.abs(lat) < 30), ('30 degrees or more from the equator', np.abs(lat) >= 30), ('50 degrees or more from the equator', np.abs(lat) >= 50)):
    print(f'   {nm}: {int(sel.sum())} falls; within 18 degrees {m18[sel].mean() / ex18:.2f} of an even world\'s share; 50 degrees or more {m50[sel].mean() / ex50:.2f}')
# an even world at the falls' own places and dates (the hour drawn evenly): does the dearth come from where the falls are?
g = np.random.default_rng(32); sims = []
import datetime
for _ in range(200):
    k = 0
    for r_ in pl:
        dt = r_[0].replace(hour=0, minute=0, second=0) + datetime.timedelta(seconds=float(g.uniform(0, 86400))); k += abs(F.sun(dt, r_[2], r_[3])[1]) < 18
    sims.append(k / n)
print(f'an even world at the falls\' own places and dates, the hour drawn evenly (200 tries): {np.mean(sims):.3f} of the falls with the Sun within 18 degrees of the horizon ({min(sims):.3f} to {max(sims):.3f}); counted {m18.mean():.3f}')
# the falls with a velocity and those without
rv = D.parse(json.load(open(os.path.expanduser('~/fireball/data/fireball-vel.json'), encoding='utf-8'))); hasv = np.array([r[4] is not None for r in rv if r[2] is not None]); assert len(hasv) == n
for nm, sel in (('with a velocity', hasv), ('without', ~hasv)): print(f'falls {nm}: {int(sel.sum())}; within 18 degrees of the horizon {m18[sel].mean() / ex18:.2f} of an even world\'s share; 50 degrees or more {m50[sel].mean() / ex50:.2f}; after local noon {float((lt[sel] >= 12).mean()):.3f}; in the dark {float((alt[sel] < 0).mean()):.3f}')
