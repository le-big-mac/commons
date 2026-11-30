# Multisets of twenty elements with first split (16,2,2), built with a chosen 3-split of the class of sixteen and
# random trees below, and structures at 5, 7 (25, 49, 11, 13); every statement of Proposition 1, Lemma I20 (a), (b)
# and Lemma W20 is ASSERTED by rf.analyse20 (the referee's own counter).  usage: rf_rows.py seed seconds mode
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rng = np.random.default_rng(seed)

def crt2(a, m, b, n):
    # x = a mod m, x = b mod n, coprime
    return (a + m * (((b - a) * pow(m, -1, n)) % n)) % (m * n)

MENU5 = [(2, 2, 2, 2, 2), (3, 2, 2, 2, 1), (3, 3, 2, 1, 1), (4, 2, 2, 1, 1), (4, 3, 1, 1, 1), (5, 2, 1, 1, 1), (6, 1, 1, 1, 1),
         (10,), (5, 5), (4, 4, 2), (4, 2, 2, 2), (3, 3, 2, 2)]
MENU7 = [(2, 2, 2, 1, 1, 1, 1), (3, 2, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1), (10,), (2, 2, 2, 2, 2), (4, 2, 1, 1, 1, 1), (5, 5)]

def classes_for(units, q, menu, rng, free):
    # a residue modulo q for every unit
    if free or rng.random() < 0.15:
        return [int(rng.integers(q)) for _ in units]
    sizes = list(menu[int(rng.integers(len(menu)))]) if rng.random() < 0.85 else None
    if sizes is None:
        return [int(rng.integers(min(q, 3))) for _ in units]
    labs = list(rng.permutation(q)[:len(sizes)])
    lst = []
    for s, l in zip(sizes, labs): lst += [int(l)] * s
    lst = lst[:len(units)]
    while len(lst) < len(units): lst.append(int(labs[0]))
    perm = rng.permutation(len(units))
    out = [0] * len(units)
    for pos, u in enumerate(perm): out[u] = lst[pos]
    return out

def tree(units, level, k, dig, rng, psplit):
    # digits of 3 from 'level' on for the units (lists of element indices)
    if level >= k: return
    if len(units) == 1 or rng.random() > psplit:
        d = int(rng.integers(3))
        for u in units:
            for i in u: dig[i][level] = d
        tree(units, level + 1, k, dig, rng, psplit)
        return
    while True:
        lab = [int(rng.integers(3)) for _ in units]
        if len(set(lab)) > 1: break
    for d in range(3):
        sub = [u for u, l in zip(units, lab) if l == d]
        if sub:
            for u in sub:
                for i in u: dig[i][level] = d
            tree(sub, level + 1, k, dig, rng, psplit)

SPLITS = [(10, 4, 2), (6, 6, 4), (12, 2, 2), (8, 6, 2), (8, 4, 4), (11, 5), (9, 7), (9, 4, 3), (14, 2), (13, 3), (12, 4), (10, 6),
          (8, 8), (7, 5, 4), (10, 3, 3), (7, 7, 2), (16,), (14, 1, 1), (6, 5, 5), (8, 5, 3), (11, 3, 2), (9, 5, 2), (7, 6, 3), (12, 3, 1)]
WEIGHT = [8, 8, 8, 5, 5, 3, 3, 3, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]

def build(rng, n, mode):
    k = rf.v3(n); n0 = n // 3 ** k
    j0 = 1 if (k < 3 or rng.random() < 0.7) else 2
    sp = SPLITS[int(rng.choice(len(SPLITS), p=np.array(WEIGHT) / sum(WEIGHT)))]
    # elements 0..15 = C, 16,17 = P, 18,19 = P'
    dig = [[0] * k for _ in range(20)]
    common = [int(rng.integers(3)) for _ in range(j0 - 1)]
    for i in range(20):
        for l in range(j0 - 1): dig[i][l] = common[l]
    labs = list(rng.permutation(3))
    for i in range(16): dig[i][j0 - 1] = int(labs[0])
    for i in (16, 17): dig[i][j0 - 1] = int(labs[1])
    for i in (18, 19): dig[i][j0 - 1] = int(labs[2])
    # the class of sixteen: split level j1 > j0, classes of sizes sp
    units_all = []
    if len(sp) > 1 and j0 < k:
        j1 = int(rng.integers(j0 + 1, k + 1))
        for l in range(j0, j1 - 1):
            d = int(rng.integers(3))
            for i in range(16): dig[i][l] = d
        labs = list(rng.permutation(3)); pos = 0
        for s, lb in zip(sp, labs):
            idx = list(range(pos, pos + s)); pos += s
            for i in idx: dig[i][j1 - 1] = int(lb)
            un = [idx[a:a + 2] for a in range(0, s - (s % 2), 2)] + ([[idx[-1]]] if s % 2 else [])
            if rng.random() < 0.15:   # break the pairs of this class
                un = [[i] for i in idx]
            tree(un, j1, k, dig, rng, 0.6)
            units_all += un
    else:
        d = [int(rng.integers(3)) for _ in range(k)]
        for i in range(16):
            for l in range(j0, k): dig[i][l] = d[l]
        units_all += [[a, a + 1] for a in range(0, 16, 2)]
    # the two pairs: congruent modulo 3^k, or parting at some level
    for pr in ((16, 17), (18, 19)):
        d = [int(rng.integers(3)) for _ in range(k)]
        for i in pr:
            for l in range(j0, k): dig[i][l] = d[l]
        if j0 < k and rng.random() < 0.25:
            l = int(rng.integers(j0, k)); dig[pr[1]][l] = (dig[pr[0]][l] + 1) % 3
        units_all.append(list(pr))
    r3 = [sum(dig[i][l] * 3 ** l for l in range(k)) for i in range(20)]
    # the part prime to 3
    res = [0] * 20; m = 1
    q = n0; fac = []
    for p in (5, 7, 11, 13):
        a = 0
        while q % p == 0: q //= p; a += 1
        if a: fac.append((p, a))
    assert q == 1
    free = (mode == 'free')
    units = units_all
    if mode == 'mixed' and rng.random() < 0.5:
        # break one or two units into single elements at the primes
        units = [u for u in units_all]
        for _ in range(int(rng.integers(1, 3))):
            j = int(rng.integers(len(units)))
            if len(units[j]) == 2:
                u = units.pop(j); units += [[u[0]], [u[1]]]
    for (p, a) in fac:
        if p == 5: cl = classes_for(units, 5, MENU5, rng, free)
        elif p == 7: cl = classes_for(units, 7, MENU7, rng, free)
        else:
            cl = [0] * len(units) if rng.random() < 0.4 else [int(rng.integers(p if rng.random() < 0.5 else 2)) for _ in units]
        rp = [0] * 20
        for u, c in zip(units, cl):
            for i in u: rp[i] = c
        for lev in range(1, a):
            # second digit: one per class, or one per unit
            per_unit = rng.random() < 0.6
            dcl = {}
            for u, c in zip(units, cl):
                d = int(rng.integers(p)) if per_unit else dcl.setdefault(c, int(rng.integers(p)))
                for i in u: rp[i] += d * p ** lev
        pa = p ** a
        res = [crt2(x, m, y, pa) for x, y in zip(res, rp)]
        m *= pa
    B = [crt2(x, 3 ** k, y, n0) for x, y in zip(r3, res)]
    return B, sp

MODS = {'usual': [315, 945, 945, 2835, 2835, 8505, 1575, 4725, 2205, 6615],
        'p11': [3465, 4095, 3465, 4095, 10395, 945],
        'free': [315, 945, 2835, 1575, 2205],
        'mixed': [945, 2835, 2835, 8505, 1575, 4725, 2205, 3465, 4095]}[mode]
t0 = time.time(); cnt = 0; best = {}; bysplit = {}; fails = 0; minfails = []
topbad = (0, None)
while time.time() - t0 < secs:
    n = MODS[int(rng.integers(len(MODS)))]
    B, sp = build(rng, n, mode)
    j0, cl = rf.split3(B, n)
    if [sorted(c) for c in cl] != [list(range(16)), [16, 17], [18, 19]]:
        continue
    try:
        r = rf.analyse20(B, n, rng)
    except AssertionError as ex:
        fails += 1
        print('ASSERTION FAILED:', ex, 'n =', n, 'B =', B, flush=True)
        continue
    cnt += 1
    if r['BAD'] > 34434: print('MORE THAN 34434:', r['BAD'], n, B, flush=True)
    if r['BAD'] > topbad[0]: topbad = (r['BAD'], (n, B))
    if r['minfail']: minfails.append((n, B, r['S'], r['nA'], r['nA2']))
    for key in ('S', 'W', 'NP', 'BAD', 'XW', 'sC', 'nA', 'excA', 'dblA', 'S1'):
        best[key] = max(best.get(key, 0), r[key])
    best['dbl'] = max(best.get('dbl', 0), r['dblA'], r['dblA2']); best['exc'] = max(best.get('exc', 0), r['excA'], r['excA2'])
    best['XW-row'] = max(best.get('XW-row', -9999), r['XW'] - rf.rowW(r['splitC']) - r['sC'])
    b = bysplit.setdefault(r['splitC'], dict(n=0, XW=0, XC=0, IIC=0, IIIC=0, sC=0, j2=0, Y=0, c3=0, c1=0))
    b['n'] += 1
    for key in ('XW', 'XC', 'IIC', 'IIIC', 'sC'): b[key] = max(b[key], r[key])
    for key in ('Y', 'c3', 'c1'): b[key] = max(b[key], r.get(key, 0))
    if j0 == 2: b['j2'] += 1
print('seed %d mode %s: %d multisets with first split (16,2,2) analysed in %d seconds; assertion failures: %d' % (seed, mode, cnt, time.time() - t0, fails))
print('largest values met:', best)
print('largest Bad outside F_0:', topbad)
print('S above min(N\'(A), N\'(A\')): %d multisets' % len(minfails), minfails[:3])
for sp in sorted(bysplit, key=lambda s: -bysplit[s]['XW']):
    print('  3-split of C', sp, 'row', rf.rowW(sp), bysplit[sp])
