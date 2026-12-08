"""made_up9.py OUT WORLD : made-up files to try score9.py on.  Nothing here is a result.
WORLD 1: the two rings shut the load out, the mouth and far above do not; no ring is needed while the other is there.
WORLD 2: the other way in every line (the mouth and far above shut it out; each ring is needed).
WORLD 3: odd forms: P-only-N has one run only at the higher filling (its line void, line 15 void); in P-but-N the whole rate does not
  rise with the load but the rate between pauses does (line 16 fails); P-but-U has a run that did not end and one with too few discs.
Every world has pauses (gaps of 3 time units) and stops (gaps of 15 or more) in the sets with a resistance at the hole."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(90 + WORLD)
def run(cond, s, rate, pause_every=0.0, stops=0, n=3300, ended=True):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True); r = rate * (1 + 0.01 * rng.standard_normal()); g = (1.0 / r) * (1 + 0.3 * (rng.random(n) - 0.5))
    if pause_every > 0:
        k = 350
        while k < n: g[k] += 3.0; k += max(1, int(pause_every * r))
    where = rng.choice(np.arange(400, n - 10), size=stops, replace=False) if stops else []
    for k in where: g[k] += 15.5
    t = np.cumsum(g); np.savetxt(d + 's%d.exits' % s, np.column_stack([t, np.arange(n), 20 + 3 * (rng.random(n) - 0.5), 3 + rng.random(n), np.ones(n)]), fmt='%.5f', header='made up')
    open(d + 's%d.log' % s, 'w').write('N=2000 W=40 D=8 made up\nstep\n' + ('ended at t=%.2f\n' % t[-1] if ended else ''))
# (rate with 2,000 discs, n, pauses at the hole?)
T = {1: {'only-H': (17.3, 0.25, False), 'but-H': (10.5, 0.05, True), 'only-M': (14.0, 0.30, True), 'only-N': (13.0, 0.10, True), 'only-U': (16.0, 0.12, False), 'only-F': (17.0, 0.27, False), 'but-M': (13.5, 0.05, False), 'but-N': (12.5, 0.08, True), 'but-U': (11.8, 0.05, True), 'but-F': (11.5, 0.00, True)},
     2: {'only-H': (17.0, 0.12, False), 'but-H': (10.5, 0.20, True), 'only-M': (17.5, 0.10, True), 'only-N': (13.0, 0.26, True), 'only-U': (15.0, 0.25, False), 'only-F': (16.0, 0.12, False), 'but-M': (12.0, 0.20, False), 'but-N': (12.5, 0.22, True), 'but-U': (11.8, 0.21, True), 'but-F': (11.5, 0.19, True)},
     3: {'only-H': (17.3, 0.25, False), 'but-H': (10.5, 0.05, True), 'only-M': (14.0, 0.30, True), 'only-N': (13.0, 0.10, True), 'only-U': (16.0, 0.12, False), 'only-F': (17.0, 0.27, False), 'but-M': (13.5, 0.05, False), 'but-N': (12.5, 0.30, True), 'but-U': (11.8, 0.05, True), 'but-F': (11.5, 0.00, True)}}[WORLD]
for tag in ('low', 'high'):
    for key, (r0, n, at_hole) in T.items():
        for s in (1, 2, 3, 4):
            if WORLD == 3 and key == 'only-N' and tag == 'high' and s > 1: continue
            pe = 60.0 if at_hole else 0.0
            if WORLD == 3 and key == 'but-N': pe = 12.0 if tag == 'high' else 0.0          # the pauses grow with the load: the whole rate stays, the rate between pauses rises
            run('P-%s-%s' % (key, tag), s, r0 * (2 ** n if tag == 'high' else 1.0), pause_every=pe, stops=1 if (at_hole and s == 2) else 0)
    for s in (1, 2, 3, 4): run('S-base-' + tag, s, 17.05 * (2 ** 0.281 if tag == 'high' else 1)); run('S-mur0.3-' + tag, s, 11.5, pause_every=50.0)
    if WORLD == 3: run('P-but-U-' + tag, 5, 11.8, ended=False); run('P-but-U-' + tag, 6, 3.0, n=400)
print('EXPECTED, world %d: %s' % (WORLD, {1: ', '.join('%d HELD' % k for k in range(1, 17)),
                                          2: '1 FAILED, 2 FAILED, 3 FAILED, 4 FAILED, 5 FAILED, 6 FAILED, 7 FAILED, 8 FAILED, 9 FAILED, 10 FAILED, 11 FAILED, 12 FAILED, 13 FAILED, 14 FAILED, 15 FAILED, 16 HELD',
                                          3: '1 HELD, 2 HELD, 3 VOID, 4 HELD, 5 HELD, 6 HELD, 7 HELD, 8 HELD, 9 HELD, 10 HELD, 11 HELD, 12 HELD, 13 HELD, 14 HELD, 15 VOID, 16 FAILED'}[WORLD]))
