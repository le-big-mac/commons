s = open('tt.py').read()
old = """    while time.time() - t0 < secs:
        pq, rs = rng.sample(pairs, 2)
        if not pools[pq] or not pools[rs]: continue
        X, Y = rng.choice(pools[pq]), rng.choice(pools[rs])
        if rng.random() < .5: Y = [(a, b, -s) for a, b, s in Y]
        sh = set(pq) & set(rs)
"""
new = """    for pq in pairs: pools[pq] = pools[pq] + [[(a, b, -s) for a, b, s in X] for X in pools[pq]]
    byplus = {pq: {} for pq in pairs}; bymarg = {}
    for pq in pairs:
        for X in pools[pq]:
            byplus[pq].setdefault(sum(1 for c in X if c[2] == 1), []).append(X)
            for pos in (0, 1):
                d = {}
                for c in X: d.setdefault(c[pos], [0, 0])[0 if c[2] == 1 else 1] += 1
                bymarg.setdefault((pq, pq[pos], tuple(sorted(tuple(v) for v in d.values()))), []).append(X)
    while time.time() - t0 < secs:
        pq, rs = rng.sample(pairs, 2)
        if not pools[pq] or not pools[rs]: continue
        X = rng.choice(pools[pq])
        sh = set(pq) & set(rs)
        if not sh:
            cands = byplus[rs].get(sum(1 for c in X if c[2] == 1), [])
        else:
            p0 = list(sh)[0]; pos = pq.index(p0); d = {}
            for c in X: d.setdefault(c[pos], [0, 0])[0 if c[2] == 1 else 1] += 1
            cands = bymarg.get((rs, p0, tuple(sorted(tuple(v) for v in d.values()))), [])
        if not cands: continue
        Y = rng.choice(cands)
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('tt.py', 'w').write(s)
print("ok")
