# Referee: the remark in Lemma A23 (A3): 11 at ((3, 2^10); 0) at level 1, exponent 2 or 3; S_3 inside the class of three.
import sys, random
import numpy as np
sys.path.insert(0, '.')
import rk_lib as L
M = 23
rnd = random.Random(int(sys.argv[1]))
def single(p, S):
    dg = list(range(p)); rnd.shuffle(dg)
    return [dg[1 + S.index(i)] if i in S else dg[0] for i in range(M)]
for trial in range(int(sys.argv[2])):
    o = list(range(M)); rnd.shuffle(o)
    classes = [o[0:3]] + [o[3 + 2 * t:5 + 2 * t] for t in range(10)]
    variant = rnd.choice(['classes do not split at level 2', 'classes do not split at level 2', 'one class of two splits at level 2', 'the class of three splits 2+1 at level 2', 'S_3 not inside the class of three'])
    e11 = rnd.choice([2, 3])
    d1 = list(range(11)); rnd.shuffle(d1); r = [0] * M
    for t, c in enumerate(classes):
        hi = rnd.randrange(11 ** (e11 - 1))
        for i in c: r[i] = d1[t] + 11 * hi
    if variant.startswith('one class of two'):
        r[classes[4][0]] = (r[classes[4][0]] + 11) % 11 ** e11
    if variant.startswith('the class of three splits'):
        r[classes[0][2]] = (r[classes[0][2]] + 11) % 11 ** e11
    S3 = sorted(classes[0][:2]) if not variant.startswith('S_3 not') else sorted([classes[0][0], classes[1][0]])
    if variant.startswith('the class of three splits') and rnd.random() < 0.5: S3 = sorted(classes[0][1:])
    rest = [i for i in range(M) if i not in S3]; rnd.shuffle(rest)
    S5 = sorted(rest[:4]); S7 = sorted(rest[4:10])
    digs = {3: single(3, S3), 5: single(5, S5), 7: single(7, S7), 11: r}; exps = {3: 1, 5: 1, 7: 1, 11: e11}
    n, B = L.crt_build(digs, exps)
    live = L.live_levels(B, range(M), 11, e11)
    res = {}
    for a in range(1, e11 + 1):
        res[a] = set(L.bad_at(B, [(11, a), (3, 1)]).tolist())
    E3 = set(L.solve(L.rows_E(M, [(3, S3)]), M).tolist())
    bad = np.zeros(1 << 22, dtype=bool)
    for d in L.divisors(exps):
        if d: bad[L.bad_at(B, d)] = True
    count = 2 * int(bad.sum())
    line = 'modulus %d, 11^%d; %s; live levels of 11: %s; bad at 3*11^a for a = 1..%d: %s; those at a >= 2 inside E_3: %s; inside those at a = 1: %s; count (every divisor) %d = 942240 + %d' % (
        n, e11, variant, live, e11, [2 * len(res[a]) for a in res], all(res[a] <= E3 for a in res if a >= 2), all(res[a] <= res[1] for a in res if a >= 2), count, count - 942240)
    print(line)
    if variant.startswith('classes do not'):
        assert live == [1] and [2 * len(res[a]) for a in res] == [2050] + [2048] * (e11 - 1) and count == 942242
    if variant.startswith('S_3 not'):
        assert all(len(res[a]) == 0 for a in res) and count == 942240
print('ASSERTED: classes that do not split: 2050 at 3*11, 2048 at 3*11^a for every a >= 2 (a level that is not live), count 942242; S_3 not inside the class of three: none, count 942240')
