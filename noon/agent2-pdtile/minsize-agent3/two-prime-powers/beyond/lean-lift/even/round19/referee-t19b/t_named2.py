# t_named2.py -- referee: (1) the divisors of Theorem 2's list on the brief's multiset, set by set, from the definition;
# (2) the author's multiset with |Z_11| = 278 recounted; (3) the numbers of (structure, placement) pairs of Lemma Z's
# "Given" line counted by my own enumeration.
import numpy as np
from itertools import product
import rt19 as R
import chk19
import zmine

B0 = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830,
      3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
N0 = 4849845
st = R.read(B0, N0)
S, Q = st['S'], st['Q']
f = R.factor(N0)
bad = {}
for d, fd in R.divisors(f):
    idx = R.bad_at(B0, d, fd)
    if len(idx):
        bad[d] = set(int(i) for i in idx)
print('the brief\'s multiset on Z_%d: the divisors at which some signing is bad, with the number of signings bad there (both signs):' % N0)
print('   ', {d: 2 * len(s) for d, s in sorted(bad.items())})
E, disj = R.W_model(S)
exp = {3: set(np.flatnonzero(E[3]).tolist()), 5: set(np.flatnonzero(E[5]).tolist()), 7: set(np.flatnonzero(E[7]).tolist()),
       105: set(np.flatnonzero(E[357]).tolist())}
for q, pair_d in ((11, 165), (13, 195), (17, None), (19, None)):
    parts = R.Zq_parts(Q[q], S)
    e0, e35 = set(), set()
    for (P, v, e), s in parts.items():
        if P == ():
            e0 |= s
        elif P == (3, 5):
            e35 |= s
        else:
            raise AssertionError(('another P is admissible', q, P))
    exp[q] = e0
    if pair_d:
        exp[pair_d] = e35
    else:
        assert not e35
assert set(bad) == set(exp), (sorted(bad), sorted(exp))
for d in sorted(exp):
    assert bad[d] == exp[d], d
print('    ASSERTED: these are exactly the divisors 3, 5, 7, 105, 11, 165, 13, 195, 17, 19, and the set of the signings bad at each is E_3, E_5, E_7, E_357, F_11(empty), F_11({3,5}), F_13(empty), F_13({3,5}), F_17(empty), the two constant signings')
print('    sizes: ', {d: 2 * len(exp[d]) for d in sorted(exp)}, ' sum with multiplicity:', sum(2 * len(s) for s in exp.values()),
      ' different:', 2 * len(set().union(*exp.values())))
inter = {}
ds = sorted(exp)
for i in range(len(ds)):
    for j in range(i + 1, len(ds)):
        c = exp[ds[i]] & exp[ds[j]]
        if c:
            inter[(ds[i], ds[j])] = 2 * len(c)
print('    pairs of these sets with common signings:', inter)

B1 = [38880715, 55187635, 11024635, 51112270, 16082488, 54102775, 14657320, 19265602, 31557910, 52743541, 26624305, 9961945,
      12758815, 13589404, 2973535, 41388745, 31162690, 20466725, 39675915]
N1 = 56411355
rec = chk19.check(B1, N1)
print('the author\'s multiset on Z_%d = %s: %d bad signings; |Z_q| = %s; pairwise disjoint: %s; by the least divisor: %s'
      % (N1, R.factor(N1), rec['count'], rec['Z'], rec['disj'], dict(sorted(rec['least'].items()))))
assert rec['count'] == 65270 and rec['Z'] == {11: 278, 13: 70, 17: 6, 19: 0}

for q in (11, 13, 17, 19):
    n = 0
    for (k, T, U) in zmine.structures(q):
        if any(u == 1 for u in U):
            continue
        sizes = list(T) + list(U)
        for pl in product([None] + list(range(len(sizes))), repeat=3):
            if all(sum(sz for p, sz in zip(pl, (2, 4, 6)) if p == j) <= sizes[j] for j in range(len(sizes))):
                n += 1
    print('q = %d: (structure, placement of S_3, S_5, S_7 as disjoint sets, pieces told apart by their index) pairs: %d' % (q, n))
