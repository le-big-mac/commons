"""Role K21, after the referee's report.  Proposition 5' (the referee's item 7): S_3, S_5, S_7 not pairwise
disjoint, by the kind of overlap:  at most 247478 when S_3 meets S_5;  at most 247542 when S_3 is disjoint from S_5
and meets S_7;  at most 247556 otherwise (S_3 disjoint from both, S_5 meets S_7).
Systems of single elements at the seven primes 3, 5, 7, 11, 13, 17, 19 (level 1), aimed at the cases of the proof:
T_11 holds S_3 u S_5 u S_7 when it fits; T_13 holds S_3 u S_7 (first kind), S_3 u S_5 (second kind), or as much as
fits; filled up at random; T_17, T_19 at random.  The kind is READ from the sets of the multiset (setm21.predict),
not from the builder.  Each system is counted from the definition (lib21, every divisor) and by the description;
ASSERTED: the two counts are equal, and the count is at most the number of its kind.  First: the referee's two
explicit systems (its sets, from its file explicit.out; built and counted here), ASSERTED to have 247478 and 247542.
usage: nd21b.py SEED SECONDS"""
import sys, time, random
import lib21, setm21
M = 21
BOUND = {'S_3 meets S_5': 247478, 'S_3 apart from S_5, meets S_7': 247542, 'S_3 apart from both, S_5 meets S_7': 247556}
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
def system(A3, A5, A7, t11, t13, t17, t19):
    return make([single(3, A3), single(5, A5), single(7, A7), pieces(11, [sorted(t11)]), pieces(13, [sorted(t13)]), pieces(17, [sorted(t17)]), pieces(19, [sorted(t19)])])
def kind_and_count(B, n):
    pr = setm21.predict(B, n); assert pr is not None and not pr['disjoint']
    S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]
    kind = 'S_3 meets S_5' if S3 & S5 else ('S_3 apart from S_5, meets S_7' if S3 & S7 else 'S_3 apart from both, S_5 meets S_7')
    tot = lib21.count(B, n); assert tot == 2 * int(pr['all'].sum()), (B, n)
    assert tot <= BOUND[kind], ("Proposition 5'", kind, B, n, tot)
    return kind, tot, {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
# the referee's two explicit systems
for name, want, sets in (('S_3 meets S_5', 247478, ([0, 1], [1, 2, 3, 4], [5, 6, 7, 8, 9, 10], list(range(11)), [0, 1, 5, 6, 7, 8, 9, 10, 11], [12, 13, 14, 15, 16], [17, 18, 19])),
                         ('S_3 apart from S_5, meets S_7', 247542, ([0, 1], [2, 3, 4, 5], [0, 6, 7, 8, 9, 10], list(range(11)), [0, 1, 2, 3, 4, 5, 11, 12, 13], [14, 15, 16, 17, 18], [14, 19, 20]))):
    B, n = system(*sets); kind, tot, z = kind_and_count(B, n)
    assert kind == name and tot == want, (name, kind, tot)
    print("the referee's system for \"%s\": S_3, S_5, S_7, T_11, T_13, T_17, T_19 = %s on Z_%d: %d by my counter = by the description = %d (ASSERTED); |Z_11|, |Z_13|, |Z_17|, |Z_19| = %s" % (name, sets, n, tot, want, ', '.join(str(z[q]) for q in (11, 13, 17, 19))))
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
cnt = {k: 0 for k in BOUND}; best = {k: 0 for k in BOUND}; hits = {k: 0 for k in BOUND}; first = {}; zmax = {k: (0, 0) for k in BOUND}
def fill(cores, size):
    core = set()
    for c in cores:
        if len(c) <= size: core = set(c); break
    rest = [t for t in range(M) if t not in core]; rng.shuffle(rest)
    return core | set(rest[:size - len(core)])
while time.time() - t0 < SECS:
    els = list(range(M)); rng.shuffle(els); r = rng.random()
    if r < 0.45:        # S_3 meets S_5
        A5 = set(els[0:4]); A3 = {els[0], els[1]} if rng.random() < 0.5 else {els[0], els[4]}
        A7 = set(els[5:11]) if rng.random() < 0.85 else set(els[3:9])
        t11 = fill([A3 | A5 | A7, A3 | A7, A5 | A7], 11) if rng.random() < 0.9 else fill([A5 | A7, A3 | A7], 11)
        t13 = fill([A3 | A7], 9) if rng.random() < 0.8 else fill([A3 | A5 | A7, A3 | A5, set()], 9)
    elif r < 0.85:      # S_3 apart from S_5, meets S_7
        A7 = set(els[0:6]); A3 = {els[0], els[1]} if rng.random() < 0.5 else {els[0], els[6]}
        A5 = set(els[7:11]) if rng.random() < 0.85 else set(els[2:6])
        t11 = fill([A3 | A5 | A7, A3 | A5, A5 | A7], 11) if rng.random() < 0.9 else fill([A3 | A5], 11)
        t13 = fill([A3 | A5], 9) if rng.random() < 0.85 else fill([A3 | A7, set()], 9)
    else:               # S_3 apart from both, S_5 meets S_7
        s = rng.choice([1, 2, 2, 3, 4]); A3 = set(els[0:2]); A5 = set(els[2:6]); A7 = set(els[6 - s:12 - s])
        t11 = fill([A3 | A5 | A7, A3 | A5], 11); t13 = fill([A3 | A5 | A7, A3 | A5], 9) if rng.random() < 0.6 else fill([A3 | A5], 9)
    B, n = system(A3, A5, A7, t11, t13, fill([set()], 5), fill([set()], 3))
    kind, tot, z = kind_and_count(B, n)
    cnt[kind] += 1; best[kind] = max(best[kind], tot); zmax[kind] = max(zmax[kind], (z[11], z[13]))
    if tot == BOUND[kind]:
        hits[kind] += 1
        if kind not in first: first[kind] = (sorted(A3), sorted(A5), sorted(A7), sorted(t11), sorted(t13))
print('seed %s, %d s: systems with S_3, S_5, S_7 not pairwise disjoint: %d, each counted from the definition = by the description and each at most the number of its kind (ASSERTED)' % (sys.argv[1], int(time.time() - t0), sum(cnt.values())))
for k in BOUND:
    print('   %s: %d systems, count <= %d ASSERTED; the largest count met: %d; the number %d met %d times%s; the largest (|Z_11|, |Z_13|) met: %s' % (k, cnt[k], BOUND[k], best[k], BOUND[k], hits[k], ('; first at S_3, S_5, S_7, T_11, T_13 = %s' % (first[k],)) if k in first else '', zmax[k]))
