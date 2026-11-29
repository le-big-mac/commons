# Referee: the step for an even class (type beta, n even): E #W3 = K_same(D mod 3^a) - 1 <= c_n/6 + 7 xi(n)/6,
# and K_same(D) - 1 <= E #W3 + Sigma'(1c); also b(m) of quarter/one's table for odd m from 15 to 25 recomputed.
import sys, time, random
from fractions import Fraction as F
from math import comb
from collections import Counter
from rk import K as Kd, normal_form
from rkm import analyse_m
def c(n): return F(comb(n, n//2), 2**n)
def xi(n): return F(0) if n <= 4 else F(1, 32) if n <= 8 else F(309, 8192)
def bound(n): return c(n)/6 + 7*xi(n)/6
S1C = F(82285, 10**6)
seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
cnt = Counter(); worst = {}; fails = 0
def one(D, L):
    global fails
    D, L = normal_form(D, L)
    if L % 3: return
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    if (n1 == 0) == (n2 == 0): return
    n = n1 + n2
    if n % 2: return
    a = 1
    while L % 3**(a+1) == 0: a += 1
    q = 3**a
    w3 = Kd([b % q for b in D], q)[0] - 1
    ks = Kd(D, L)[0] - 1
    key = n if n <= 8 else 10
    cnt[key] += 1
    if w3 > 0: cnt[(key, "W3>0")] += 1
    if key not in worst or w3 > worst[key][0]: worst[key] = (w3, sorted(D), L)
    if w3 > bound(n) or ks > w3 + S1C: 
        fails += 1; print("FAIL", D, L, w3, ks)
# aimed: a class 1 built of pairs / residues modulo 9, 27 over chains
chains = [[3,3,6,6], [3,3,6,6,9,9,18,18], [3,3,3,3,6,6,6,6], [3,6], [3,3,6,6,9,18], [9,9,18,18], []]
while time.time() - t0 < budget:
    L = rng.choice([9, 27, 81, 45, 135, 63])
    k = rng.random(); n = rng.choice([2, 4, 6, 6, 6, 8, 8, 10])
    if k < 0.5:
        base = rng.choice([[1], [1, 4, 7], [1, 10, 19], [1, 4, 7, 10, 19], [1, 4]])
        T = []
        while len(T) < n:
            x = rng.choice(base); T += [x, x] if rng.random() < 0.7 and len(T) + 2 <= n else [x]
        inner = list(rng.choice(chains))
        if rng.random() < 0.4: inner += [3*rng.randrange(L//3) for _ in range(rng.randint(0, 3))]
        D = [b % L for b in T + inner]
    else:
        D = [(1 + 3*rng.randrange(L//3)) % L for _ in range(n)] + [3*rng.randrange(L//3) for _ in range(rng.randint(0, 6))]
    if len(D) <= 16: one(D, L)
print("type beta with an even class, by n (10 stands for n >= 10):", {k: v for k, v in sorted(cnt.items(), key=str)})
for k in sorted(worst): print("  n=%s: largest E#W3 = %s = %.6f (bound %s = %.6f) at %s" % (k, worst[k][0], float(worst[k][0]), bound(k), float(bound(k)), worst[k][1:]))
print("FAILURES:", fails)
# limit family for n = 2 and n = 6 with multiplicities (deeper chains)
for name, D, L in [("pair over chain depth 3", [(1, 2)] + [(3, 2), (6, 2), (9, 2), (18, 2), (27, 2), (54, 2)], 81),
                   ("pair over chain depth 4", [(1, 2)] + [(3, 2), (6, 2), (9, 2), (18, 2), (27, 2), (54, 2), (81, 2), (162, 2)], 243),
                   ("six (2,2,2) mod 9 over chain depth 3", [(1, 2), (4, 2), (7, 2)] + [(3, 2), (6, 2), (9, 2), (18, 2), (27, 2), (54, 2)], 81),
                   ("six at one residue over chain depth 3", [(1, 6)] + [(3, 2), (6, 2), (9, 2), (18, 2), (27, 2), (54, 2)], 81),
                   ("four at one residue over chain depth 3", [(1, 4)] + [(3, 2), (6, 2), (9, 2), (18, 2), (27, 2), (54, 2)], 81)]:
    a = analyse_m(D, L); print("%-45s K_same = %s = %.6f" % (name, a["Ksame"], float(a["Ksame"])))
# quarter/one: W_m(no 3) and b(m) for odd m from 15 to 25, from the definition: sum of 2^-mu(e*) over e* > 1 with all primes >= 5, mu <= m-1
def W(m):
    pr = [p for p in range(5, m+1) if all(p % q for q in range(2, int(p**0.5)+1))]
    tot = F(0)
    def rec(i, mu):
        nonlocal tot
        if i == len(pr):
            if mu > 0: tot += F(1, 2**mu)
            return
        p = pr[i]; j = 0
        while j*(p-1) <= m-1:
            rec(i+1, max(mu, j*(p-1))); j += 1
    rec(0, 0); return tot
for m in range(15, 27, 2):
    b = c(m-2)/2 + W(m); print("m=%d  t = c_(m-2)/2 = %s  W_m(no 3) = %s  b = %s = %.6f" % (m, c(m-2)/2, W(m), b, float(b)))
