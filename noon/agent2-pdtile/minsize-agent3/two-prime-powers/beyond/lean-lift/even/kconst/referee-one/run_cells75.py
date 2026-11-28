# Aimed at Lemma P' and par. 7b (ii) with SEVERAL cells: decorations on Z_75, d = 75 (cells = classes modulo 5),
# every cell built from a vector f_i + g_x (i = residue mod 3, x = column), multiplicities |f_i + g_x| (place (0,0) of
# the zero cell: none), type EE (n_1, n_2 even).  k = 2: every pair (design of the zero cell, design of the cell 1);
# k = 3: pairs of designs for the cells 1 and 2, in random order until the time is up.
# usage: run_cells75.py seed budget_seconds
import sys, time, random
from itertools import product
from checks import check, Stats

seed = int(sys.argv[1])
budget = float(sys.argv[2])
rnd = random.Random(seed)
t0 = time.time()
L = 75


def residue(c, i, x):
    for b in range(L):
        if b % 25 == (c + 5 * x) % 25 and b % 3 == i:
            return b


def unit(x, h=1):
    g = [0] * 5
    g[x] = h
    return tuple(g)


G0 = [(0,) * 5, unit(0), unit(0, 2), unit(1), unit(1, 2), (0, 1, 1, 0, 0), (0, 2, 2, 0, 0), unit(0, -2), (0, 1, -1, 0, 0)]
F0 = [(f0, f1, f2) for f0 in (-2, 0, 2) for (f1, f2) in ((0, 0), (2, 0), (0, 2), (2, 2), (2, -2), (1, 1), (1, -1))]
F1 = [(0, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2), (2, 2, 0), (0, 2, 2), (0, 2, -2)]
G1 = [(0,) * 5, unit(0), unit(0, 2), unit(0, -2), unit(1), (1, 1, 0, 0, 0)]


def cell(c, f, g, zero):
    D = []
    for i in range(3):
        for x in range(5):
            if zero and (i, x) == (0, 0):
                continue
            D += [residue(c, i, x)] * abs(f[i] + g[x])
    return D


zero_designs = [cell(0, f, g, True) for f in F0 for g in G0]
other = {}
for c in (1, 2):
    lst = [cell(c, f, g, False) for f in F1 for g in G1 if any(f) or any(g)]
    # cells whose vector is 0: one pair, or two pairs
    for i in range(3):
        lst.append([residue(c, i, 0)] * 2)
        lst.append([residue(c, i, 0)] * 2 + [residue(c, (i + 1) % 3, 1)] * 2)
    other[c] = [d for d in lst if 0 < len(d) <= 12]

st = Stats()
seen = set()


def ok(D):
    if not (0 < len(D) <= 24):
        return False
    n1 = sum(1 for b in D if b % 3 == 1)
    n2 = sum(1 for b in D if b % 3 == 2)
    if n1 % 2 or n2 % 2:
        return False
    from collections import Counter
    n = 1
    for m in Counter(D).values():
        n *= m + 1
    return n <= (1 << 17)


n2c = n3c = 0
stopped2 = False
for Z in zero_designs:
    for C1 in other[1]:
        D = Z + C1
        key = tuple(sorted(D))
        if key in seen or not ok(D):
            continue
        seen.add(key)
        check(L, D, st)
        n2c += 1
    if time.time() - t0 > budget * 0.5:
        stopped2 = True
        break
while time.time() - t0 < budget:
    D = rnd.choice(zero_designs) + rnd.choice(other[1]) + rnd.choice(other[2])
    key = tuple(sorted(D))
    if key in seen or not ok(D):
        continue
    seen.add(key)
    check(L, D, st)
    n3c += 1
print("cells75: two cells: %d decorations%s; three cells: %d decorations (random pairs of designs, seed %d); type EE, r <= 24; %.0f s" % (
    n2c, " (STOPPED by time)" if stopped2 else " (every pair of designs)", n3c, seed, time.time() - t0))
st.report(sys.stdout)
