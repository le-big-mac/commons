p = 'test_rows20.py'; s = open(p).read()
old = "t0 = time.time()\nif kind == 'named':"
new = '''def tree(m, level, maxlevel):
    """m digit strings for the levels level .. maxlevel-1 of the 3-tree, from random splits (test_l1715.py's)"""
    if level >= maxlevel: return [[] for _ in range(m)]
    if m <= 1 or rng.random() < (0.15 if m > 5 else 0.4):
        d = rng.randrange(3); return [[d] + t for t in tree(m, level + 1, maxlevel)] if m > 1 and rng.random() < 0.3 else [[d] + [rng.randrange(3) for _ in range(maxlevel - level - 1)]] * m
    r = rng.random()
    if m >= 3 and r < 0.35: parts = (m - 2, 1, 1)
    elif m >= 4 and r < 0.5: parts = (m - 2, 2)
    elif m >= 3 and r < 0.7: parts = (m - 2 * (m // 3), m // 3, m // 3)
    elif m >= 6 and r < 0.8: parts = (m - 4, 2, 2)
    else:
        a = rng.randint(1, m - 1); b = rng.randint(0, m - a); parts = tuple(x for x in (a, b, m - a - b) if x)
    out = []
    for d, k in zip(rng.sample(range(3), len(parts)), parts): out += [[d] + t for t in tree(k, level + 1, maxlevel)]
    return out
def gen_built(n, s):
    """first split s at level 1; inside each class the 3-adic digits from a random tree of splits; other primes by palette"""
    a = v3(n); rest = [q for p, q in lib20.ppfac(n) if q % 3]; B = []
    for r, k in zip(rng.sample(range(3), len(s)), s):
        pal = {q: rng.sample(range(q), rng.randint(1, min(q, 4))) for q in rest}; memo = {}
        for dg in tree(k, 1, a):
            key = tuple(dg) if rng.random() < 0.85 else (tuple(dg), rng.random())
            if key not in memo: memo[key] = [(q, rng.choice(pal[q])) for q in rest]
            B.append(lib_crt([(3 ** a, (r + sum(d * 3 ** (i + 1) for i, d in enumerate(dg))) % 3 ** a)] + memo[key]))
    return B
t0 = time.time()
if kind == 'named':'''
assert old in s; s = s.replace(old, new)
old = "    pool = [s for s in SPLITS if len(s) > 1 and (kind == 'all' or (kind == 'even') == all(x % 2 == 0 for x in s))]\n"
new = "    pool = [s for s in SPLITS if len(s) > 1 and (kind in ('all', 'built') or (kind == 'even') == all(x % 2 == 0 for x in s))]\n    if kind == 'built': pool = [s for s in pool if not all(x % 2 == 0 for x in s)] * 3 + pool\n"
assert old in s; s = s.replace(old, new)
old = "        B = gen(n, s)\n        if rng.random() < 0.3:"
new = "        B = gen(n, s) if kind != 'built' else gen_built(n, s)\n        if kind != 'built' and rng.random() < 0.3:"
assert old in s; s = s.replace(old, new)
s = s.replace("KIND: named | all | even | odd", "KIND: named | all | even | odd | built (the classes from random trees of 3-splits; added after the first runs)")
open(p, 'w').write(s); print('kind built added')
