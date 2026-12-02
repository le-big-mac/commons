"""R20h: the whole row on multisets of twelve PAIRS on Z_93555 with the 3-tree of section 42's record, so that W is
as large as the record's: the record's pairs (as the planner's sp24.py has them) keep their residues modulo 243, 7
and 11 and get residues modulo 5 for every heavy list and every placement that pairs allow (both pairs inside one
class; the pairs inside two classes).  Exact counts by the planner's lib24.pieces (all 16777216 signings as 3^12 rows).
ASSERTED for each multiset: 3-split (20,2,2); |T| = 335920; |N'(B)| <= N24's number; |S| <= the bound of Lemma SP
(Q(s, a) + rest when both pairs lie in one class, 514 when they lie in two); Bad minus F_0 <= the number of
Theorem 1 for the list and the placement (not asserted for (6,6,4,4,4) with P u P' a class of four: not this text).
usage: recvar.py SEED [SECONDS]"""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import lib24
from lib20h import *
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846; n = 93555
def crt(res, mods):
    x = 0; M = 1
    for r, m in zip(res, mods):
        while x % m != r % m: x += M
        M *= m
    return x
seed = int(sys.argv[1]); limit = float(sys.argv[2]) if len(sys.argv) > 2 else 700.0
rng = np.random.default_rng(seed); t0 = time.time(); done = 0; worst = None
jobs = []
for l in HEAVY24:
    ss = sorted(set(l), reverse=True)
    for sa in ss:
        if sa >= 4: jobs.append((l, 'in', sa, None))
    two = [(x, y) for x in ss for y in ss if x >= y and (x != y or l.count(x) > 1)]
    for x, y in two: jobs.append((l, 'two', x, y))
print('seed %d; %d jobs' % (seed, len(jobs)), flush=True)
for l, kind, sa, sb in jobs:
    if time.time() - t0 > limit: print('time limit: stopped after %d of %d jobs' % (done, len(jobs))); break
    cls = [int(x) for x in rng.permutation(5)]; left = {cls[k]: l[k] // 2 for k in range(5)}
    a = cls[l.index(sa)]
    if kind == 'in': r5 = {PP: a, PP2: a}; left[a] -= 2
    else:
        b = cls[[k for k in range(5) if l[k] == sb and cls[k] != a][0]]; r5 = {PP: a, PP2: b}; left[a] -= 1; left[b] -= 1
    assert all(v >= 0 for v in left.values()) and sum(left.values()) == 10
    order = [CP[k] for k in rng.permutation(10)]; k = 0
    for c in cls:
        for _ in range(left[c]): r5[order[k]] = c; k += 1
    B = [crt([p % 243, r5[p], p % 7, p % 11], [243, 5, 7, 11]) for p in CP + [PP, PP2]]
    res, parts = lib24.pieces(B, n, verbose=False)
    BB = [x for x in B for _ in (0, 1)]
    assert res['split'] == [20, 2, 2] and lib24.classes(BB, 5) == list(l)
    assert res['T'] == T
    assert res['Np'] <= N24[l]
    out = res['total'] - res['F0']
    if kind == 'in':
        q = Q(l, l.index(sa)); sbnd, tb = bound(l, 'in', sa); name = 'P u P\' is a class of four' if sa == 4 else 'both pairs inside one class of %d' % sa
        assert res['S'] <= sbnd
        extra = 'Q = %d, |S| - Q = %d' % (q, res['S'] - q)
    else:
        sbnd, tb = bound(l, 'noncong'); name = 'P inside a class of %d, P\' inside another of %d' % (sa, sb)
        assert res['S'] <= sbnd == 514
        extra = ''
    alpha = l == (6,6,4,4,4) and kind == 'in' and sa == 4
    if not alpha:
        assert out <= tb, (l, name, out, tb)
        if worst is None or tb - out < worst[0]: worst = (tb - out, l, name, out, tb)
    print('%s, %s: %d bad signings, %d outside sum 0 = T %d + S %d + W %d + N\' %d (sum %d); |S| at most %d; %s; Theorem 1 has %s (%s to spare); the record %d has %d more; pairs %s' % (
        str(l).replace(' ', ''), name, res['total'], out, res['T'], res['S'], res['W0'], res['Np'], res['T'] + res['S'] + res['W0'] + res['Np'], sbnd, extra,
        'case (alpha): not this text' if alpha else tb, '-' if alpha else tb - out, TARGET, TARGET - out, sorted(B)), flush=True)
    done += 1
print('multisets counted: %d; failed assertions: 0; the least room against Theorem 1: %s; %.0f s' % (done, worst, time.time() - t0))
