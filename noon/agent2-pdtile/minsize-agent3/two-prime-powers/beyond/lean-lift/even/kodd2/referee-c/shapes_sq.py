# Referee's remark, tested: on a squarefree modulus L = 3L' the shapes other than (S11) are bounded WITHOUT the text's
# Theorem 2:  K_other(D) <= t3 + (3/2)(prod_{p | L'}(1+f_p) - 1),  t3 = c_(n1+n2) if n1, n2 are both odd, else 0
# (the accounting (1.1), the one-prime lemma, Lemma C with one cell).  All signings, exact.
import sys, time, random
from math import comb
from fractions import Fraction as Fr
from ref import *
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
n = 0; fails = 0; by = {}
while time.time() - t0 < secs:
    L, rmax = rng.choice([(15, 13), (21, 13), (33, 12), (105, 13), (165, 12), (195, 12), (35, 12), (1155, 10)])
    r = rng.randint(1, rmax)
    kind = rng.randrange(4)
    if kind == 0: D = [rng.randrange(L) for _ in range(r)]
    elif kind == 1:
        pool = rng.sample(range(L), min(L, rng.randint(1, 4))); D = [rng.choice(pool) for _ in range(r)]
    elif kind == 2:   # few elements not = 0 mod 3, many multiples of 3 in single classes of the other primes
        Q = pf(L)
        D = [rng.randrange(L) for _ in range(rng.randint(1, 4))]
        while len(D) < r:
            q = rng.choice(Q); D.append((L//q)*rng.randrange(1, q))
    else:              # odd numbers in the classes 1, 2 modulo 3 with equal residues modulo L/3
        a = rng.randrange(L); b = rng.randrange(L)
        D = [a]*rng.choice([1, 3, 3, 5]) + [b]*rng.choice([1, 3, 3, 5])
        Q = pf(L)
        while len(D) < r:
            q = rng.choice(Q); D.append((L//q)*rng.randrange(1, q))
        D = D[:rmax]
    r = len(D)
    ks, ko = K(D, L)
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    X = Fr(1)
    for p in pf(L):
        if p != 3: X *= 1 + f(p)
    if L % 3:
        shape = 'N'; bound = X - 1
    else:
        if n1 == 1 and n2 == 1: shape = 'S11'; bound = U([p for p in pf(L) if p != 3])
        else:
            t3 = Fr(comb(n1+n2, (n1+n2)//2), 2**(n1+n2)) if (n1 % 2 and n2 % 2) else Fr(0)
            shape = 'both odd, not (1,1)' if (n1 % 2 and n2 % 2) else 'not both odd'
            bound = t3 + Fr(3, 2)*(X - 1)
            if n1 == 0 and n2 == 0: shape = 'all = 0 mod 3'; bound = X - 1   # same V as D/3 on Z_(L/3)
    n += 1
    if ko > bound: fails += 1; print("FAIL", L, D, shape, ko, bound, flush=True)
    c = by.setdefault(shape, [0, Fr(0), None, Fr(10)])
    c[0] += 1
    if ko > c[1]: c[1] = ko; c[2] = (L, sorted(D))
    c[3] = min(c[3], bound - ko)
print("seed", seed, "decorations", n, "failures", fails)
for s in sorted(by): print("  shape", s, ": decorations", by[s][0], "largest K_other", by[s][1], float(by[s][1]), by[s][2], "least room", float(by[s][3]))
