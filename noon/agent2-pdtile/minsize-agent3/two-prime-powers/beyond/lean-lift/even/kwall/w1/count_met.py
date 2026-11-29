"""How often the tests met (a) a second live level of a prime (the deep-level rule), (b) a full group without single
elements, by prime.  Regenerates the multisets of run_tests.sh's random runs with the same seeds.
usage: count_met.py M n SEED COUNT"""
import sys, random
from fractions import Fraction as Fr
import test_w1 as t
import w1_bounds as w
w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
for n in range(10, 15, 2):
    tot = w.xi(n)
    for q in w.primes_upto(n):
        pv, _ = w.psi(q, n); lev = (n - 1) // (q - 1)
        tot += pv + ((lev - 1) * Fr(1, 2 ** (q - 1)) * w.top(q, n - 2 * (q - 1)) if lev >= 2 and n - 2 * (q - 1) >= q else 0)
    w.XBAR[n] = tot
M = int(sys.argv[1]); n = int(sys.argv[2]); rng = random.Random(int(sys.argv[3])); cnt = int(sys.argv[4])
two = 0; twopos = 0; nosingle = {}; nosinglepos = {}
for _ in range(cnt):
    B = t.gen(M, n, rng); I = t.analyse(B, M)
    byq = {}
    for (q, i, shape, R, pLs, pL) in I.levels:
        byq.setdefault(q, {}).setdefault(i, pL)
        if min(shape) >= 2:
            nosingle[q] = nosingle.get(q, 0) + 1
            if pL > 0: nosinglepos[q] = nosinglepos.get(q, 0) + 1
    for q, lv in byq.items():
        if len(lv) >= 2:
            two += 1
            if lv[max(lv)] > 0: twopos += 1
print('Z_%d, n = %d, seed %s, %d multisets: a prime with two live levels in %d (deeper level with P(L) > 0 in %d); full groups without single elements, by prime: %s (with P(L) > 0: %s)'
      % (M, n, sys.argv[3], cnt, two, twopos, nosingle, nosinglepos))
