"""Role K21.  Proposition 5 (S_3, S_5, S_7 not pairwise disjoint: at most 247556): systems of single elements at the
seven primes 3, 5, 7, 11, 13, 17, 19 (level 1) in which two of the sets S_3, S_5, S_7 meet, aimed at the cases of the
proof: S_5 and S_7 share s = 1..4 elements with S_3 apart from both (most of the systems), S_3 meets S_7, S_3 meets
S_5; T_11 holds as much of S_3 u S_5 u S_7 as fits, T_13 too (or S_3 u S_5 only), filled up at random; T_17 and T_19
at random.  Each system is counted from the definition (lib21, every divisor) and by the description (setm21);
ASSERTED: the two counts are equal, and the count is at most 247556.   usage: nd21.py SEED SECONDS"""
import sys, time, random
import lib21, setm21
M = 21
def single(p, S):
    S = sorted(S); assert len(S) == p - 1
    return (p, [1 + S.index(t) if t in S else 0 for t in range(M)])
def pieces(q, Ts):
    res = [None] * M; j = 0
    for T in Ts:
        for t in T: res[t] = j
        j += 1
    for t in range(M):
        if res[t] is None: res[t] = j; j += 1
    assert j == q, (q, j)
    return (q, res)
def make(cols):
    mods = [c[0] for c in cols]; n = 1
    for x in mods: n *= x
    return [lib21.crt([c[1][t] for c in cols], mods) for t in range(M)], n
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
n_sys = 0; hist = {}; bykind = {}; best = {}
while time.time() - t0 < SECS:
    els = list(range(M)); rng.shuffle(els)
    kind = rng.choice(['57'] * 6 + ['37', '35'])
    if kind == '57':
        s = rng.choice([1, 2, 2, 3, 3, 4, 4]); A3 = set(els[0:2]); A5 = set(els[2:6]); A7 = set(els[6 - s:12 - s]); key = 'S_5 and S_7 share %d' % s
    elif kind == '37':
        A7 = set(els[0:6]); A3 = set(els[0:2]) if rng.random() < 0.5 else {els[0], els[6]}; A5 = set(els[7:11]); key = 'S_3 meets S_7'
    else:
        A5 = set(els[0:4]); A3 = set(els[0:2]) if rng.random() < 0.5 else {els[0], els[4]}; A7 = set(els[5:11]) if rng.random() < 0.5 else set(els[2:8]); key = 'S_3 meets S_5'
    V = A3 | A5 | A7
    def fill(cores, size):
        core = set()
        for c in cores:
            if len(c) <= size: core = set(c); break
        rest = [t for t in range(M) if t not in core]; rng.shuffle(rest)
        return core | set(rest[:size - len(core)])
    t11 = fill([V, A3 | A5 | A7 if rng.random() < 0.5 else A3 | A7, A3 | A5], 11) if rng.random() < 0.9 else fill([A3 | A5], 11)
    t13 = fill([V, A3 | A5], 9) if rng.random() < 0.7 else fill([A3 | A5], 9)
    B, n = make([single(3, A3), single(5, A5), single(7, A7), pieces(11, [t11]), pieces(13, [t13]), pieces(17, [fill([set()], 5)]), pieces(19, [fill([set()], 3)])])
    pr = setm21.predict(B, n); assert pr is not None and not pr['disjoint']
    tot = lib21.count(B, n); assert tot == 2 * int(pr['all'].sum()), (B, n)
    assert tot <= 247556, ('Proposition 5', B, n, tot)
    n_sys += 1; hist[tot] = hist.get(tot, 0) + 1; bykind[key] = bykind.get(key, 0) + 1; best[key] = max(best.get(key, 0), tot)
print('seed %s, %d s: systems with S_3, S_5, S_7 not pairwise disjoint: %d, each counted from the definition = by the description and each <= 247556 (ASSERTED); by kind (systems, largest count): %s; how often 247556: %d; the five largest counts met: %s' % (sys.argv[1], int(time.time() - t0), n_sys, sorted((k, bykind[k], best[k]) for k in bykind), hist.get(247556, 0), sorted(hist, reverse=True)[:5]))
