"""Tests of Lemma 3 (the divisors 3m, 3 not dividing m, when both classes 1, 2 modulo 3 hold 2 or 4 elements),
by all signings.   usage: test_l3.py seed count [planted]"""
import sys, random
import numpy as np
from fractions import Fraction as Fr
from tools import *
seed = int(sys.argv[1]); count = int(sys.argv[2]); rnd = random.Random(seed)
MODS = [15, 15, 45, 75, 75, 21, 63, 105, 105, 225, 315, 147, 375, 525, 33, 165, 195]
def primes(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
def rad(n):
    r = 1
    for p in primes(n): r *= p
    return r
def crt(L, conds):           # a random residue modulo L with given residues modulo some coprime divisors
    for _ in range(100000):
        x = rnd.randrange(L)
        if all(x % m == a % m for m, a in conds): return x
    raise RuntimeError
def gen():
    L = rnd.choice(MODS); M = L
    while M % 3 == 0: M //= 3
    qs = primes(M); q = rnd.choice(qs); n1 = rnd.choice([2, 2, 4]); n2 = rnd.choice([2, 2, 4]); kind = rnd.randrange(6)
    if kind == 0:            # uniform
        D = [crt(L, [(3, 1)]) for _ in range(n1)] + [crt(L, [(3, 2)]) for _ in range(n2)] + [crt(L, [(3, 0)]) for _ in range(rnd.randint(0, 13 - n1 - n2))]
        return L, D
    def lay(t, n, A):        # n elements = t mod 3, in few classes modulo q
        k = rnd.randrange(4)
        if k == 0: x = crt(L, [(3, t), (q, A)]); return [x] * n
        if k == 1: return [crt(L, [(3, t), (q, A)]) for _ in range(n)]
        if k == 2: return [x for x in [crt(L, [(3, t), (q, rnd.choice([A, A, rnd.randrange(q)]))]) for _ in range(n // 2)] for _ in range(2)]
        return [crt(L, [(3, t), (q, rnd.randrange(q))]) for _ in range(n)]
    A = rnd.randrange(q); D = lay(1, n1, A) + lay(2, n2, A if rnd.random() < .8 else rnd.randrange(q)); room = 13 - n1 - n2
    mult = rnd.choice([1, 2, 2, 2, 4]) if kind < 5 else rnd.choice([1, 1, 2])
    skip = {0, A} if rnd.random() < .7 else {0}
    if rnd.random() < .15: skip = set()
    base = crt(L, [(3, 0), (q, 0)]) if (L // 3) % (q * q) else rnd.choice([0, crt(L, [(3, 0), (q, 0)])])
    for Bc in range(q):
        if Bc in skip or room < mult: continue
        if kind in (1, 2, 5):   # one residue for each class modulo q, in one cell
            x = (base + crt(L, [(3, 0), (q, Bc)]) * (1 if kind != 2 else 1)) % L
            if kind == 2 and M % (q * q) == 0: x = crt(L, [(3, 0), (q * q, Bc * (M // q // q if (M // q // q) % q else 1) % (q * q))])
            D += [x] * mult
        else: D += [crt(L, [(3, 0), (q, Bc)]) for _ in range(mult)]
        room -= mult
    while room > 0 and rnd.random() < .3: D.append(crt(L, [(3, 0)])); room -= 1
    return L, D

def lift(L, t, m, y):        # a residue modulo L that is t mod 3 and y mod m (3 does not divide m), at random above
    return crt(L, [(3, t), (m, y)])
def gen_planted():
    """decorations built so that the divisors 21, 75 (several cells) and 105 have a positive share"""
    kind = rnd.randrange(5)
    if kind == 0:            # Proposition O for q = 7 on Z_21, Z_63, Z_105, Z_147: 14 elements
        L = rnd.choice([21, 21, 63, 105, 147]); q = 7; A = rnd.randrange(1, 7)
        D = [lift(L, 1, 7, A)] * 2 + [lift(L, 2, 7, A)] * 2
        for Bc in range(1, 7):
            if Bc != A: D += [lift(L, 0, 7, Bc)] * 2
    elif kind == 1:          # d = 75, three cells: two full cells of single elements, two of them in the class 1 mod 3
        L = rnd.choice([75, 75, 225, 525]); u1, u2 = rnd.sample(range(1, 5), 2); ys = rnd.sample(range(5), 2); D = []
        for u in (u1, u2):
            for t in range(5):
                y = u + 5 * t
                if u == u1 and t in ys: D += [lift(L, 1, 25, y), lift(L, 2, 25, y)]
                else: D.append(lift(L, 0, 25, y))
    elif kind == 2:          # the overlay inside the zero cell of 75, and a pair of the class 2 in a cell of its own
        L = rnd.choice([75, 75, 225]); A = rnd.randrange(1, 5)
        D = [lift(L, 1, 25, 5 * A)] * 2 + [lift(L, 2, 25, 5 * A)] * 2 + [lift(L, 2, 25, rnd.randrange(1, 5) + 5 * rnd.randrange(5))] * 2
        for Bc in range(1, 5):
            if Bc != A: D += [lift(L, 0, 25, 5 * Bc)] * 2
    elif kind == 3:          # d = 105: the ten single elements on the two axes of Z_35, two of them in the class 1 mod 3
        L = rnd.choice([105, 105, 315]); axes = [7 * x for x in range(1, 5)] + [5 * y for y in range(1, 7)]; ys = rnd.sample(axes, 2); D = []
        for y in axes:
            if y in ys: D += [lift(L, 1, 35, y), lift(L, 2, 35, y)]
            else: D.append(lift(L, 0, 35, y))
    else:                    # the overlay for q = 5 with chains: Z_45, Z_75, Z_225, pairs or fours in the class 0
        L = rnd.choice([15, 45, 75, 225, 105]); A = rnd.randrange(1, 5); n1 = rnd.choice([2, 2, 4]); n2 = rnd.choice([2, 2, 4])
        D = [lift(L, 1, 5, A)] * n1 + [lift(L, 2, 5, A)] * n2
        for Bc in range(1, 5):
            if Bc != A: D += [lift(L, 0, 5, Bc)] * 2
    # perturbations: none, move one element of the class 0, add elements = 0 (mod 3)
    c0 = [i for i, b in enumerate(D) if b % 3 == 0]
    k = rnd.randrange(4)
    if k == 1 and c0: D[rnd.choice(c0)] = crt(L, [(3, 0)])
    if k == 2 and len(D) < 14: D.append(rnd.choice([0, crt(L, [(3, 0)])]))
    if k == 3 and len(D) < 13: x = crt(L, [(3, 0)]); D += [x, x]
    return L, D
PLANTED = len(sys.argv) > 3 and sys.argv[3] == 'planted'
stat = dict(decs=0, pairs=0, pos=0, fail=0, eq_bound=0, claim2_flat=0)
bestratio = {}; largest = {}
for it in range(count):
    L, D = gen_planted() if PLANTED else gen(); r = len(D)
    if r > 14: continue
    S = signs(r); idx = list(range(r)); c = {t: [i for i in idx if D[i] % 3 == t] for t in (0, 1, 2)}
    assert len(c[1]) in (2, 4) and len(c[2]) in (2, 4)
    Sf = S.copy(); Sf[:, c[1]] *= -1          # F = D_0 with D_1, the signs of D_1 reversed
    Fi = c[0] + c[1]; F = [D[i] for i in Fi]; rF = len(F)
    V = allvalues(S, D, L); stat['decs'] += 1
    for d in divisors(L):
        if d % 3 or d % 9 == 0 or d == 3: continue
        m = d // 3; stat['pairs'] += 1
        # class sums of D_1 and D_2 modulo m
        s1 = np.zeros((1 << r, m), dtype=np.int64); s2 = np.zeros((1 << r, m), dtype=np.int64)
        for i in c[1]: s1[:, D[i] % m] += S[:, i]
        for i in c[2]: s2[:, D[i] % m] += S[:, i]
        A12 = ~np.any(s1 != s2, axis=1)
        R12 = remainder(S, [D[i] for i in c[1]], c[1], m) - remainder(S, [D[i] for i in c[2]], c[2], m)
        if not np.array_equal(A12, ~np.any(R12 != 0, axis=1)): stat['fail'] += 1; print("FAIL claim 2", L, D, d)
        stat['claim2_flat'] += int(A12.any())
        ex, v = V[d]; exF, vF = value(Sf, F, Fi, m)
        if not (np.array_equal(ex, A12 & exF) and np.array_equal(v[ex], vF[ex])): stat['fail'] += 1; print("FAIL (i)", L, D, d)
        ex3, v3 = V[m]; z0 = flat(S, [D[i] for i in c[1]], c[1], m)
        if not np.array_equal(ex & ex3 & (v3 == v), ex & z0): stat['fail'] += 1; print("FAIL (ii)", L, D, d)
        new = ex & ~(ex3 & (v3 == v)); newF = exF.copy()
        for p in primes(m):
            exq, vq = V[d // p]; exFq, vFq = value(Sf, F, Fi, m // p)
            if not (np.array_equal(A12 & exq, A12 & exFq) and np.array_equal(vq[A12 & exq], vFq[A12 & exq])): stat['fail'] += 1; print("FAIL (iii)", L, D, d, p)
            new &= ~(exq & (vq == v)); newF &= ~(exFq & (vFq == vF))
        ev = new & ((v - r) % 2 == 0); evF = A12 & ~z0 & newF & ((vF - rF) % 2 == 0)
        if not np.array_equal(ev, evF): stat['fail'] += 1; print("FAIL (iv)", L, D, d)
        share = Fr(int(ev.sum()), 1 << r)
        d0 = d // rad(d); k = len({b % d0 for b in D} | {0}); ps = primes(m)
        if len(ps) == 1: bound = Fr(1, 2**(k - 1)) * Fr(1, 4**(ps[0] - 1))
        else:
            bound = Fr(1, 2**(k - 1)) * Fr(1, 4)
            for p in ps: bound *= Fr(1, 2**(p - 2))
        if ps == [5] and k == 1: bound5 = Fr(257, 131072)
        else: bound5 = bound
        if share > 0:
            stat['pos'] += 1
            key = (tuple(ps), k)
            if share / bound > bestratio.get(key, (0,))[0]: bestratio[key] = (share / bound, share, L, d, sorted(D))
            if share > largest.get(tuple(ps), (0,))[0]: largest[tuple(ps)] = (share, L, d, sorted(D))
            if share == bound: stat['eq_bound'] += 1
        if share > bound or share > bound5: stat['fail'] += 1; print("FAIL bound", L, D, d, share, bound)
        cellsF = {b % d0 for b in F} | {0}; e = k - len(cellsF); pF = Fr(int((newF & ((vF - rF) % 2 == 0)).sum()), 1 << r)
        stat['i_checked'] = stat.get('i_checked', 0) + 1; stat['i_e_pos'] = stat.get('i_e_pos', 0) + (e > 0 and pF > 0); stat['i_eq'] = stat.get('i_eq', 0) + (share > 0 and share == pF / 4 / 2**e)
        if share > pF / 4 / 2**e: stat['fail'] += 1; print("FAIL (i)-inequality", L, D, d, share, pF, e)
print("seed", seed, stat)
for key in sorted(bestratio): print("  primes of m, cells:", key, " largest share/bound:", bestratio[key][0], "share", bestratio[key][1], "L, d:", bestratio[key][2:4], bestratio[key][4])
for key in sorted(largest): print("  primes of m:", key, " largest share:", largest[key][0], "L, d:", largest[key][1:3], largest[key][3])
