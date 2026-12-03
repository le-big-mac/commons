# Referee: N22's multiset (whole and cut down) and a climb for the ratio of (J2).
# usage: refcut.py SEED TLIMIT      (imports refcount with no sizes: its families are not run)
import sys, random, time
SEED = int(sys.argv[1]); TLIM = float(sys.argv[2])
sys.argv = [sys.argv[0], str(SEED), "1"]
import refcount as R
from reflib import bad_sets, union, divisors, classes, part_prime_to_3, central
import numpy as np

rng = random.Random(SEED)
T0 = time.time()
E22 = [13, 59, 68, 105, 124, 137, 141, 209, 217, 241, 246, 248, 252, 272, 275, 276, 278, 313, 315, 328, 359, 375]
print("== N22's multiset E385-0 on Z_385, every signing, every divisor")
bad = bad_sets(E22, 385)
F0 = bad[1]
Np = union(bad, divisors(385), 1 << 22) & ~F0
print("  |N'| =", int(Np.sum()), " by divisor (outside sum 0):", {d: int((bad[d] & ~F0).sum()) for d in sorted(bad)})
assert int(Np.sum()) == 8206
for M in (5, 7, 11, 385):
    print("  classes modulo %d: sizes %s" % (M, sorted((len(v) for v in classes(E22, M).values()), reverse=True)))
print("  N'/(0.0046355*2^22) = %.4f" % (8206 * 10 ** 7 / (46355 * 2 ** 22)))
del bad, F0, Np

print("== N22's multiset cut down (full checks of refcount.check)")
for m in (10, 12, 14, 16, 18):
    for mod in (385, 35, 55, 77):
        for _ in range(8):
            R.check([b % mod for b in rng.sample(E22, m)], mod, "N22 cut, random, mod %d" % mod)
        best = []
        for _ in range(400):
            S = rng.sample(E22, m)
            c5 = [sum(1 for b in S if b % 5 == t) for t in range(5)]
            c7 = [sum(1 for b in S if b % 7 == t) for t in range(7)]
            if all(s % 2 == 0 and s > 0 for s in c5):
                best.append((sum(s % 2 for s in c7), sorted(S)))
        best.sort()
        seen = []
        for sc, S in best:
            if S not in seen:
                seen.append(S)
            if len(seen) >= 5:
                break
        for S in seen:
            R.check([b % mod for b in S], mod, "N22 cut, even at 5, mod %d" % mod)
    print("  size %d done, %.0f s" % (m, time.time() - T0), flush=True)


def ratio(B, n):
    m = len(B)
    L = part_prime_to_3(n)
    bad = bad_sets(B, n)
    c = int((union(bad, divisors(L), 1 << m) & ~bad[1]).sum())
    h = max(len(v) for v in classes(B, L).values())
    return c * 2 ** h * 10 ** 6 / (9271 * central(h) * 2 ** m), c, h


print("== climbs for |N'|/(0.009271 c_h 2^m), h the largest class modulo L (moves: one element or one pair to a random residue)")
evals = 0
bestall = {}
starts = 0
while time.time() - T0 < TLIM:
    m = rng.choice([12, 14, 16])
    n = rng.choice([5, 25, 35, 55, 15, 75, 105, 175])
    kind = rng.choice(["heavy", "random pairs", "list"])
    L = part_prime_to_3(n)
    if kind == "heavy":
        x = rng.randrange(n)
        dec = [(x + (n // 5) * t) % n for t in (1, 2, 3, 4) for _ in range(2)]
        B = [x] * (m - 8) + dec
    elif kind == "random pairs":
        half = [rng.randrange(n) for _ in range(m // 2)]
        B = half + half
    else:
        B = [rng.randrange(5) * (n // 5) % n for _ in range(m)]
    cur, c, h = ratio(B, n)
    evals += 1
    starts += 1
    for step in range(60):
        if time.time() - T0 > TLIM:
            break
        B2 = list(B)
        if rng.random() < 0.5:
            B2[rng.randrange(m)] = rng.randrange(n)
        else:
            i = rng.randrange(m)
            j = rng.randrange(m)
            v = rng.randrange(n)
            B2[i] = v
            B2[j] = v
        r2, c2, h2 = ratio(B2, n)
        evals += 1
        if r2 >= cur:
            B, cur, c, h = B2, r2, c2, h2
    if m not in bestall or cur > bestall[m][0]:
        bestall[m] = (cur, n, sorted(B), c, h, kind)
print("  starts %d, exact counts %d, %.0f s" % (starts, evals, time.time() - T0))
for m in sorted(bestall):
    cur, n, B, c, h, kind = bestall[m]
    print("  m=%d: largest ratio %.6f at n=%d B=%s N'=%d h=%d (start: %s)" % (m, cur, n, B, c, h, kind))
    R.check(B, n, "end of a climb")
print("== summary over the multisets checked in full here")
print("  families:", {k: v for k, v in R.counts.items()})
print("  tallies:", R.tallies)
for key in sorted(R.stats, key=lambda t: (t[0], str(t[1]))):
    print("  %-34s %-4s %.10f   at %s" % (key[0], key[1], R.stats[key][0], R.stats[key][1][:230]))
