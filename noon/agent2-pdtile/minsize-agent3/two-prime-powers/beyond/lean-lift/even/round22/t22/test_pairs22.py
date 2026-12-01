"""T22: tests of Lemmas P146, P128, P1010 by exact counts.  usage: test_pairs22.py SEED SECONDS WHAT [MOD ...]
WHAT: p146 | p128 | p1010.  For the two classes (multisets on one odd modulus) the sets of signings bad at each
divisor > 1 are formed exactly (tlib22.bad_table; all 2^r signings of a class); the pairs of bad signings, both bad
at one common divisor, not both of sum 0, are counted.  ASSERTED for every pair of classes: the count is at most the
lemma's number, and at most the number of the CASE of the proof in which the pair of classes lies (by the split
levels and the 3-splits: the function `case_cap`).  Starts: classes from random trees of 3-splits (tlib22) or from
small palettes (T20's start), then a climb of 40 steps for the count."""
import sys, time, random
import numpy as np
import lib22, tlib22, tables22, after22
seed, secs, what = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
SEEDC = None
for _x in sys.argv[4:]:
    if _x.startswith("seed="): _a, _b = _x[5:].split(":"); SEEDC = (int(_a), [int(t) for t in _b.split(",")])      # the class C is this multiset (scaled to the modulus) in every start, and stays
MODS = [int(x) for x in sys.argv[4:] if "=" not in x] or [81, 243, 729, 135, 405, 1215, 189, 567]
rng = random.Random(seed)
SIZES = {'p146': (14, 6), 'p128': (12, 8), 'p1010': (10, 10)}[what]
CAP, DET = {'p146': tables22.P146, 'p128': tables22.P128, 'p1010': after22.P1010b}[what]()      # AFTER THE REPORTS: P1010 with the sharper case numbers (the third referee's (c), (d))
if what == 'p146': CAP = after22.P146b()[0]                                                           # and P146 with the top case by the third referee's (e)
_T = {}
def tab(A, n):
    key = (tuple(A), n)
    if key not in _T:
        if len(_T) > 400: _T.clear()
        divs = [d for d in lib22.divisors(n) if d > 1]; t = tlib22.bad_table(A, divs)
        _T[key] = (divs, np.array([t[d] for d in divs]), tlib22.signs(len(A)).sum(axis=1))
    return _T[key]
def case_cap(cls, n):
    """the number of the case of the proof for this pair of classes"""
    (jC, sC, _), (jK, sK, _) = tlib22.split3(cls[0], n), tlib22.split3(cls[1], n)
    INF = 10 ** 9; jC = INF if jC is None else jC; jK = INF if jK is None else jK
    if what == 'p1010':
        lt, eq, inf = DET
        if jC == jK == INF: return inf
        if jC == jK: return eq[(sC, sK)]
        return lt[sC] if jC < jK else lt[sK]
    c1, c2, c3 = DET
    _, T1, s1 = tab(cls[1], n); okempty = not (T1.any(axis=0) & (s1 != 0)).any()       # AFTER THE REPORTS (the third referee, change 1): O_K is decided from the count
    if okempty: return c1
    if jK <= jC: return c2 if what == "p146" else c2[sK]
    if what == "p146" and sC == (10, 2, 2):                                             # the third referee (e): the top case by the split level of the class of ten
        parts = tlib22.split3(cls[0], n)[2]; X = [cls[0][i] for i in parts[0]]; jX = tlib22.split3(X, n)[0]; jX = INF if jX is None else jX
        return after22.P146_TOP_ABOVE if jK > jX else after22.P146_TOP_BELOW
    return c3[sC]
def count(cls, n):
    (divs, T0, s0), (_, T1, s1) = tab(cls[0], n), tab(cls[1], n)
    M = (T0.astype(np.int32).T @ T1.astype(np.int32)) > 0
    M &= ~((s0 == 0)[:, None] & (s1 == 0)[None, :])
    return int(M.sum())
def start(n):
    if SEEDC:
        assert n % SEEDC[0] == 0 and len(SEEDC[1]) == SIZES[0]
        return [[(x * (n // SEEDC[0])) % n for x in SEEDC[1]], tlib22.built_class(rng, n, SIZES[1], lead=[0] * rng.choice([0, 1, 1, 2, 2, 3]), palsize=rng.choice([1, 1, 2, 3]), pairs=rng.choice([0.5, 1.0]))]
    if rng.random() < 0.6:
        cls = []
        for r in SIZES:
            lead = [0] * rng.choice([0, 0, 1, 1, 2]); cls.append(tlib22.built_class(rng, n, r, lead=lead, palsize=3))
        return cls
    qs = [q for p, q in lib22.ppfac(n)]; cls = []
    for r in SIZES:
        pal = {q: rng.sample(range(q), rng.randint(1, min(q, 5))) for q in qs}; A = []
        while len(A) < r:
            v = tlib22.crt([(q, rng.choice(pal[q])) for q in qs])
            A += [v] * (2 if len(A) + 2 <= r and rng.random() < 0.75 else 1)
        cls.append(A)
    return cls
t0 = time.time(); best = (0, None); nb = 0; hist = {}; near = (10 ** 9, None)
while time.time() - t0 < secs:
    n = rng.choice(MODS); cls = start(n); cur = count(cls, n); nb += 1
    cc = case_cap(cls, n); assert cur <= cc <= CAP, (cls, n, cur, cc)
    for _ in range(40):
        if time.time() - t0 > secs: break
        new = [list(A) for A in cls]; t = 1 if SEEDC else rng.randrange(2); i = rng.randrange(len(new[t])); old = new[t][i]
        x = rng.choice([rng.randrange(n), new[t][rng.randrange(len(new[t]))], (old + (n // rng.choice([p for p, q in lib22.ppfac(n)])) * rng.randrange(1, 3)) % n, (old + 9 * rng.randrange(n // 9)) % n, (old + 3 * rng.randrange(n // 3)) % n])
        for jx in [jj for jj in range(len(new[t])) if new[t][jj] == old][:(2 if rng.random() < 0.8 else 1)]: new[t][jx] = x
        v = count(new, n); nb += 1; cc = case_cap(new, n); assert v <= cc <= CAP, (new, n, v, cc)
        if v and cc - v < near[0]: near = (cc - v, (n, [sorted(A) for A in new], v, cc))
        if v >= cur: cls, cur = new, v
    if cur > best[0]: best = (cur, (n, [sorted(A) for A in cls], [tlib22.split3(A, n)[:2] for A in cls]))
    hist[cur] = hist.get(cur, 0) + 1
print('%s: sizes %s, seed %d%s, moduli %s: %d counts in %.0f seconds, no assertion failed; the lemma\'s number %d; the largest count met %d at %s' % (what, SIZES, seed, ', the class C fixed (scaled from Z_%d): %s' % SEEDC if SEEDC else '', MODS, nb, time.time() - t0, CAP, best[0], best[1]))
print('   nearest to the number of its own case: %d below, at %s' % near)
print('   the best count of each start (the five largest, with the number of starts): %s' % sorted(hist.items(), reverse=True)[:5])
