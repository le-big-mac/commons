"""The values that x(B) and xbar(B) take for six and eight elements, and for six the kind of the flat signings
(at a power of 3, or only at divisors with a prime >= 5).  usage: values68.py n M [COUNT SEED]  (exhaustive if no COUNT)"""
import sys, random, itertools
from fractions import Fraction as Fr
import test_w1 as t
import w1_bounds as w
w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
n = int(sys.argv[1]); M = int(sys.argv[2])
if len(sys.argv) > 3:
    rng = random.Random(int(sys.argv[4])); Bs = (t.gen(M, n, rng) for _ in range(int(sys.argv[3]))); label = '%s random (seed %s)' % (sys.argv[3], sys.argv[4])
else:
    Bs = ([0] + list(c) for c in itertools.combinations_with_replacement(range(M), n - 1)); label = 'every multiset containing 0'
vals = {}; kinds = {}; cnt = 0
for B in Bs:
    I = t.analyse(B, M); cnt += 1
    key = (I.x, I.xbar, I.y)
    vals[key] = vals.get(key, 0) + 1
    if I.x > 0:
        kind = '3-tree' if I.x3 == I.xbar else ('prime >= 5 only' if I.x3 == 0 else 'both')
        kinds[(kind, I.x)] = kinds.get((kind, I.x), 0) + 1
print('n = %d on Z_%d, %s: %d multisets' % (n, M, label, cnt))
print('  values (x, xbar, y): count ->', {tuple(str(v) for v in k): c for k, c in sorted(vals.items())})
print('  where x > 0, by kind (P(X3) = xbar: 3-tree; P(X3) = 0: prime >= 5 only):', {(k[0], str(k[1])): c for k, c in sorted(kinds.items())})
