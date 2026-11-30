# Referee: every structure of 11 (and of 13) with R = 0 for sixteen elements at level 1, with residues modulo 5 and 7 (and 11)
# laid so that the single elements are mostly congruent and the larger classes spread; which structures have N_11, N_13 nonempty.
import sys, time, random
src = open('/home/agent3/lean/lift-check/even/seventeen/referee-t17b/c16-tests.py').read().split('\nT0 = time.time()')[0]
exec(src)
rng = random.Random(int(sys.argv[1])); seconds = float(sys.argv[2])
def parts(n, k, hi=None):
    hi = n if hi is None else hi
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(hi, n - (k - 1)), 0, -1):
        if a * k < n: break
        for rest in parts(n - a, k - 1, a):
            yield (a,) + rest
hist = {}
t1 = time.time()
while time.time() - t1 < seconds:
    q = rng.choice((11, 13))
    st = rng.choice(list(parts(M, q)))
    others = rng.choice(((5,), (5, 7), (5,), (5, 7))) if q == 11 else rng.choice(((5,), (5, 7), (5, 11), (5,)))
    colq = [t for t, k in enumerate(st) for _ in range(k)]
    cols = [colq]
    for p in others:
        common = rng.randrange(p)
        col = []
        pos = 0
        for t, k in enumerate(st):
            if k == 1:
                col.append(common if rng.random() < 0.93 else rng.randrange(p))
            else:
                mode = rng.choice(('spread', 'spread', 'same', 'rand'))
                if mode == 'spread':
                    pool = [x for x in range(p) if x != common]; rng.shuffle(pool)
                    pool = pool + [common] * k
                    col += pool[:k] if rng.random() < 0.7 else [common] * (k - min(k, p - 1) + rng.choice((0, 1, 2))) + pool[:max(0, min(k, p - 1) - rng.choice((0, 1, 2)))]
                    col = col[:pos + k] + [common] * (pos + k - len(col))
                elif mode == 'same':
                    col += [common] * k
                else:
                    col += [rng.randrange(p) for _ in range(k)]
            pos += k
        cols.append(col)
    mods = (q,) + tuple(others)
    n = 1
    for x in mods: n *= x
    D = [crt([c[i] for c in cols], mods) for i in range(M)]
    res, _, _ = analyse(D, n, 'structures of %d with R = 0' % q)
    key = (q, st, res['all'][q])
    hist[key] = hist.get(key, 0) + 1
print('(prime, structure, |N_q|): how often')
for k in sorted(hist):
    if k[2]:
        print('  ', k, hist[k])
print('structures laid:', sorted({(k[0], k[1]) for k in hist}))
print('== cases by kind ==')
for k in sorted(ncase):
    print('  ', k, ':', ncase[k])
print('== largest values met ==')
for k in sorted(stats):
    print('  ', k, ':', stats[k])
print('== failures:', len(fails), '==')
for x in fails[:10]:
    print('  ', x)
