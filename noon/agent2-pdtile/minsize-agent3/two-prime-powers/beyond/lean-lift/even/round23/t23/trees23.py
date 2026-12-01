"""Role T23: the generator of random trees of the twenty-one-element text (test_c21.py, functions tree and random_tree_multiset, copied by a command, with lib23 for lib21)."""
import lib23
def tree(rng, els, p, a, level=1, base=0, res=None, bias=0.5):
    """random residues modulo p^a for the elements els, level by level"""
    if res is None: res = {}
    if level > a:
        for x in els: res[x] = base
        return res
    k = len(els); r = rng.random(); els = list(els); rng.shuffle(els); digs = list(range(p)); rng.shuffle(digs); cls = {}
    if k == 1 or r < 0.25: cls[digs[0]] = els
    elif r < 0.25 + 0.35 * bias + 0.1:
        s = min(p - 1, k - 1) if rng.random() < 0.6 else rng.randint(1, min(p - 1, k - 1))     # single elements beside larger classes
        big = els[s:]; cut = len(big) if (rng.random() < 0.6 or len(big) < 4 or s + 2 > p) else rng.randint(2, len(big) - 2)
        j = 0
        for x in els[:s]: cls[digs[j]] = [x]; j += 1
        cls[digs[j]] = big[:cut]; j += 1
        if cut < len(big): cls[digs[j % p]] = cls.get(digs[j % p], []) + big[cut:]
    elif r < 0.8:
        nc = rng.randint(2, min(p, max(2, k // 2))); sizes = [2] * nc; left = k - 2 * nc                 # classes of at least two
        if left < 0: nc = max(1, k // 2); sizes = [2] * nc; left = k - 2 * nc
        for _ in range(left): sizes[rng.randrange(nc) if rng.random() < 0.6 else 0] += 1
        pos = 0
        for j, sz in enumerate(sizes): cls[digs[j]] = els[pos:pos + sz]; pos += sz
    else:
        for x in els: cls.setdefault(rng.randrange(p), []).append(x)
    for d, sub in cls.items(): tree(rng, sub, p, a, level + 1, base + d * p ** (level - 1), res, bias)
    return res
def random_tree_multiset(rng, m, n, bias):
    f = lib23.factor(n); mods = [p ** a for p, a in f.items()]; cols = [tree(rng, range(m), p, a, bias=bias) for p, a in f.items()]
    return [lib23.crt([c[t] for c in cols], mods) for t in range(m)]
