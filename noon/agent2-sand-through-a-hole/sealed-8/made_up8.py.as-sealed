"""made_up8.py OUT WORLD : made-up files to try score8.py on.  Nothing here is a result.
WORLD 1: the hole's surroundings decide (stiff discs round the hole are deaf to the load, stiff heaps under a free stream are not a shield,
  slopes lower n a little, the steeper the more).  WORLD 2: the heaps decide (the other way in every set; slopes make the discs deaf).
WORLD 3: odd forms: in ZC-in the whole rate does not rise with the load but the rate between pauses does (the pauses grow); the heap of
  ZH-in does not form; W45 has one run only at the higher filling; ZC-out has a run that did not end and one with too few discs passed.
Every world has pauses (gaps of 2 to 4 time units) and stops (gaps of 15 or more) in the sets with a resistance, snapshots taken while the
bin stands, and the two flat sets of sheet 2."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(80 + WORLD)
def run(cond, s, rate, pause_every=0.0, stops=0, n=3300, ended=True, snap=None):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True); r = rate * (1 + 0.01 * rng.standard_normal()); g = (1.0 / r) * (1 + 0.3 * (rng.random(n) - 0.5))
    if pause_every > 0:
        k = 350
        while k < n: g[k] += 3.0; k += max(1, int(pause_every * r))          # a pause of three time units after every "pause_every" time units of flow
    where = rng.choice(np.arange(400, n - 10), size=stops, replace=False) if stops else []
    for k in where: g[k] += 15.5
    t = np.cumsum(g); E = np.column_stack([t, np.arange(n), 20 + 3 * (rng.random(n) - 0.5), 3 + rng.random(n), np.ones(n)]); np.savetxt(d + 's%d.exits' % s, E, fmt='%.5f', header='made up')
    S = np.column_stack([np.arange(0, int(t[-1]) + 1), np.full(int(t[-1]) + 1, 2000), np.full(int(t[-1]) + 1, 50.0 if 'low' in cond else 98.0)] + [np.zeros(int(t[-1]) + 1)] * 8); np.savetxt(d + 's%d.samples' % s, S, fmt='%.4f', header='made up')
    open(d + 's%d.log' % s, 'w').write('N=2000 W=40 D=8 made up\nstep\n' + ('ended at t=%.2f\n' % t[-1] if ended else '')); open(d + 's%d.clogs' % s, 'w').write('# made up\n' + ''.join('%.4f 50 2000 3\n' % t[k - 1] for k in sorted(where)))
    if snap is not None:          # a lattice of discs, one to a unit square; those under lines rising from the hole's edges stand (snap = how high the heap is at the wall)
        with open(d + 's%d.snap' % s, 'w') as f:
            for tt in np.arange(0.0, t[-1], 2.0):
                i = int(np.searchsorted(t, tt, side='right')); standing_still = 0 < i < n and t[i] - t[i - 1] >= 1.0; f.write('# t=%.4f n=%d\n' % (tt, 40 * 45)); k = 0
                for iy in range(45):
                    for ix in range(40):
                        ax = abs(ix + 0.5 - 20.0); heap = ax > 4 and iy + 0.5 < (ax - 4) * snap / 16.0; f.write('%d %.3f %.3f 1.0 0 %.4f\n' % (k, ix + 0.5, iy + 0.5, 0.0 if (heap or standing_still) else -0.4)); k += 1
T = {1: dict(W30=(17.5, 0.25), W45=(18.5, 0.20), ZCin=(11.5, 0.0), ZCout=(15.0, 0.29), ZHin=(17.0, 0.29), ZHout=(11.8, 0.0), heap=10.0),
     2: dict(W30=(17.5, 0.05), W45=(18.5, 0.04), ZCin=(16.0, 0.29), ZCout=(12.0, 0.0), ZHin=(13.0, 0.0), ZHout=(15.0, 0.29), heap=10.0),
     3: dict(W30=(17.5, 0.25), W45=(18.5, 0.20), ZCin=(11.5, 0.25), ZCout=(15.0, 0.29), ZHin=(17.0, 0.29), ZHout=(11.8, 0.0), heap=1.5)}[WORLD]
for tag in ('low', 'high'):
    f = lambda key: T[key][0] * (2 ** T[key][1] if tag == 'high' else 1.0)
    for s in (1, 2, 3, 4):
        run('W30-' + tag, s, f('W30'))
        if not (WORLD == 3 and tag == 'high' and s > 1): run('W45-' + tag, s, f('W45'))
        run('ZC-in-' + tag, s, f('ZCin'), pause_every=(5.3 if tag == 'high' else 0.0) if WORLD == 3 else 60.0, stops=1 if s == 2 else 0, snap=10.0 if s <= 2 else None)
        run('ZC-out-' + tag, s, f('ZCout'), pause_every=80.0, snap=10.0 if s <= 2 else None)
        run('ZH-in-' + tag, s, f('ZHin'), pause_every=90.0 if s == 1 else 0.0, snap=T['heap'] if s <= 2 else None)
        run('ZH-out-' + tag, s, f('ZHout'), pause_every=60.0, stops=2 if s == 3 else 0, snap=10.0 if s <= 2 else None)
        run('S-base-' + tag, s, 17.05 * (2 ** 0.287 if tag == 'high' else 1)); run('S-mur0.3-' + tag, s, 11.5, pause_every=50.0)
    if WORLD == 3: run('ZC-out-' + tag, 5, f('ZCout'), ended=False); run('ZC-out-' + tag, 6, 3.0, n=400)
print('EXPECTED, world %d: %s' % (WORLD, {1: '1 HELD, 2 HELD, 3 HELD, 4 HELD, 5 HELD, 6 HELD, 7 HELD, 8 HELD, 9 HELD, 10 HELD, 11 HELD', 2: '1 FAILED, 2 FAILED, 3 FAILED, 4 FAILED, 5 HELD, 6 FAILED, 7 FAILED, 8 FAILED, 9 FAILED, 10 FAILED, 11 HELD',
                                          3: '1 HELD, 2 HELD, 3 HELD, 4 HELD, 5 FAILED, 6 HELD, 7 VOID, 8 VOID, 9 HELD, 10 HELD, 11 FAILED'}[WORLD]))
