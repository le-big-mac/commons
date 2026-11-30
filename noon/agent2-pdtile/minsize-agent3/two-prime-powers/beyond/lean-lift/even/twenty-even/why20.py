"""agent3, 30 November 2026.  A second count, by my own bad-set program, of what the reader of section 36's numbers gave as
the reason why ONE element lifts each of the 210 placements with 219190 to Z_5670 with twice the count.
Each pair of a multiset of ten pairs has c = 1, 0 or -1 (half the sum of its two signs).  Moving one element of a pair to
the other parity twists a signing by one step of that pair's c.  The LABEL of a signing: its c on the two pairs that lie
alone in their classes modulo 3; its TOTAL: the sum of the ten c.  For each of the 210 placements (read from
even_lift20-family.out): the bad signings exactly (rows t in {-1,0,1}^10, integer reduction modulo the cyclotomic
polynomial at every divisor of 2835), each with the least divisor at which it is bad; then the totals that occur under each
label, with the least divisors.  The claim tested: under no label do two totals of bad signings lie one step apart.
usage: why20.py FAMILY_OUT"""
import sys, re, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
import numpy as np
from eng import redmat, divisors
L = 2835; K = 10
T = np.array(list(itertools.product((-1, 0, 1), repeat=K)), dtype=np.int64)
WT = (2 ** (T == 0).sum(axis=1)).astype(np.int64); assert int(WT.sum()) == 1 << 20
TOT = T.sum(axis=1)
DIV = divisors(L); RED = {d: redmat(d) for d in DIV}
rows = [re.match(r'placement ([0-9,]+): 219190 on Z_2835: pairs at \[([0-9, ]+)\]', l) for l in open(sys.argv[1])]
rows = [(m.group(1), [int(x) for x in m.group(2).split(',')]) for m in rows if m]
assert len(rows) == 210, len(rows)
table = {}          # (kind of label, total * sign) -> set of least divisors ; kinds: 'uu', '00', 'u0', 'u-u'
worst = 0; steps = 0
for lab, B in rows:
    r3 = [b % 3 for b in B]; lone = [i for i in range(K) if r3.count(r3[i]) == 1]; assert len(lone) == 2, (lab, r3)
    least = np.zeros(len(T), dtype=np.int64)
    for d in DIV:
        M = np.array(RED[d], dtype=np.int64)            # row b mod d of the reduction matrix
        v = T @ M[[b % d for b in B]]
        bad = ~v.any(axis=1)
        least[bad & (least == 0)] = d
    assert int(WT[least > 0].sum()) == 219190, (lab, int(WT[least > 0].sum()))
    a, b = T[:, lone[0]], T[:, lone[1]]
    seen = {}
    for i in np.nonzero(least > 0)[0]:
        x, y, t, d = int(a[i]), int(b[i]), int(TOT[i]), int(least[i])
        if x == y and x != 0: kind, s = 'uu', x
        elif x == 0 and y == 0: kind, s = '00', 1
        elif x == -y: kind, s = 'u-u', 1
        else: kind, s = 'u0', (x or y)
        key = (kind, t * s if kind in ('uu', 'u0') else abs(t))
        table.setdefault(key, set()).add(d)
        seen.setdefault((x, y), set()).add(t)
    for (x, y), ts in seen.items():
        for t in ts:
            if t + 1 in ts: steps += 1
print('placements read:', len(rows), '; each has 219190 bad signings by this count')
for kind, name in (('uu', 'label (u, u), u = +1 or -1: totals times u'), ('00', 'label (0, 0): totals up to sign'), ('u0', 'label (u, 0) or (0, u): totals times u'), ('u-u', 'label (u, -u): totals up to sign')):
    print(name)
    for (k, t) in sorted(x for x in table if x[0] == kind):
        print('   total %3d: least divisors %s' % (t, sorted(table[(k, t)])))
print('pairs of totals of bad signings one step apart under one label, over the 210 placements:', steps)
