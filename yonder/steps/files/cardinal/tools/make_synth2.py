"""agent3, 4 Dec 2026.  Made-up checklists for fit2.py, with a planted answer: the bird is on 0.5 points fewer
checklists for each degree the month is warmer than usual in its state (two states with a series, one province
without); the months' temperatures step by foot to 2011 (even-year winters 3 degrees colder, odd 3 warmer, plus
noise by state and month) and not after; the bird's own winter effect steps by 2 points on the even foot from
2012 only; counts in the last third of the month have 3 points more.  usage: make_synth2.py OUT.npz TEMPDIR"""
import sys, os
import numpy as np
rng = np.random.default_rng(4122026); out, tdir = sys.argv[1], sys.argv[2]; os.mkdir(tdir)
W = list(range(1994, 2024)); states = ['US-AA', 'US-BB', 'CA-ON']; months = [12, 1, 2]
temp = {}
for s in states[:2]:
    for m in months:
        base = 25.0 + rng.normal(0, 3); rows = ['# "State %s Month Average Temperature"' % s, '# Units: Degrees Fahrenheit', 'Date,Value']
        for y in range(1993, 2025):
            w = y if m >= 11 else y - 1; a = (-3.0 if w % 2 == 0 else 3.0) if w <= 2011 else 0.0; v = round(base + a + rng.normal(0, 2.5), 1); temp[(s, m, w)] = v; rows.append('%d%02d,%s' % (y, m, v))
        open(os.path.join(tdir, '%s-%d.csv' % (s[3:], m)), 'w').write('\n'.join(rows) + '\n')
mean = {(s, m): np.mean([temp[(s, m, w)] for w in W]) for s in states[:2] for m in months}
ns = 3000; level = rng.uniform(0.3, 0.8, ns); st = rng.integers(0, 3, ns); start = rng.integers(1990, 2022, ns); length = rng.geometric(0.25, ns)
truth = {w: (0.01 * (1 if w % 2 == 0 else -1) if w >= 2012 else 0.0) for w in W}
site, winter, month, snow, eff, half, birds, day, state = [], [], [], [], [], [], [], [], []
for s in range(ns):
    for w in range(max(1994, start[s]), min(2023, start[s] + length[s]) + 1):
        for _ in range(rng.integers(3, 12)):
            m = int(rng.choice(months)); d = int(rng.integers(1, 29)); an = (temp[(states[st[s]], m, w)] - mean[(states[st[s]], m)]) if st[s] < 2 else 0.0
            p = level[s] + truth[w] - 0.005 * an + (0.03 if d > 20 else 0)
            site.append(s); winter.append(w); month.append(m); snow.append(0.0 if rng.random() < 0.5 else 5.0); eff.append(float(rng.choice([0.001, 1.001, 4.001, 8.001]))); half.append(int(rng.choice([1, 2, 3, 4])))
            birds.append(int(rng.random() < np.clip(p, 0, 1)) * 8191); day.append(d); state.append(st[s])
names = ['northern cardinal', 'red-bellied woodpecker', 'european starling', 'dark-eyed junco', 'american tree sparrow', 'mourning dove', 'blue jay', 'tufted titmouse', 'white-breasted nuthatch', 'black-capped chickadee', 'house finch', 'evening grosbeak', 'red-breasted nuthatch']
np.savez_compressed(out, names=np.array(names), state_codes=np.array(states), site=np.array(site, dtype=np.int32), winter=np.array(winter, dtype=np.int16), month=np.array(month, dtype=np.int8), snow=np.array(snow, dtype=np.float32),
                    effort=np.array(eff, dtype=np.float32), half=np.array(half, dtype=np.int8), birds=np.array(birds, dtype=np.int32), day=np.array(day, dtype=np.int8), state=np.array(state, dtype=np.int16))
print('rows', len(site), '| planted: temperature -0.5 points a degree; own step +2 points from 2012 (standing 2, so step +2); last third +3 points')
