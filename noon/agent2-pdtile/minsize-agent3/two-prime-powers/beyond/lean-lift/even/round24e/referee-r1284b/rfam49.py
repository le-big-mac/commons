# rfam.py family seed seconds -- multisets of the row (12,8,4), each counted over all 16777216 signings by rcount.pieces,
# every clause checked there (failures are collected and printed; the run ends with their number).
import sys, time, random
from math import gcd
import rcount

fam = sys.argv[1]
seed = int(sys.argv[2])
secs = float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

HEAVY = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (12, 4, 4, 2, 2), (10, 6, 4, 2, 2),
         (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (12, 6, 2, 2, 2), (10, 8, 2, 2, 2)]


def crt(parts):
    """parts: list of (residue, modulus), pairwise coprime"""
    r, m = 0, 1
    for a, q in parts:
        # find x = r mod m, x = a mod q
        t = ((a - r) * pow(m, -1, q)) % q
        r += m * t
        m *= q
    return r % m


def tree3(nunits, K, first):
    """3-adic residues modulo 3^K for nunits units with first digit `first`; lower digits by a random tree"""
    out = [first] * nunits
    groups = [list(range(nunits))]
    for lev in range(1, K):
        ng = []
        for g in groups:
            if len(g) == 1 or rng.random() < 0.3:
                parts = [g]
            else:
                rng.shuffle(g)
                k = rng.choice([2, 3, 3])
                cuts = sorted(rng.sample(range(1, len(g)), min(k - 1, len(g) - 1)))
                parts = [g[a:b] for a, b in zip([0] + cuts, cuts + [len(g)])]
            digs = rng.sample([0, 1, 2], len(parts))
            for p, dg in zip(parts, digs):
                for u in p:
                    out[u] += dg * 3 ** lev
                ng.append(p)
        groups = ng
    return out


def deal(sizes, units):
    """units dealt into classes of the given sizes (in units); returns class index of each unit"""
    idx = list(units)
    rng.shuffle(idx)
    cls = {}
    pos = 0
    labels = list(range(len(sizes)))
    for lab, s in zip(labels, sizes):
        for u in idx[pos:pos + s]:
            cls[u] = lab
        pos += s
    return cls


def one():
    K = rng.choice([2, 2, 3])
    if fam == 'deep':
        K = rng.choice([3, 4])
    ms = {'sx': [5, 35, 25, 55], 'sy': [5, 35, 25, 55], 'both': [5, 35, 25], 'heavy': [35, 5, 25, 385, 175], 'rand': [5, 7, 35, 25, 55],
          'deep': [5, 35, 1, 7], 'l25': [25, 175, 275], 'l49': [49, 245, 245, 539]}[fam]
    m = rng.choice(ms)
    n = 3 ** K * m
    # units: pairs. X = units 0..5, Y = 6..9, Z = 10, 11
    XU, YU, ZU = list(range(6)), list(range(6, 10)), [10, 11]
    r3 = tree3(6, K, 0) + tree3(4, K, 1) + tree3(2, K, 2)
    d5 = [0] * 12
    perm = [0, 1, 2, 3, 4]
    rng.shuffle(perm)
    f = fam if fam not in ('deep', 'l25', 'l49') else rng.choice(['sx', 'sy', 'both', 'heavy', 'rand', 'sx'])
    if f == 'sx':
        c = deal([2, 2, 1, 1], XU)
        for u in XU:
            d5[u] = perm[1 + c[u]]
        for u in ZU:
            d5[u] = perm[0]
        rule = rng.randrange(4)
        for u in YU:
            d5[u] = perm[0] if rule == 0 else (perm[1] if rule == 1 else rng.randrange(5))
        if rule == 3:
            c = deal([1, 1, 1, 1], YU)
            for u in YU:
                d5[u] = perm[1 + c[u]]
        if rng.random() < 0.25:        # (6,4,2,2,2) with Z inside the class of six
            c = deal([1, 2, 1, 1, 1], XU)
            for u in XU:
                d5[u] = perm[c[u]]
    elif f == 'sy':
        c = deal([1, 1, 1, 1], YU)
        for u in YU:
            d5[u] = perm[1 + c[u]]
        for u in ZU:
            d5[u] = perm[0]
        rule = rng.randrange(4)
        for u in XU:
            d5[u] = perm[0] if rule == 0 else (perm[1] if rule == 1 else rng.randrange(5))
        if rule == 3:
            c = deal([2, 2, 1, 1], XU)
            for u in XU:
                d5[u] = perm[1 + c[u]]
    elif f == 'both':
        c = deal([2, 2, 1, 1], XU)
        for u in XU:
            d5[u] = perm[1 + c[u]]
        c = deal([1, 1, 1, 1], YU)
        for u in YU:
            d5[u] = perm[1 + c[u]]
        for u in ZU:
            d5[u] = perm[0]
        if rng.random() < 0.5:
            u = rng.randrange(12)
            d5[u] = rng.randrange(5)
    elif f == 'heavy':
        lst = rng.choice(HEAVY)
        c = deal([s // 2 for s in lst], range(12))
        for u in range(12):
            d5[u] = perm[c[u]]
    else:
        d5 = [rng.randrange(5) for _ in range(12)]
    # residues modulo m for the 24 elements
    el = []
    for u in range(12):
        for copy in range(2):
            el.append(dict(u=u, r3=r3[u], d5=d5[u]))
    singles = rng.random() < 0.6
    # the prime 7
    if m % 7 == 0:
        rule7 = rng.randrange(3)
        if rule7 == 0:
            c = deal([2, 2, 2, 2, 2, 1, 1], range(12))
            p7 = list(range(7))
            rng.shuffle(p7)
            d7 = [p7[c[u]] for u in range(12)]
        elif rule7 == 1:
            d7 = [rng.randrange(7) for _ in range(12)]
        else:
            d7 = [0] * 12
    if m % 11 == 0:
        rule11 = rng.randrange(3)
        if rule11 == 0:
            c = deal([2] + [1] * 10, range(12))
            d11 = [c[u] for u in range(12)]
        elif rule11 == 1:
            d11 = [rng.randrange(11) for _ in range(12)]
        else:
            d11 = [0] * 12
    # second digit of 5: by class modulo 5, split or not
    if m % 25 == 0:
        e5 = [0] * 12
        for cl in range(5):
            us = [u for u in range(12) if d5[u] == cl]
            rule = rng.randrange(3)
            if rule == 1:
                for u in us:
                    e5[u] = rng.randrange(5)
            elif rule == 2 and len(us) >= 5:
                rng.shuffle(us)
                for k, u in enumerate(us):
                    e5[u] = min(k, 4) if len(us) == 5 else (0 if k < len(us) - 4 else k - (len(us) - 5))
    B = []
    for x in el:
        u = x['u']
        parts = [(x['r3'], 3 ** K)]
        if m % 5 == 0:
            r5 = x['d5']
            if m % 25 == 0:
                dg = e5[u]
                if singles and rng.random() < 0.25:
                    dg = rng.randrange(5)
                parts.append((r5 + 5 * dg, 25))
            else:
                parts.append((r5, 5))
        if m % 7 == 0:
            parts.append((d7[u] + 7 * (rng.randrange(7) if rng.random() < 0.4 else 0), 49) if m % 49 == 0 else (d7[u], 7))
        if m % 11 == 0:
            parts.append((d11[u], 11))
        b = crt(parts)
        B.append(b)
    if singles:
        # move the last 3-adic digit of some elements (the first digit stays), and redraw one or two elements modulo m
        for i in range(24):
            if K >= 2 and rng.random() < 0.25:
                r = B[i] % 3 ** K
                r2 = r % 3 ** (K - 1) + rng.randrange(3) * 3 ** (K - 1)
                B[i] = crt([(r2, 3 ** K), (B[i] % m, m)]) if m > 1 else r2
        for _ in range(rng.choice([0, 0, 1, 2])):
            i = rng.randrange(24)
            if m > 1:
                B[i] = crt([(B[i] % 3 ** K, 3 ** K), (rng.randrange(m), m)])
    return n, B, f, singles


cnt = 0
bymod = {}
kinds = {'pairs': 0, 'singles': 0}
mx = {}
allfails = []
pres = {'S_X': 0, 'S_Y': 0, 'S_ZD': 0, 'SXandSY': 0}
best_both = (0, None)
while time.time() - t0 < secs:
    n, B, f, singles = one()
    j0, cls = rcount.split3(n, B)
    if j0 is None or [len(c) for c in cls] != [12, 8, 4]:
        continue
    R = rcount.pieces(n, B)
    cnt += 1
    bymod[n] = bymod.get(n, 0) + 1
    kinds['singles' if len(set(B)) > 12 else 'pairs'] += 1
    for k in ('total', 'S_X', 'S_Y', 'S_ZD', 'Sp', 'Wt', 'WY', 'IIIo', 'Np', 'Pi', 'NpA', 'NpYZ', 'SpuNp', 'SpNp', 'ENp', 'NpX'):
        if k not in mx or R[k] > mx[k][0]:
            mx[k] = (R[k], n, sorted(B))
    v = R['Sp'] + R['Np']
    if 'SpplusNp' not in mx or v > mx['SpplusNp'][0]:
        mx['SpplusNp'] = (v, n, sorted(B))
    v = 6 * R['Pi'] - R['IIIo']
    if '6Pi-III' not in mx or v > mx['6Pi-III'][0]:
        mx['6Pi-III'] = (v, n, sorted(B))
    v = min(R['S_X'], R['S_Y'])
    if 'min(S_X,S_Y)' not in mx or v > mx['min(S_X,S_Y)'][0]:
        mx['min(S_X,S_Y)'] = (v, n, sorted(B))
    for k in ('S_X', 'S_Y', 'S_ZD'):
        if R[k] > 0:
            pres[k] += 1
    if R['S_X'] > 0 and R['S_Y'] > 0:
        pres['SXandSY'] += 1
    hard = [x for x in R['fails'] if not x.startswith('NOTE')]
    if R['fails']:
        allfails.append((n, sorted(B), R['fails']))
        print("FAIL/NOTE at", n, sorted(B), R['fails'], flush=True)
print("family %s, seed %d: %d multisets of the row counted over all signings (%d in twelve pairs, %d with single elements); by modulus: %s"
      % (fam, seed, cnt, kinds['pairs'], kinds['singles'], ", ".join("Z_%d: %d" % (k, v) for k, v in sorted(bymod.items()))))
print("   multisets with S_X, S_Y, S_ZD not empty: %d, %d, %d; with S_X and S_Y both not empty: %d" % (pres['S_X'], pres['S_Y'], pres['S_ZD'], pres['SXandSY']))
for k, v in mx.items():
    print("   largest %s met: %d at (%d, %s)" % (k, v[0], v[1], v[2]))
print("   failures or notes: %d" % len(allfails))
print("   %d s" % (time.time() - t0))
