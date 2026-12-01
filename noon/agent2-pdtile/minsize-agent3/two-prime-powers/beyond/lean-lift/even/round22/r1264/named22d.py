"""R1264: a family around the row's best multiset, on the 3-tree of the pair with 3112 (named22.py): modulo 5 the four pairs
of X_8 in the classes 0, 1, 2, 3 and both other pairs of X in the class 4 (so that II(X) minus F_0 has 114 signings), Y
in ONE class, Z as two pairs (congruent modulo 3^5) in classes of 5 chosen so that the twenty-two have a chosen list;
modulo 7 the eleven pairs in classes of sizes (4,4,4,4,2,2,2) at random.  Counter: exactn.py through test_row22.check
(all its assertions are made).  usage: named22d.py SEED SECONDS"""
import sys, time, random
import test_row22 as tr
def crt(r, q, x, m): return (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m)
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
q = 243
x3 = [0, 81, 9, 18, 3, 6]; x5 = [0, 1, 2, 3, 4, 4]; y3 = [1, 28, 55]; z3 = [2, 2]
CH = [('Y in the class 4, Z in the classes 0 and 1: (10,4,4,2,2)', 4, [0, 1]), ('Y in 4, Z in 0 and 0: (10,6,2,2,2)', 4, [0, 0]), ('Y in 0, Z in 4 and 4: (8,8,2,2,2)', 0, [4, 4]),
      ('Y in 0, Z in 1 and 2: (8,4,4,4,2)', 0, [1, 2]), ('Y in 0, Z in 1 and 1: (8,6,4,2,2)', 0, [1, 1]), ('Y in 0, Z in 0 and 0: (12,4,2,2,2)', 0, [0, 0]), ('Y in 0, Z in 4 and 1: (8,6,4,2,2) with Z in two classes', 0, [4, 1])]
stats = {}; best = {}
units7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6]
k = 0
while time.time() - t0 < secs:
    name, y5, z5 = CH[k % len(CH)]; k += 1
    u7 = units7[:]; rng.shuffle(u7)
    r5 = x5 + [y5] * 3 + z5; r3 = x3 + y3 + z3
    B = sorted(crt(r, q, crt(a, 5, b, 7), 35) for r, a, b in zip(r3, r5, u7) for _ in (0, 1))
    out = tr.check(B, q * 35, stats)
    if out > best.get(name, (0,))[0]: best[name] = (out, B)
print('multisets counted (all assertions of test_row22.check held): %d in %.0f s' % (k, time.time() - t0))
for name, (out, B) in best.items():
    print('best of the choice "%s":' % name); tr.check(B, q * 35, stats, '   ')
