# Structured decorations (the referee's own builders), all the checks of checks.py.
# usage: run_struct.py family seed budget_seconds [args]
# families:
#   planted L d    : a relation planted in 1..3 cells of d (every cell gets a vector of K_g), multiplicities minimal or +2,
#                    lifted to Z_L, a few extra pairs / zeros / multiples; aimed at composite d (Lemmas C, P', par. 7b)
#   ee15           : EVERY (f, g), f_0 = 0, f_1, f_2, g_x in {-2..2}, on Z_15 with multiplicity |f_i + g_x| at the place (i, x)
#                    (place (0,0): 0, 1 or 2 elements), r <= rmax: the one-cell case of Lemma P' and par. 7b (ii) for p = 5
#   z9 mmax rmax   : EVERY decoration on Z_9 with n_1, n_2 even >= 2, multiplicities <= mmax at 1,4,7,2,5,8 and in {0,2,4} at 3,6
#                    (Lemma E9, also with n_1 or n_2 >= 6; shape (1b) with a second live level)
#   chain          : chains of 3 (depth 2..4) with side cells, overlaid or multiplied with 5 or 7
#   random L       : random multisets with small supports
import sys, time, random
from itertools import product
from checks import check, Stats
from core import factor, rad, divisors

fam = sys.argv[1]
seed = int(sys.argv[2])
budget = float(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()
st = Stats()
seen = set()
MAXSTATES = 1 << 17


def nstates(D, L):
    from collections import Counter
    n = 1
    for m in Counter(b % L for b in D).values():
        n *= m + 1
    return n


def run(L, D):
    key = (L, tuple(sorted(b % L for b in D)))
    if key in seen or nstates(D, L) > MAXSTATES:
        return False
    seen.add(key)
    check(L, D, st)
    return True


def small(rnd, style):
    if style == 0:
        return rnd.choice([0, 0, 0, 1, -1, 2, -2])
    if style == 1:
        return rnd.choice([0, 1, -1])
    if style == 2:
        return rnd.choice([0, 2, -2])
    return rnd.choice([1, -1, 1, -1, 3])


def kvector(g, rnd):
    """an integer vector of K_g: a sum over the primes p of g of functions that do not depend on the coordinate mod p"""
    primes = list(factor(g))
    kap = [0] * g
    for p in primes:
        if len(primes) > 1 and rnd.random() < 0.15:
            continue
        gp = g // p
        style = rnd.randrange(4)
        if rnd.random() < 0.5:
            h = [small(rnd, style) for _ in range(gp)]
        else:
            h = [0] * gp
            for _ in range(rnd.randrange(1, 3)):
                h[rnd.randrange(gp)] = small(rnd, style)
            if rnd.random() < 0.3:
                c = small(rnd, style)
                h = [x + c for x in h]
        for y in range(g):
            kap[y] += h[y % gp]
    return kap


def planted(L, d, rnd, rmax=16):
    g = rad(d)
    d0 = d // g
    kc = rnd.choice([1, 1, 2, 2, 3]) if d0 > 1 else 1
    cells = [0] + rnd.sample(range(1, d0), min(kc - 1, d0 - 1))
    D = []
    for c in cells:
        kap = kvector(g, rnd)
        for y in range(g):
            m = abs(kap[y])
            if rnd.random() < 0.1:
                m += 2
            if c == 0 and y == 0:
                m = rnd.choice([0, 0, 1, 2])
            b = (c + d0 * y) % d
            for _ in range(m):
                t = rnd.randrange(L // d) if rnd.random() < 0.3 else 0
                D.append((b + d * t) % L)
    for _ in range(rnd.choice([0, 0, 0, 1])):
        b = rnd.randrange(L)
        D += [b, b]
    if len(D) > rmax or len(D) == 0:
        return None
    return D


def chain(rnd):
    """a chain of 3: at each level the classes 1 and 2 get a pair, a four, a six, or a split over the three subclasses
    below; the class 0 goes on to the next level.  Then an overlay or a product with 5 or 7."""
    depth = rnd.choice([2, 2, 3, 3, 4])
    q = rnd.choice([1, 1, 5, 5, 7])
    M = 3 ** depth
    D3 = []
    for lev in range(depth):
        t = 3 ** lev
        for cls in (1, 2):
            kind = rnd.choice(['pair', 'pair', 'four', 'six', 'split', 'split', 'none', 'odd'])
            if kind == 'none' and lev == 0:
                kind = 'pair'
            if kind == 'pair':
                D3 += [t * cls] * 2
            elif kind == 'four':
                D3 += [t * cls] * 4
            elif kind == 'six':
                D3 += [t * cls] * 6
            elif kind == 'odd':
                D3 += [t * cls] * rnd.choice([1, 3])
            elif kind == 'split' and lev + 1 < depth:
                mult = rnd.choice([(1, 1, 1), (2, 2, 2), (2, 2, 0), (2, 0, 0), (1, 1, 3), (2, 2, 4), (3, 3, 3), (2, 1, 1)])
                for u, m in enumerate(mult):
                    D3 += [(t * cls + 3 * t * u) % M] * m
            elif kind == 'split':
                D3 += [t * cls] * 2
    if q == 1:
        return M, D3
    L = M * q
    out = []
    style = rnd.randrange(3)
    for b in D3:
        if style == 0:        # product: the 3-part is 0 mod q
            x = 0
        elif style == 1:      # overlay: residues mod q in pairs
            x = rnd.randrange(q)
        else:
            x = rnd.choice([0, 0, 1, 2])
        # CRT
        for z in range(L):
            if z % M == b % M and z % q == x:
                out.append(z)
                break
    if style == 0:
        for x in range(1, q):
            out += [M * x % L] * rnd.choice([2, 2, 4, 1])
    return L, out


n = 0
if fam == "planted":
    L = int(sys.argv[4])
    d = int(sys.argv[5])
    rmax = int(sys.argv[6]) if len(sys.argv) > 6 else 16
    tries = 0
    while time.time() - t0 < budget:
        tries += 1
        D = planted(L, d, rnd, rmax)
        if D is not None and run(L, D):
            n += 1
    print("planted at d = %d on Z_%d (r <= %d): %d distinct decorations from %d tries, seed %d, %.0f s" % (d, L, rmax, n, tries, seed, time.time() - t0))
elif fam == "ee15":
    rmax = int(sys.argv[4])
    stopped = False
    for f1, f2 in product(range(-2, 3), repeat=2):
        for gx in product(range(-2, 3), repeat=5):
            f = (0, f1, f2)
            D = []
            for i in range(3):
                for x in range(5):
                    if (i, x) == (0, 0):
                        continue
                    b = [z for z in range(15) if z % 3 == i and z % 5 == x][0]
                    D += [b] * abs(f[i] + gx[x])
            if len(D) > rmax or not D:
                continue
            if run(15, D):
                n += 1
            if time.time() - t0 > budget:
                stopped = True
                break
        if stopped:
            break
    print("ee15: every (f, g) with entries in -2..2, f_0 = 0, r <= %d: %d distinct decorations%s, %.0f s" % (rmax, n, " (STOPPED by time)" if stopped else " (complete)", time.time() - t0))
elif fam == "z9":
    mmax = int(sys.argv[4])
    rmax = int(sys.argv[5])
    stopped = False
    for m in product(range(mmax + 1), repeat=6):
        n1 = m[0] + m[1] + m[2]
        n2 = m[3] + m[4] + m[5]
        if n1 < 2 or n2 < 2 or n1 % 2 or n2 % 2:
            continue
        for a in (0, 2, 4):
            for b in (0, 2, 4):
                if n1 + n2 + a + b > rmax:
                    continue
                D = [1] * m[0] + [4] * m[1] + [7] * m[2] + [2] * m[3] + [5] * m[4] + [8] * m[5] + [3] * a + [6] * b
                if run(9, D):
                    n += 1
        if time.time() - t0 > budget:
            stopped = True
            break
    print("z9: every decoration with multiplicities <= %d at 1,4,7,2,5,8 (n_1, n_2 even >= 2), 0/2/4 at 3 and 6, r <= %d: %d decorations%s, %.0f s" % (
        mmax, rmax, n, " (STOPPED by time)" if stopped else " (complete)", time.time() - t0))
elif fam == "chain":
    while time.time() - t0 < budget:
        L, D = chain(rnd)
        if 0 < len(D) <= 22 and run(L, D):
            n += 1
    print("chain: %d distinct decorations, seed %d, %.0f s" % (n, seed, time.time() - t0))
elif fam == "random":
    L = int(sys.argv[4])
    while time.time() - t0 < budget:
        supp = rnd.sample(range(L), rnd.randrange(1, 7))
        D = []
        for b in supp:
            D += [b] * rnd.choice([1, 1, 2, 2, 2, 3, 4])
        if len(D) <= 16 and run(L, D):
            n += 1
    print("random on Z_%d: %d distinct decorations, seed %d, %.0f s" % (L, n, seed, time.time() - t0))
st.report(sys.stdout)
