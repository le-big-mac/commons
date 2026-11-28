"""The counting step (a) of Lemma Y+ over families that graphs can have: a block without columns is one row, a block
without rows is one column (t_graph.py also lists blocks of several rows without columns, a superset; the referee's remark)."""
def families(p, q, minblock=(0, 0)):
    if p == 0 and q == 0:
        yield []; return
    for a in range(minblock[0], p + 1):
        for b in range(q + 1):
            if a + b == 0 or (a, b) < minblock: continue
            if (a == 0 and b != 1) or (b == 0 and a != 1): continue
            for rest in families(p - a, q - b, (a, b)):
                yield [(a, b)] + rest
for p, q in ((5, 5), (5, 7), (7, 7), (5, 11), (7, 11), (5, 13)):
    n = 0; hist = {}; zero = set()
    for fam in families(p, q):
        if sum(1 for a, b in fam if a) < 2 or sum(1 for a, b in fam if b) < 2: continue
        n += 1
        d = (p - 1) * (q - 1) + 3 - (sum(a * b for a, b in fam) + len(fam))
        hist[d] = hist.get(d, 0) + 1
        if d == 0: zero.add(tuple(fam))
    ok = zero == {((1, 1), (p - 1, q - 1)), ((0, 1), (1, 0), (p - 1, q - 1))} and all(d == 0 or d >= min(p, q) - 2 for d in hist)
    print(f'p, q = {p}, {q}: {n} families of graph components; deficit 0: {sorted(zero)}; smallest deficits {sorted(hist)[:4]}; claim holds: {ok}')
