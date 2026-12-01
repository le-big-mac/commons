# Referee's test of the inequality and of its steps on small multisets, exact counts.
# n = 2^k L.  Elements b = (r mod 2^k, x mod L) by CRT.
import random, sys
import numpy as np
import rfcount as rc

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ntrials = int(sys.argv[2]) if len(sys.argv) > 2 else 300
rng = random.Random(seed)


def crt(r, x, K, L):
    # b = r mod K, x mod L
    inv = pow(K, -1, L)
    return (r + K * (((x - r) * inv) % L)) % (K * L)


def sols(rows, m, rr):
    if not rows:
        return set(range(1 << m))
    rows = rc.indep(sorted(set(rows)), m)
    return set(int(s) for s in rc.solutions(rows, m, rr))


def twist(S, mask):
    return set(s ^ mask for s in S)


stats = dict(n=0, withbad=0, eq=0, const_first=0, const_mid=0, empty_class=0, allsame=0, viol=0, id1=0, id2=0, strict_gain=0)
slack = {}
for trial in range(ntrials):
    k = rng.choice([1, 2, 2, 3, 3, 4])
    L = rng.choice([3, 3, 5, 7, 9, 15, 15, 21, 45, 105])
    K = 1 << k
    n = K * L
    m = rng.randrange(3, 11)
    # residues modulo L: structured
    nb = rng.randrange(1, 4)
    base = [rng.randrange(L) for _ in range(nb)]
    xs = []
    for _ in range(m):
        x = rng.choice(base)
        if rng.random() < 0.6:
            x = (x + rng.choice(rc.divisors(L)) * rng.randrange(0, 3)) % L
        xs.append(x)
    # residues modulo 2^k: from a small random subset, so that digits can be constant and classes empty
    mode = rng.random()
    if mode < 0.25:
        pool = list(range(K))
    else:
        pool = rng.sample(range(K), rng.randrange(1, min(K, 4) + 1))
    if mode > 0.85 and k >= 2:
        # force a constant digit in the middle: digit 1 constant
        pool = [r for r in range(K) if (r >> 1) & 1 == 0]
    rs = [rng.choice(pool) for _ in range(m)]
    if len(sys.argv) > 3 and sys.argv[3] == 'struct':
        # single structures: for every prime of L one large class and p - 1 or fewer single elements; sparse digits
        L = rng.choice([15, 21, 35, 105, 45, 33])
        n = K * L
        m = rng.randrange(6, 12)
        xs = []
        fs = list(rc.factor(L).items())
        per = {}
        for p, a in fs:
            q = p ** a
            singles = rng.sample(range(m), min(m - 1, p - 1))
            per[q] = [0] * m
            for kk, i in enumerate(singles):
                per[q][i] = (kk + 1) * (q // p) if rng.random() < 0.9 else rng.randrange(q)
        for i in range(m):
            x = 0
            for q in per:
                Lq = L // q
                x += per[q][i] * Lq * pow(Lq, -1, q)
            xs.append(x % L)
        rs = [0] * m
        for j in range(k):
            for i in rng.sample(range(m), rng.choice([0, 1, 1, 2, 2, 3])):
                rs[i] |= 1 << j
    B = [crt(r, x, K, L) for r, x in zip(rs, xs)]
    rr = random.Random(trial)
    sets = rc.bad_sets(B, n, seed=trial)
    bad = set()
    for d, arr in sets.items():
        bad |= set(int(s) for s in arr)
    A_e = {e: set(int(s) for s in sets.get(e, [])) for e in rc.divisors(L)}
    A = set().union(*A_e.values())
    # patterns t_j as masks
    t = [None] + [sum(1 << i for i in range(m) if (rs[i] >> (j - 1)) & 1) for j in range(1, k + 1)]
    full = (1 << m) - 1
    # C_j(e) from the definition: every class modulo 2^j vanishes at e
    Rfull = {e: rc.rows_for(xs, e) for e in rc.divisors(L)}
    C = {}
    for j in range(0, k + 1):
        classes = {}
        for i in range(m):
            classes.setdefault(rs[i] % (1 << j), []).append(i)
        if len(classes) < (1 << j):
            stats['empty_class'] += 1
        for e in rc.divisors(L):
            rows = []
            for c, idx in classes.items():
                for r in Rfull[e]:
                    v = [0] * m
                    for i in idx:
                        v[i] = r[i]
                    if any(v):
                        rows.append(tuple(v))
            C[(j, e)] = sols(rows, m, rr)
    for e in rc.divisors(L):
        assert C[(0, e)] == A_e[e]
    # step 1: bad at 2^j e  <=>  t_j eps in C_(j-1)(e)
    for j in range(1, k + 1):
        for e in rc.divisors(L):
            got = set(int(s) for s in sets.get((1 << j) * e, []))
            assert got == twist(C[(j - 1, e)], t[j]), ('step 1', B, n, j, e)
            stats['id1'] += 1
            # step 2
            assert C[(j, e)] == (C[(j - 1, e)] & twist(C[(j - 1, e)], t[j])), ('step 2', B, n, j, e)
            for i in range(1, j + 1):
                assert twist(C[(j, e)], t[i]) == C[(j, e)]
            stats['id2'] += 1
    V = {j: set().union(*[C[(j - 1, e)] for e in rc.divisors(L)]) for j in range(1, k + 2)}
    # step 3
    u = set(V[1])
    for j in range(1, k + 1):
        u |= twist(V[j], t[j])
    assert u == bad, ('step 3', B, n)
    # the bound with the lowest digit that is not constant
    stats['n'] += 1
    if bad:
        stats['withbad'] += 1
    nonconst = [j for j in range(1, k + 1) if t[j] not in (0, full)]
    if not nonconst:
        stats['allsame'] += 1
        assert bad == A, ('all congruent', B, n)
        continue
    j0 = nonconst[0]
    if j0 > 1:
        stats['const_first'] += 1
    if any(t[j] in (0, full) for j in range(j0 + 1, k + 1)):
        stats['const_mid'] += 1
    chi = t[j0]
    W = set()
    for e in rc.divisors(L):
        W |= (A_e[e] & twist(A_e[e], chi))
    X = len(A & twist(A, chi)) - len(W)
    bound = 2 * len(A) - X
    if len(bad) > bound:
        stats['viol'] += 1
        print('VIOLATION', B, n, len(bad), bound)
    if len(bad) == bound and bad:
        stats['eq'] += 1
    if bad and X > 0:
        stats['strict_gain'] += 1
    slack[bound - len(bad)] = slack.get(bound - len(bad), 0) + 1
    # twice (section 16) as a check of the counter
    assert len(bad) <= 2 * len(A)
print('seed', seed, stats)
print('bound minus count: (value, multisets)', sorted(slack.items())[:12])
