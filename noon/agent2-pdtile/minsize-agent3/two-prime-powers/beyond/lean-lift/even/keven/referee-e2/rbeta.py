# Referee: the numbers of quarter/one used at the binding line, against exact counts: for odd m from 7 to 15 the share of
# signings of a multiset of m elements that vanish at some divisor of L (all divisors), and at some d with 3 | d only
# (what a class t + 3B needs: B vanishing at a multiple of 3), by hill-climbing from heavy-class structures.
import sys, time, random
import numpy as np
from fractions import Fraction as F
from rk import divisors
from rtest import ex_const, crt
B = {7: F(7, 32), 9: F(55, 256), 11: F(105, 512), 13: F(831, 4096), 15: F(905, 4096)}
def shares(T, L):
    n = 1 << (len(T) - 1); bad = np.zeros(n, dtype=bool); bad3 = np.zeros(n, dtype=bool)
    for d in divisors(L):
        if d == 1: continue
        ex, const = ex_const(T, d); van = ex & (const == 0)
        bad |= van
        if d % 3 == 0: bad3 |= van
    return F(int(bad.sum()), n), F(int(bad3.sum()), n)
seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
best = {m: (F(0), None) for m in B}; best3 = {m: (F(0), None) for m in B}; cnt = {m: 0 for m in B}; fails = 0
def seeds(m, L):
    out = []
    # heavy class with two single ones modulo 3
    if L % 3 == 0: out.append([0]*(m-2) + [L//3, 2*L//3])
    if L % 15 == 0 and m >= 7: out.append([0]*(m-6) + [L//3, 2*L//3] + [j*L//5 for j in range(1, 5)])
    if L == 105 and m == 7: out.append([0, 3, 9, 12, 32, 36, 97])
    out.append([rng.randrange(L) for _ in range(m)])
    return out
while time.time() - t0 < budget:
    m = rng.choice(sorted(B)); L = rng.choice([105, 315, 45, 135, 1155, 15, 21, 63, 225])
    cur = rng.choice(seeds(m, L)); key = rng.choice([0, 1])
    s = shares(cur, L); cnt[m] += 1
    for _ in range(60):
        new = list(cur); i = rng.randrange(m)
        if rng.random() < 0.5: new[i] = rng.randrange(L)
        else:
            g = rng.choice([p for p in (3, 5, 7, 9, 11) if L % p == 0]); new[i] = (new[i] + rng.randrange(1, g) * (L // g)) % L
        s2 = shares(new, L); cnt[m] += 1
        if s2[0] > B[m]: fails += 1; print("ABOVE b(m):", m, new, L, s2)
        if s2[0] > best[m][0]: best[m] = (s2[0], (sorted(new), L))
        if s2[1] > best3[m][0]: best3[m] = (s2[1], (sorted(new), L))
        if s2[key] >= s[key]: cur, s = new, s2
    if time.time() - t0 > budget: break
for m in sorted(B):
    print("m=%2d  multisets %6d  largest share vanishing somewhere %s = %.6f (b = %s = %.6f) at %s ; at some d with 3 | d: %s = %.6f at %s" % (m, cnt[m], best[m][0], float(best[m][0]), B[m], float(B[m]), best[m][1], best3[m][0], float(best3[m][0]), best3[m][1]))
print("above b(m):", fails)
