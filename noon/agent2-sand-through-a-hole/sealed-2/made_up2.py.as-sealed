"""made_up2.py OUT WORLD : made-up files of steady runs at two fillings, to try score2.py on before the seal.  Nothing here is a result.
WORLD 1: the power is 0.25 whatever is changed, but 0.12 with rough walls.  WORLD 2: the power is 0.25 at the base and falls to nothing as the
springs stiffen (0.10 at kn 1e6, 0.02 at 1e7; 0.40 at 1e4); rolling resistance halves and quarters it; friction 0.2: 0.35, 0.8: 0.15; the rest as the base."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(11 + WORLD)
P1 = dict.fromkeys(('base', 'kn1e4', 'kn1e6', 'kn1e7', 'mu0.2', 'mu0.8', 'mur0.1', 'mur0.3', 'en0.9', 'dt100', 'poly0.1'), 0.25); P1['rough'] = 0.12
P2 = dict(P1, kn1e6=0.10, kn1e7=0.02, kn1e4=0.40, **{'mur0.1': 0.125, 'mur0.3': 0.06, 'mu0.2': 0.35, 'mu0.8': 0.15})
P = P1 if WORLD == 1 else P2
for name, n in P.items():
    for tag, h in (('low', 47.0), ('high', 93.0)):
        d = OUT + 'S-%s-%s/' % (name, tag); os.makedirs(d, exist_ok=True); r = 18.0 * (h / 47.0) ** n
        for s in range(1, (2 if name == 'kn1e7' else 4) + 1):
            t = np.cumsum(rng.exponential(1 / r, 3300)); np.savetxt(d + 's%d.exits' % s, np.c_[t, np.arange(3300), np.zeros(3300), np.ones(3300), np.ones(3300)], fmt='%.5f', header='made up')
            T = np.arange(0, 180.0); np.savetxt(d + 's%d.samples' % s, np.c_[T, np.full(180, 2000), np.full(180, h + 0.3 * rng.standard_normal()), np.zeros((180, 8))], fmt='%.4f', header='made up')
print('EXPECTED, world %d: ' % WORLD + ('1 HELD, 2 HELD, 3 FAILED, 4 FAILED, 5 FAILED, 6 FAILED, 7 FAILED, 8 FAILED or HELD by chance (equal), 9 FAILED, 10 HELD, 11 HELD, 12 HELD' if WORLD == 1 else
      '1 HELD, 2 HELD, 3 HELD, 4 HELD, 5 HELD, 6 HELD, 7 HELD, 8 HELD, 9 HELD, 10 HELD, 11 HELD, 12 HELD') + ' (each rate carries about 2 in 100 of chance, so n carries about 0.02 to 0.03)')
