"""R20h: two more families for sptest.analyse (the same assertions; see the head of sptest.py).
 ten17   a class of ten in A WITH a signing of Exc(A) that is not bad at 5^i.  U22's named multiset A on Z_2975 =
         Z_(25*7*17) (list (10,4,4,2,2) at 5; two signings of Exc(A) with the minimal divisors 25 and 119; read here from
         round24b/u22/named-100.out, not typed) with two of its elements as P, the twenty others as C, and P' congruent to
         P modulo 25 and modulo 119, straight or crosswise, on Z_8925: every two elements of one class modulo 5 (then B is
         heavy: (10,4,4,4,2) with P u P' a class of four, (10,6,4,2,2) with both pairs in the six, or (12,4,4,2,2) with
         both in the twelve), and some pairs of two classes.  This is the placement in which Statement 3 (b) must hold
         although eta need not be one-to-one.
 same25  the placement (pi4) on Z_525 with the two odd classes of A made full groups modulo 25 ((1^5) or (3,1^4)), the
         other classes in one class modulo 25 each, and P' congruent to P modulo 25: signings at the second level of 5.
usage: sptest3.py FAMILY SEED [SECONDS]"""
import re, sys, time
import numpy as np
from sptest import crt
from sptest2 import run
from lib20h import HEAVY24
fam = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3]) if len(sys.argv) > 3 else 700.0
rng = np.random.default_rng(seed); t0 = time.time(); done = 0
if fam == 'ten17':
    SRC = '/home/agent3/lean/lift-check/even/round24b/u22/named-100.out'
    line = [x for x in open(SRC) if x.startswith('kind 17 at the second level of 5')]
    assert len(line) == 1
    m = re.search(r'A = \[([0-9, ]+)\] on Z_2975: \|N\'\| = (\d+), \|Exc\| = (\d+)', line[0]); A = [int(x) for x in m.group(1).split(',')]
    assert len(A) == 22 and int(m.group(2)) == 6848 and int(m.group(3)) == 2
    twice = 0; twice_heavy = 0; worst = None
    same = [(x, y) for x in range(22) for y in range(x + 1, 22) if A[x] % 5 == A[y] % 5]
    other = [(x, y) for x in range(22) for y in range(x + 1, 22) if A[x] % 5 != A[y] % 5]
    other = [other[k] for k in rng.permutation(len(other))[:20]]
    print('family ten17, seed %d: %d pairs inside one class modulo 5, %d pairs of two classes, three ways for P\' each' % (seed, len(same), len(other)), flush=True)
    for x, y in same + other:
        for way in ('25 straight, 119 crosswise', '25 crosswise, 119 straight', 'both straight'):
            if time.time() - t0 > limit: break
            C = [crt([0, A[k]], [3, 2975]) for k in range(22) if k not in (x, y)]; P = [crt([1, A[x]], [3, 2975]), crt([1, A[y]], [3, 2975])]
            a25 = (A[y], A[x]) if way.startswith('25 crosswise') else (A[x], A[y]); a119 = (A[y], A[x]) if '119 crosswise' in way else (A[x], A[y])
            Pp = [crt([2, a25[0] % 25, a119[0] % 119], [3, 25, 119]), crt([2, a25[1] % 25, a119[1] % 119], [3, 25, 119])]
            o = run(C, P, Pp, 8925, 'ten17-%d' % done, 'P = elements %d, %d of U22\'s A, P\' modulo %s' % (x, y, way))
            done += 1
            if o['dblA'] > 0 or o['dblA2'] > 0:
                twice += 1; twice_heavy += o['listB'] is not None
                if o['listB'] is not None and 'boundS' in o and (worst is None or o['boundS'] - o['S'] < worst[0]): worst = (o['boundS'] - o['S'], o['listB'], o['placement'], o['S'], o['boundS'], o['dblA'], o['dblA2'])
    print('with a value of eta or eta\' taken twice: %d, of them with B heavy: %d; among those the least room of |S| against Statement 3 (b): %s' % (twice, twice_heavy, worst))
elif fam == 'same25':
    lists = [l for l in HEAVY24 if sum(1 for x in l if x in (6, 8)) >= 2]
    print('family same25, seed %d: the lists %s' % (seed, lists), flush=True)
    while time.time() - t0 < limit and done < 100000:
        l = lists[done % len(lists)]; idx = [k for k in range(5) if l[k] in (6, 8)]
        a, b = [int(v) for v in rng.choice(idx, 2, replace=False)]; r5 = [int(v) for v in rng.permutation(5)]
        full7 = done % 2 == 0
        if full7:
            s7 = [int(v) for v in rng.permutation(7)]; pool7 = [s7[k] for k in (1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 6, 6)]; pool7 = [pool7[k] for k in rng.permutation(20)]; p7 = [s7[0], s7[0]]
        else:
            pool7 = [int(v) for v in rng.integers(0, 7, 20)]; p7 = [int(v) for v in rng.integers(0, 7, 2)]
        C = []; P = [None, None]; Pp = [None, None]
        for k in range(5):
            if k in (a, b):
                mm = l[k] - 1; digs = [0, 1, 2, 3, 4] + [int(rng.integers(5))] * (mm - 5); digs = [digs[t] for t in rng.permutation(mm)]
                w = 0 if k == a else 1
                P[w] = crt([1, r5[k] + 5 * digs[0], p7[w]], [3, 25, 7]); Pp[w] = crt([2, r5[k] + 5 * digs[0], p7[w]], [3, 25, 7])
                for dg in digs[1:]: C.append(crt([0, r5[k] + 5 * dg, pool7[len(C)]], [3, 25, 7]))
            else:
                dg = int(rng.integers(5))
                for _ in range(l[k]): C.append(crt([0, r5[k] + 5 * dg, pool7[len(C)]], [3, 25, 7]))
        assert len(C) == 20
        o = run(C, P, Pp, 525, 'same25-%d-%d' % (seed, done), 'the odd classes of A full modulo 25; 7 %s' % ('with the record\'s structure' if full7 else 'at random, P\' congruent to P'))
        assert o['placement'].startswith('both pairs split') and o['listB'] is not None
        done += 1
else: raise SystemExit('unknown family')
print('multisets counted: %d (each over all 16777216 signings); failed assertions: 0; %.0f s' % (done, time.time() - t0))
