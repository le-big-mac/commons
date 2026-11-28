# Referee A: Lemma Y itself on Z_pq:  P(v_pq exists, != v_p, != v_q, v_pq not= r mod 2) <= 2^-(p+q-3).
# From the definitions (wlib: remainders modulo Phi_d; signings grouped by sums at equal residues).
# usage: ytest.py SEED SECONDS
import sys, time, random, itertools
from fractions import Fraction as Fr
from wlib import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
stat = {}; best = {}; fails = 0
def cnt(k, n=1): stat[k] = stat.get(k, 0) + n
def crt2(s, p, t, q):
    for x in range(p * q):
        if x % p == s and x % q == t: return x
def nstates(D):
    from collections import Counter
    n = 1
    for v in Counter(D).values(): n *= v + 1
    return n
def check(p, q, D, kind):
    global fails
    if nstates(D) > 1 << 19: cnt("skipped (more than 2^19 states)"); return
    L = p * q; a = analyse(L, D); pr = Fr(a["new_other"][L], 2**len(D)); bd = Fr(1, 2**(p + q - 3))
    cnt(f"{kind}, Z_{L}: decorations")
    if pr > 0: cnt(f"{kind}, Z_{L}: positive")
    if pr == bd: cnt(f"{kind}, Z_{L}: equality")
    if pr > bd: fails += 1; print("FAILURE Lemma Y", L, D, pr, flush=True)
    # the second text's Lemma C2 (no parity), as it is used: 2^-(p+q-4)
    if Fr(a["new"][L], 2**len(D)) > 2 * bd: fails += 1; print("FAILURE Lemma C2", L, D, flush=True)
    if L not in best or pr > best[L][0]: best[L] = (pr, sorted(D))
# 1. exhaustive
for (p, q, kmax) in [(3, 5, 7), (3, 7, 5), (5, 7, 4), (3, 11, 4)]:
    for k in range(1, kmax + 1):
        for D in itertools.combinations_with_replacement(range(p * q), k): check(p, q, list(D), "every multiset of 1..%d elements" % kmax)
print("exhaustive part done at %.0f s" % (time.time() - t0), flush=True)
# 2. structure (II): a single row s0 and a single column t0, everything else empty; all three positions of (0,0), and tau = 0
while time.time() - t0 < secs * 0.75:
    p, q = rng.choice([(3, 5), (5, 3), (3, 7), (7, 3), (5, 7), (7, 5), (3, 11), (11, 3), (5, 11), (11, 5), (7, 11), (3, 13), (13, 3)])
    where = rng.randrange(4)
    s0 = 0 if where in (0, 1) else rng.randrange(1, p); t0_ = 0 if where in (0, 2) else rng.randrange(1, q)
    ueven = rng.random() < 0.5; D = []
    for t in range(q):
        if t == t0_: continue
        if (s0, t) == (0, 0): continue
        n = rng.choice([2, 2, 2, 4]) if ueven else rng.choice([1, 1, 1, 3])
        if rng.random() < 0.04: n += 1
        D += [crt2(s0, p, t, q)] * n
    for s in range(p):
        if s == s0: continue
        if (s, t0_) == (0, 0): continue
        n = rng.choice([1, 1, 1, 3]) if ueven else rng.choice([2, 2, 2, 4])
        if rng.random() < 0.04: n += 1
        D += [crt2(s, p, t0_, q)] * n
    if (s0, t0_) != (0, 0): D += [crt2(s0, p, t0_, q)] * rng.choice([1, 1, 2, 3])
    D += [0] * rng.randrange(0, 3)
    if rng.random() < 0.15: D += [crt2(rng.randrange(p), p, rng.randrange(q), q)]      # one stray element (iota = 1)
    if len(set(D)) <= 24: check(p, q, D, "structure (II) shaped")
# 3. random occupancy of the grid, blocks, few residues
while time.time() - t0 < secs:
    p, q = rng.choice([(3, 5), (3, 7), (5, 7), (3, 11), (5, 11)]); L = p * q; how = rng.randrange(4); D = []
    if how == 0:
        for x in range(L):
            if rng.random() < rng.choice([0.3, 0.5, 0.7]): D += [x] * rng.choice([1, 1, 2])
    elif how == 1:    # two blocks: rows R1 x columns C1 empty, and the complement rows x complement columns empty
        R1 = set(rng.sample(range(p), rng.randrange(1, p))); C1 = set(rng.sample(range(q), rng.randrange(1, q)))
        for s in range(p):
            for t in range(q):
                if (s in R1) != (t in C1): D += [crt2(s, p, t, q)] * rng.choice([1, 1, 1, 2, 3])
        if rng.random() < 0.5: D = [x for x in D if x != 0]
    elif how == 2:
        pool = [rng.randrange(L) for _ in range(rng.randrange(2, 9))]; D = [rng.choice(pool) for _ in range(rng.randrange(2, 15))]
    else:             # one element in each nonzero class of p and of q, shifted, with extras
        D = [q * t % L for t in range(1, p)] + [p * t % L for t in range(1, q)] + [rng.randrange(L) for _ in range(rng.randrange(0, 3))]
    if len(set(D)) <= 20 and D: check(p, q, D, "random occupancy, blocks, few residues, products")
print("time %.0f s" % (time.time() - t0))
print("== summary ytest seed", seed)
for k in sorted(stat): print("  ", k + ":", stat[k])
for L in sorted(best): print(f"   largest share on Z_{L}: {best[L][0]}  D = {best[L][1]}")
print("   failures:", fails)
