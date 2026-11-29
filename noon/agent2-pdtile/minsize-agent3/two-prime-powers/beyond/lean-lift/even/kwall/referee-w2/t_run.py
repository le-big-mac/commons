# Referee's runs: generated decorations aimed at the events of W2; every check of chk.check on each.
# usage: t_run.py MODE SEED SECONDS
import random, sys, time
from ev import *
from chk import *

mode, seed, budget = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

WMENU = [(2, 0), (0, 2), (1, 1), (2, 2), (4, 0), (0, 4), (3, 1), (1, 3)]
WW = [4, 4, 1.5, 1, .5, .5, .2, .2]
ZMENU = [0, 2, 1, 4, 3]
ZW = [5, 3, .6, .3, .2]


def place_cand():
    return rng.choices(WMENU, WW)[0], rng.choices(ZMENU, ZW)[0]


def cell_cand(q):
    """a cell with an even number >= 2 of layer elements at every place"""
    if rng.random() < 0.6:
        base = place_cand()
        pl = [base] * q
        for _ in range(rng.choice([0, 0, 1, 1, 2])):
            pl[rng.randrange(q)] = place_cand()
    else:
        pl = [place_cand() for _ in range(q)]
    return [(n1, n2, n0) for (n1, n2), n0 in pl]


def cell_pairs(q):
    """a few pairs"""
    pl = [(0, 0, 0)] * q
    for _ in range(rng.choice([1, 1, 2])):
        t = rng.randrange(3)
        x = rng.randrange(q)
        a = list(pl[x])
        a[(t + 2) % 3] += 2          # index 0: class 1, 1: class 2, 2: class 0
        pl[x] = tuple(a)
    return pl


def cell_oddW(q):
    """one layer element at every place (alpha = 1), sometimes with elements of the class 0"""
    z = rng.choice([0, 0, 1, 2])
    t = rng.randrange(2)
    pl = []
    for x in range(q):
        tt = t if rng.random() < 0.8 else rng.randrange(2)
        zz = z if rng.random() < 0.85 else rng.choice([0, 1, 2])
        pl.append((1 - tt, tt, zz))
    return pl


def cell_oddB(q):
    """single elements of the class 0 at every place, or one of each class 1, 2 (beta = 1)"""
    kind = rng.randrange(3)
    pl = []
    for x in range(q):
        if kind == 0:
            pl.append((0, 0, 1))
        elif kind == 1:
            pl.append((1, 1, rng.choice([0, 0, 1])))
        else:
            pl.append((1, 1, 1))
        if rng.random() < 0.1:
            pl[-1] = (rng.choice([0, 1, 2]), rng.choice([0, 1, 2]), rng.choice([0, 1, 2]))
    return pl


def cell_e0(q):
    """aimed at E_0: equal class sums possible in the layer, the class 0 off by a constant"""
    menu = [(0, 0, 2), (1, 1, 2), (1, 1, 0), (2, 2, 2), (1, 1, 1), (0, 0, 1), (2, 2, 0), (1, 1, 3), (0, 0, 4), (3, 3, 2), (2, 0, 2)]
    base = rng.choice(menu)
    pl = [base] * q
    for _ in range(rng.choice([0, 1, 1, 2, 3])):
        pl[rng.randrange(q)] = rng.choice(menu)
    return pl


def cell_rand(q):
    pl = [(0, 0, 0)] * q
    for _ in range(rng.randint(1, 5)):
        x = rng.randrange(q)
        a = list(pl[x])
        a[rng.randrange(3)] += rng.choice([1, 1, 2])
        pl[x] = tuple(a)
    return pl


CELLK = dict(cand=cell_cand, pairs=cell_pairs, oddW=cell_oddW, oddB=cell_oddB, e0=cell_e0, rand=cell_rand)


def build(d, q, cellspec, zero_place_extra=0):
    """cellspec: dict cell -> list over the q places of (n1, n2, n0)."""
    m = d // 3
    m0 = m // q
    D = []
    for c, pl in cellspec.items():
        for x, (n1, n2, n0) in enumerate(pl):
            y = (c + m0 * x) % m
            D += [crt3(1, y, m)] * n1 + [crt3(2, y, m)] * n2 + [crt3(0, y, m)] * n0
    return D


def gen(d, q, kinds, maxcell, maxtot):
    m0 = (d // 3) // q
    for _try in range(300):
        cs = [0] + rng.sample(range(1, m0), len(kinds) - 1) if m0 > 1 else [0]
        if m0 > 1 and rng.random() < 0.25:
            cs = rng.sample(range(1, m0), len(kinds))       # zero cell holds only 0
        spec = {c: CELLK[kd](q) for c, kd in zip(cs, kinds)}
        D = build(d, q, spec)
        n1 = sum(1 for b in D if b % 3 == 1)
        n2 = sum(1 for b in D if b % 3 == 2)
        if n1 % 2 or n2 % 2 or len(D) > maxtot or len(D) == 0:
            continue
        if any(sum(map(sum, pl)) > maxcell for pl in spec.values()):
            continue
        return D
    return None


PLANS = {
    # mode: list of (label, d, q, list of kind-tuples, maxcell, maxtot, weight)
    'one': [('one cell, cand', 15, 5, [('cand',)], 18, 18, 5), ('one cell, e0', 15, 5, [('e0',)], 16, 16, 3),
            ('one cell, rand', 15, 5, [('rand',)], 16, 16, 1), ('one cell, oddB shapes', 15, 5, [('oddB',)], 16, 16, 1),
            ('one cell, cand', 21, 7, [('cand',)], 18, 18, 2), ('one cell, e0', 21, 7, [('e0',)], 17, 17, 1)],
    'two': [('cand + small', 75, 5, [('cand', 'pairs'), ('pairs', 'cand'), ('cand', 'rand'), ('cand', 'pairs', 'pairs'), ('cand', 'e0'), ('e0', 'cand')], 16, 40, 5),
            ('odd cells', 75, 5, [('oddW', 'oddW'), ('oddB', 'oddB'), ('oddW', 'oddW', 'pairs'), ('oddB', 'oddW', 'oddW'), ('oddW', 'oddW', 'oddB', 'oddB'), ('cand', 'oddB', 'oddB'), ('oddW', 'oddW', 'cand')], 16, 48, 5),
            ('e0 cells', 75, 5, [('e0', 'e0'), ('e0', 'pairs'), ('e0', 'e0', 'pairs'), ('e0',)], 16, 40, 2),
            ('one cell of 75, cand', 75, 5, [('cand',)], 16, 16, 1)],
    'big': [('two cand cells', 75, 5, [('cand', 'cand'), ('cand', 'cand', 'pairs'), ('cand', 'cand', 'cand')], 16, 48, 5),
            ('147: cand + small', 147, 7, [('cand', 'pairs'), ('pairs', 'cand'), ('cand',), ('cand', 'e0')], 18, 40, 2),
            ('147: odd cells', 147, 7, [('oddW', 'oddW'), ('oddB', 'oddB'), ('oddW', 'oddW', 'pairs'), ('oddW', 'oddW', 'oddB', 'oddB')], 18, 56, 2),
            ('147: two cand cells', 147, 7, [('cand', 'cand')], 18, 40, 1),
            ('375: cells', 375, 5, [('cand', 'pairs'), ('oddW', 'oddW'), ('e0', 'pairs'), ('cand', 'cand')], 16, 40, 1)],
}

plan = PLANS[mode]
fails, stats = [], {}
seen = set()
nval = Counter()
best = {}
while time.time() - t0 < budget:
    label, d, q, kts, maxcell, maxtot, w = rng.choices(plan, [p[-1] for p in plan])[0]
    kt = rng.choice(kts)
    D = gen(d, q, kt, maxcell, maxtot)
    if D is None:
        continue
    key = (d, tuple(sorted(D)))
    if key in seen:
        continue
    seen.add(key)
    rec = check(D, d, fails, stats, label)
    # validation of the method by cells on small cases
    if len(D) <= 14:
        a = direct(D, d)
        assert Fr(a[1], 2 ** len(D)) == rec['pE0'] and Fr(a[2], 2 ** len(D)) == rec['pE1'], (D, d)
        nval['compared with all signings'] += 1
        nval['of them E>0'] += a[0] > 0
    pE = rec['pE0'] + rec['pE1']
    bk = (label, d, rec.get('odd', -1) > 0, rec['k'])
    if pE > 0 and (bk not in best or pE > best[bk][0]):
        best[bk] = (pE, rec['pE0'], rec['pE1'], sorted(D))
    if fails and len(fails) > 20:
        break
print('mode', mode, 'seed', seed, 'seconds', round(time.time() - t0), 'different decorations', len(seen))
print('validation:', dict(nval))
show(stats, fails)
print('largest P(E) by (kind, d, odd cells?, k):')
for bk in sorted(best, key=str):
    print('  ', bk, [str(x) for x in best[bk][:3]], best[bk][3])
