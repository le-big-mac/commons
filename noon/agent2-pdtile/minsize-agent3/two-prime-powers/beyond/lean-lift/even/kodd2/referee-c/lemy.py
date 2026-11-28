# Referee: the text's Lemma Y itself at two primes p, q >= 5 (as C2 (b) uses it): decorations on Z_35, Z_55, Z_65, Z_77
# with the structures of test_y.gen_y (a row of odd cells, a column of even cells, changes), 2 to 18 elements,
# all signings: P(v_pq exists, not the value at p, not the value at q, v_pq != r mod 2) against 2^-(p+q-3).
import sys, time, random
from fractions import Fraction as Fr
from ref import *
from test_c2 import crt
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time(); n = 0; pos = 0; fails = 0; best = {}
while time.time() - t0 < secs:
    p, q = rng.choice([(5, 7), (5, 7), (5, 7), (5, 11), (5, 13), (7, 11)])
    s0 = rng.randrange(p); t0_ = rng.randrange(q)
    a = rng.choice([1, 1, 1, 3]); b = rng.choice([2, 2, 2, 4, 1])
    if rng.random() < 0.5: a, b = b, a
    cells = []
    for t in range(q):
        if t != t0_ and (s0, t) != (0, 0): cells += [(s0, t)]*a
    for s in range(p):
        if s != s0 and (s, t0_) != (0, 0): cells += [(s, t0_)]*b
    if (s0, t0_) != (0, 0) and rng.random() < 0.5: cells += [(s0, t0_)]*rng.choice([1, 2, 3])
    for _ in range(rng.choice([0, 0, 0, 1, 2])): cells.append((0, 0))
    for _ in range(rng.choice([0, 0, 0, 1, 1, 2])):
        m = rng.randrange(3)
        if m == 0 and cells: cells.pop(rng.randrange(len(cells)))
        elif m == 1: cells.append((rng.randrange(p), rng.randrange(q)))
        elif cells: cells.append(rng.choice(cells))
    if not (2 <= len(cells) <= 18): continue
    L = p*q; D = [crt([s, t], [p, q]) for s, t in cells]; r = len(D)
    vals = values(D, L)
    ok, v = vals[L]
    ev = new_at(vals, L) & (((v - r) % 2) == 1)
    A = Fr(int(ev.sum()), 1 << r); bound = Fr(1, 2**(p+q-3))
    n += 1; pos += A > 0
    if A > bound: fails += 1; print("FAIL", L, D, A, bound, flush=True)
    if L not in best or A > best[L][0]: best[L] = (A, bound, sorted(D))
print("seed", seed, "decorations", n, "with a positive share", pos, "failures", fails)
for L in sorted(best): print("  Z_%d: largest share" % L, best[L][0], "bound", best[L][1], best[L][2])
