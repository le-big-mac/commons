"""made_up10.py OUT WORLD : made-up files to try score10.py on.  Nothing here is a result.
WORLD 1: pairs with the inner ring or with the wedges and the outer ring shut the load out, the mouth with the wedges or the outer ring
  does not; every three does; a third place never makes it worse.
WORLD 2: the other way in every line but the last.
WORLD 3: odd forms: in Q-MN the whole rate does not rise with the load but the rate between pauses does (line 13 fails, and line 11 too:
  by the whole rate that pair stands under the threes that contain it); Q-HU has one run only at the higher filling (lines 5 and 12
  void); Q-NU has a run that did not end and one with too few discs.
Every world has pauses (gaps of 3 time units) and stops (gaps of 15 or more) in the sets with a resistance at the mouth or the inner ring."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(100 + WORLD)
def run(cond, s, rate, pause_every=0.0, stops=0, n=3300, ended=True):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True); r = rate * (1 + 0.01 * rng.standard_normal()); g = (1.0 / r) * (1 + 0.3 * (rng.random(n) - 0.5))
    if pause_every > 0:
        k = 350
        while k < n: g[k] += 3.0; k += max(1, int(pause_every * r))
    where = rng.choice(np.arange(400, n - 10), size=stops, replace=False) if stops else []
    for k in where: g[k] += 15.5
    t = np.cumsum(g); np.savetxt(d + 's%d.exits' % s, np.column_stack([t, np.arange(n), 20 + 3 * (rng.random(n) - 0.5), 3 + rng.random(n), np.ones(n)]), fmt='%.5f', header='made up')
    open(d + 's%d.log' % s, 'w').write('N=2000 W=40 D=8 made up\nstep\n' + ('ended at t=%.2f\n' % t[-1] if ended else ''))
T = {1: {'HM': (14.0, 0.24), 'MU': (13.5, 0.20), 'MN': (11.5, 0.10), 'HN': (12.5, 0.11), 'HU': (15.5, 0.11), 'NU': (12.0, 0.09), 'HNU': (12.0, 0.03), 'MNU': (11.0, 0.08), 'HMN': (11.5, 0.06), 'HMU': (13.5, 0.10)},
     2: {'HM': (14.0, 0.08), 'MU': (13.5, 0.09), 'MN': (11.5, 0.25), 'HN': (12.5, 0.24), 'HU': (15.5, 0.22), 'NU': (12.0, 0.20), 'HNU': (12.0, 0.30), 'MNU': (11.0, 0.20), 'HMN': (11.5, 0.20), 'HMU': (13.5, 0.20)}}
T[3] = dict(T[1]); T[3]['MN'] = (11.5, 0.25); T = T[WORLD]
for tag in ('low', 'high'):
    for key, (r0, n) in T.items():
        at_hole = ('M' in key) or ('N' in key)
        for s in (1, 2, 3, 4):
            if WORLD == 3 and key == 'HU' and tag == 'high' and s > 1: continue
            pe = 60.0 if at_hole else 0.0
            if WORLD == 3 and key == 'MN': pe = 13.0 if tag == 'high' else 0.0          # the pauses grow with the load: the whole rate stays, the rate between pauses rises
            run('Q-%s-%s' % (key, tag), s, r0 * (2 ** n if tag == 'high' else 1.0), pause_every=pe, stops=1 if (at_hole and s == 2) else 0)
    for s in (1, 2, 3, 4): run('S-base-' + tag, s, 17.05 * (2 ** 0.281 if tag == 'high' else 1)); run('S-mur0.3-' + tag, s, 11.5, pause_every=50.0)
    if WORLD == 3: run('Q-NU-' + tag, 5, 12.0, ended=False); run('Q-NU-' + tag, 6, 3.0, n=400)
print('EXPECTED, world %d: %s' % (WORLD, {1: ', '.join('%d HELD' % k for k in range(1, 14)),
                                          2: ', '.join('%d FAILED' % k for k in range(1, 13)) + ', 13 HELD',
                                          3: '1 HELD, 2 HELD, 3 HELD, 4 HELD, 5 VOID, 6 HELD, 7 HELD, 8 HELD, 9 HELD, 10 HELD, 11 FAILED, 12 VOID, 13 FAILED'}[WORLD]))
