"""Test of Lemma 7 of result.md from the definition: for multisets of three and of four elements on Z_n, n = 3^a 5^b,
every signing that is bad at some divisor d of n has all signs equal (three elements) or sum of signs 0 (four)."""
import sys, time, random
from itertools import combinations_with_replacement
from lib import *
t0 = time.time(); rng = random.Random(7)
def check(B, n, stat):
    m = len(B); S = signs(m); Bad = union(bad_all(B, n).values(), m)
    if Bad.any():
        stat[1] += 1; sums = S[Bad].sum(axis=1)
        if m == 4: assert (sums == 0).all(), (B, n)
        else: assert (abs(sums) == 3).all(), (B, n)
    stat[0] += 1
for n in (45, 75):
    for m in (3, 4):
        stat = [0, 0]
        for rest in combinations_with_replacement(range(n), m - 1): check([0] + list(rest), n, stat)
        print('Z_%d, all multisets of %d elements containing 0: %d; with a bad signing: %d' % (n, m, stat[0], stat[1]))
for n in (135, 225, 675, 1125):
    for m in (3, 4):
        stat = [0, 0]
        for _ in range(15000):
            B = [0] + [rng.randrange(n) for _ in range(m - 1)]
            if rng.random() < 0.7:                      # elements with many coincidences modulo the prime powers
                base = rng.randrange(n); B = [0] + [(rng.choice(B) + rng.choice((0, n // 3, 2 * n // 3, n // 9, n // 5, 3 * n // 5, n // 15, 0))) % n for _ in range(m - 1)]
            check(B, n, stat)
        print('Z_%d, random multisets of %d elements containing 0: %d; with a bad signing: %d' % (n, m, stat[0], stat[1]))
print('no assertion failed; seconds: %.0f' % (time.time() - t0))
