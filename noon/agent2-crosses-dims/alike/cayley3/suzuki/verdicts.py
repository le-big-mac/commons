"""verdicts.py -- what the ranks say of each Cayley graph of Sz(8); used by the scorer, by write-big.py and by collect-big.py.

load(FOLDER) reads ranks-Sz8-SPEC.pJ.out for SPEC in h13 (the cosets of a subgroup of order 13: the same eigenvalues as the Cayley graph, if
every irreducible representation has a vector fixed by it), c2 (a Sylow 2-subgroup, 64 elements), n13 (the normaliser of the subgroup of
order 13, 52 elements), n5 (the normaliser of a subgroup of order 5, 20 elements) and J = 1, 2 (two primes).  A rank counts as short only
when it is short modulo BOTH primes.  For each graph:
  minus1   A + I is short on h13: -1 is an eigenvalue
  roots    A^2 + 2A - I is short on h13: -1 + root 2 and -1 - root 2 are eigenvalues
  c2, n13, n5   A^2 + 2A - I is short on that coset graph (a filled Cayley graph must have it short on all three: see graphs.py)
  all      minus1 and c2 and n13 and n5 (then roots holds too, since a coset graph's eigenvalues are the Cayley graph's)
Returns None if a file is missing; names the graphs on which the two primes disagree."""
import os
SPECS = ('h13', 'c2', 'n13', 'n5')
def read(path):
    R = {}
    for l in open(path):
        k, n, r1, r2 = map(int, l.split()); assert k not in R and r1 <= n and r2 <= n; R[k] = (r1 < n, r2 < n)
    assert sorted(R) == list(range(len(R))), path + ': not every graph once'; return R
def load(F):
    T = {}
    for sp in SPECS:
        for j in (1, 2):
            p = F + 'ranks-Sz8-%s.p%d.out' % (sp, j)
            if not os.path.exists(p): return None
            T[(sp, j)] = read(p)
    N = len(T[('h13', 1)]); assert all(len(t) == N for t in T.values()); V = {}; odd = []
    for k in range(N):
        if any(T[(sp, 1)][k] != T[(sp, 2)][k] for sp in SPECS): odd.append(k)
        short = lambda sp, col: T[(sp, 1)][k][col] and T[(sp, 2)][k][col]
        v = {'minus1': short('h13', 0), 'roots': short('h13', 1), 'c2': short('c2', 1), 'n13': short('n13', 1), 'n5': short('n5', 1)}
        v['all'] = v['minus1'] and v['c2'] and v['n13'] and v['n5']; V[k] = v
    return V, odd
