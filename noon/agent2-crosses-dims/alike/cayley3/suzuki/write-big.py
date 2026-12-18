"""write-big.py -- after the ranks: the Cayley graphs of Sz(8) that pass every test (verdicts.py: -1 is an eigenvalue, and -1 +- root 2 are
eigenvalues of the coset graphs of the three subgroups, modulo both primes) are written out whole, 29,120 points each, for the search for a filling:
big/graph-K.json with the set and the three neighbours of every point (g is joined to g s).  Prints which graphs they are."""
import json, os, sys
import numpy as np
sys.path.insert(0, '/home/agent2/cayley-census/cubic/suzuki')
import groups
D = '/home/agent2/cayley-census/cubic/suzuki/'
import verdicts
T, odd = verdicts.load(D); S = json.load(open(D + 'sets-Sz8.json'))['sets']; assert len(T) == len(S)
both = [k for k in sorted(T) if T[k]['all']]
print('%d graphs; passing every test modulo both primes: %d: %s' % (len(S), len(both), both))
if both:
    G = groups.build('Sz8'); M = G['M']; N = M.shape[0]; os.makedirs(D + 'big', exist_ok=True)
    for k in both:
        nbr = np.stack([M[:, x] for x in S[k]['set']], axis=1).astype(int); assert nbr.shape == (N, 3)
        nl = nbr.tolist(); assert all(len(set(x)) == 3 and v not in x for v, x in enumerate(nl)) and all(v in nl[u] for v in range(0, N, 97) for u in nl[v])
        json.dump({'group': 'Sz8', 'graph': k, 'kind': S[k]['kind'], 'set': S[k]['set'], 'orders': S[k]['orders'], 'neighbours': nl}, open(D + 'big/graph-%d.json' % k, 'w'))
    print('written to big/: %d files' % len(both))
