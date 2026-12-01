# run11.py -- (8,6,4) on Z_105, built for the region that my report's 5.3 (4) treats by proof: n_X = 2, n_Y = 6 from N_7 of X u Z,
# X u Y one full group with five even sizes at level 1 of 5.  Counts from the definition.
#  X u Z: at 7 a class T of six and six single elements; the six single elements are congruent modulo 5; T with one of them is (3,1,1,1,1) modulo 5
#  Y u Z: at 7 a class of four and six single elements (congruent modulo 5); the four with one of them are (1,1,1,1,1) modulo 5
import itertools, numpy as np
from chk import *
tab = t18_table(); stats = {}
cases = {
 'alpha: k_X = (2,3,1,1,1), k_Y = (2,1,1,1,1), k_Z = (4,0,0,0,0); X u Y = (4,4,2,2,2)':
   ([(0, 5), (0, 6), (1, 0), (1, 0), (1, 0), (2, 0), (3, 0), (4, 0)], [(0, 5), (0, 6), (1, 0), (2, 0), (3, 0), (4, 0)], [(0, 1), (0, 2), (0, 3), (0, 4)]),
 'beta: k_X = (3,2,1,1,1), k_Y = (3,0,1,1,1), k_Z = (3,1,0,0,0); X u Y = (6,2,2,2,2)':
   ([(0, 1), (0, 2), (0, 3), (1, 0), (1, 0), (2, 0), (3, 0), (4, 0)], [(0, 1), (0, 2), (0, 3), (2, 0), (3, 0), (4, 0)], [(0, 4), (0, 5), (0, 6), (1, 0)]),
}
for name, (X, Y, Z) in cases.items():
    C = [crt([(0, 3), (a, 5), (b, 7)]) for a, b in X] + [crt([(1, 3), (a, 5), (b, 7)]) for a, b in Y] + [crt([(2, 3), (a, 5), (b, 7)]) for a, b in Z]
    rec = check18(C, 105, tab, stats, tag=name)
    print(name, '| Z_105', C, '|', {k: rec[k] for k in ('split', 'E', 'Sp', 'sC', 'nX', 'nY', 'nZ')}, flush=True)
    # the same with the residues modulo 7 of the elements of X permuted among themselves in a few ways (keeps the sizes modulo 5)
    best = (rec['Sp'], rec['sC'], (rec['nX'], rec['nY'], rec['nZ']))
    seen = {}
    rng = np.random.default_rng(7)
    for _ in range(150):
        Xp = list(X); Yp = list(Y); Zp = list(Z)
        who = [Xp, Yp, Zp][int(rng.integers(3))]
        i = int(rng.integers(len(who))); who[i] = (who[i][0], int(rng.integers(7))) if rng.random() < 0.5 else (int(rng.integers(5)), who[i][1])
        C2 = [crt([(0, 3), (a, 5), (b, 7)]) for a, b in Xp] + [crt([(1, 3), (a, 5), (b, 7)]) for a, b in Yp] + [crt([(2, 3), (a, 5), (b, 7)]) for a, b in Zp]
        r2 = check18(C2, 105, tab, stats, tag=name + ' moved')
        k = (r2['nX'], r2['nY'], r2['nZ'])
        if r2['Sp'] > seen.get(k, -1): seen[k] = r2['Sp']
    print('   with one residue moved (150 multisets): largest |S\'| by (n_X, n_Y, n_Z):', sorted(seen.items()), flush=True)
print('failures of the text\'s clauses:', stats.get('failures', 0))
