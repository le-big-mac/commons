"""R1284: more lifts of the known multiset to Z_42525 with single elements, totals only, by
twenty-four/exactmulti.py (count_multi).  Each of the twelve elements of Y u Z gets a second digit of 5 at random so
that the five classes modulo 25 have 4, 2, 2, 2, 2 elements (no limit on the number of pairs split); in the trials
marked "X split" one class of X modulo 5 is also cut in two modulo 25.
usage: lift25b.py SEED COUNT"""
import sys, random, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
from lift25 import XP, YP, ZP, N0, lift5

rng = random.Random(int(sys.argv[1])); t0 = time.time(); tally = {}
G = [g for g in YP + ZP for _ in (0, 1)]
for trial in range(int(sys.argv[2])):
    order = list(range(12)); rng.shuffle(order); dig = [0] * 12
    for pos, i in enumerate(order): dig[i] = 0 if pos < 4 else (pos - 4) // 2 + 1
    nsplit = sum(dig[2 * k] != dig[2 * k + 1] for k in range(6))
    xsplit = trial % 4 == 3
    items = {}
    for j, x in enumerate(XP):
        for copy in (0, 1):
            t = 1 if (xsplit and j == 1 and copy == 1) else 0          # the pair at 2430: its two elements apart
            b = lift5(x, t); items[b] = items.get(b, 0) + 1
    for i, g in enumerate(G):
        b = lift5(g, dig[i]); items[b] = items.get(b, 0) + 1
    items = sorted(items.items()); assert sum(mu for b, mu in items) == 24
    total, first = exactmulti.count_multi(items, N0 * 5)
    assert total >= 3186660
    key = ('X split' if xsplit else 'X whole', total); tally[key] = tally.get(key, 0) + 1
    print('second digits of the twelve elements of Y u Z %s (%d pairs split)%s: %d bad signings; first bad at 25: %d' % (dig, nsplit, ', X split' if xsplit else '', total, first.get(25, 0)), flush=True)
for key in sorted(tally): print('%s: total %d in %d lifts' % (key[0], key[1], tally[key]))
print('%d s' % (time.time() - t0))
