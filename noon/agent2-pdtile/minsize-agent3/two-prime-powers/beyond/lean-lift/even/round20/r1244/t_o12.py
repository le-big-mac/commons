"""R1244: test of Statement O12+ (twelve elements: |O*(X)| is at most the sum of the columns II and III of T12's
Theorem A for the 3-split of X; at most 146).  O*(X) from the definition (p20.Ostar: all 4096 signings).
ASSERTED for every multiset: |O*(X)| <= the number of its 3-split.   usage: t_o12.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import lib20, p20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
O12 = {(12,): 0, (11, 1): 0, (10, 2): 84, (9, 3): 126, (8, 4): 48, (7, 5): 144, (6, 6): 84, (10, 1, 1): 92, (9, 2, 1): 0, (8, 3, 1): 78, (8, 2, 2): 146,
       (7, 4, 1): 70, (7, 3, 2): 98, (6, 5, 1): 80, (6, 4, 2): 144, (6, 3, 3): 126, (5, 5, 2): 96, (5, 4, 3): 140, (4, 4, 4): 130}
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def tree(m, level, maxlevel):
    """m digit strings for the levels level .. maxlevel-1 of the 3-tree, from random splits (after T20's test_rows20.py)"""
    if level >= maxlevel: return [[] for _ in range(m)]
    if m <= 1 or rng.random() < (0.1 if m > 5 else 0.35):
        d = rng.randrange(3); return [[d] + t for t in tree(m, level + 1, maxlevel)]
    r = rng.random()
    if m >= 3 and r < 0.2: parts = (m - 2, 1, 1)
    elif m >= 4 and r < 0.3: parts = (m - 2, 2)
    elif m >= 3 and r < 0.5: parts = (m - 2 * (m // 3), m // 3, m // 3)
    elif m >= 6 and r < 0.75: parts = (m - 4, 2, 2)
    elif m >= 6 and r < 0.85: parts = (m - 6, 4, 2) if m > 6 else (2, 2, 2)
    else:
        a = rng.randint(1, m - 1); b = rng.randint(0, m - a); parts = tuple(x for x in (a, b, m - a - b) if x)
    out = []
    for d, k in zip(rng.sample(range(3), len(parts)), parts): out += [[d] + t for t in tree(k, level + 1, maxlevel)]
    return out
def gen():
    n = rng.choice([27, 81, 45, 135, 135, 405, 63, 189, 315, 945, 945, 2835]); a = p20.v3(n); rest = [q for p, q in lib20.ppfac(n) if q % 3]
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 5))) for q in rest}; memo = {}; X = []
    shape = rng.random()
    for dg in tree(12, 0, a):
        key = tuple(dg) if rng.random() < 0.85 else (tuple(dg), rng.random())
        if key not in memo: memo[key] = [(q, rng.choice(pal[q])) for q in rest]
        X.append(crt([(3 ** a, sum(d * 3 ** i for i, d in enumerate(dg)))] + memo[key]))
    if shape < 0.3:                                    # the structure of T12's Theorem C: ((4,2,2,2,2); 0) at 5 over pairs
        if n % 5 == 0:
            X.sort(key=lambda x: x % 3 ** a); lab = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
            if rng.random() < 0.5: X = X[8:] + X[:8]
            q5 = 5; m = n // q5; X = [crt([(n // q5, x % (n // q5)), (q5, l)]) for x, l in zip(X, lab)]
    return n, X
NAMED = [(45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]), (45, [5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20]), (45, [5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38])]
t0 = time.time(); top = {}; cnt = Counter(); k = 0
while time.time() - t0 < secs:
    n, X = NAMED[k] if k < len(NAMED) else gen(); k += 1
    j, cls = p20.split3(X, n); s = tuple(sorted((len(c) for c in cls), reverse=True)); o = int(p20.Ostar(X, n).sum()); cnt[s] += 1
    assert o <= O12[s] <= 146, ('O12+', X, n, s, o)
    if o > top.get(s, (-1,))[0]: top[s] = (o, n, sorted(X))
    if k <= len(NAMED): print('named: Z_%d %s 3-split %s |O*| = %d' % (n, X, s, o))
print('seed %d: %d multisets of twelve elements in %.0f seconds; no assertion failed' % (seed, sum(cnt.values()), time.time() - t0))
print('| 3-split | multisets | largest |O*| met | number of Statement O12+ |'); print('|---|---|---|---|')
for s in O12: print('|', str(s).replace(' ', ''), '|', cnt[s], '|', top.get(s, ('-',))[0], '|', O12[s], '|')
for s in ((8, 2, 2), (6, 4, 2), (7, 5), (5, 4, 3), (4, 4, 4)):
    if s in top: print('   %s: %d on Z_%d %s' % (s, top[s][0], top[s][1], top[s][2]))
