# t_h14.py -- Lemma H on fourteen-element sub-multisets alone, exact counts with the referee's counter.
# usage: t_h14.py SEED SECONDS
# B heavy with sizes s at level 1 or 2 of 5; A = B without four elements (vector a); deeper digits of 5 and residues
# modulo 7, 49, 11, 13 random, low-entropy, or aligned as the exceptional vectors need.  Asserted for each A:
#   |N°(A)| at most the number of Lemma H for (s, a) (0 for a vector not listed), and in case (a) five equal sums +-2.
import sys, time, random, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
# moduli as lists of prime powers (5-part first)
MODS = [(5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 7, 13), (125, 7), (25, 49), (25, 7, 11), (5, 49, 11), (5, 11), (5, 13), (25, 11), (25, 13), (5, 11, 13), (25,), (125,)]


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


KS = list(comps(4, 5))


def bound(s, a):
    """Lemma H's number for N°(A); kind"""
    srt = tuple(sorted(a, reverse=True))
    if min(a) > 0 and all(x % 2 == 0 for x in a):
        return (32 if srt == (4, 4, 2, 2, 2) else 30), 'a'
    if min(a) > 0:
        if s == (6, 4, 4, 2, 2) and a == (6, 3, 3, 1, 1):
            return 18, 'b'
        if s == (8, 4, 2, 2, 2) and a == (8, 3, 1, 1, 1):
            return 18, 'b'
        if s == (6, 6, 2, 2, 2) and a in ((6, 5, 1, 1, 1), (5, 6, 1, 1, 1)):
            return 20, 'b'
        if s == (10, 2, 2, 2, 2) and a == (10, 1, 1, 1, 1):
            return 22, 'b'
        return 0, '-'
    if s == (6, 6, 2, 2, 2) and a[0] == 5 and a[1] == 5 and sorted(a[2:]) == [0, 2, 2]:
        return 8, 'c'
    if s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]:
        return 8, 'c'
    return 0, '-'


LISTED = {s: [k for k in KS if all(x <= y for x, y in zip(k, s)) and bound(s, tuple(y - x for x, y in zip(k, s)))[1] != '-'] for s in HEAVY}
ALLK = {s: [k for k in KS if all(x <= y for x, y in zip(k, s))] for s in HEAVY}


def class_residues(cnt, q, r0, mode):
    """residues modulo the prime power q for cnt elements of one class"""
    p = 7 if q % 7 == 0 else (11 if q % 11 == 0 else 13)
    if mode == 'same':
        return [r0] * cnt
    if mode == 'distinct':
        pool = [r for r in range(q) if r != r0]
        if q > p:  # distinct modulo q inside ONE class modulo p, or distinct modulo p
            if rnd.random() < 0.5:
                base = rnd.randrange(p)
                pool = [r for r in range(q) if r % p == base and r != r0]
            else:
                pool = [r for r in range(p) if r != r0 % p]
        rnd.shuffle(pool)
        return [pool[j % len(pool)] for j in range(cnt)]
    if mode == 'rd':   # cnt - 6 copies of r0 and six distinct others (the shapes (3,1^6), (5,1^6) with a single element)
        pool = [r for r in range(p) if r != r0 % p]
        rnd.shuffle(pool)
        return [r0] * (cnt - 6) + pool[:6]
    if mode == 'b3':
        r = rnd.randrange(q)
        out = [r0] + [r] * (cnt - 1)
        return out
    if mode == 'pairs':
        out = []
        while len(out) < cnt:
            r = rnd.randrange(q) if rnd.random() < 0.7 else r0
            out += [r, r]
        return out[:cnt]
    if mode == 'two':
        pool = [rnd.randrange(q), rnd.randrange(q), r0]
        return [rnd.choice(pool) for _ in range(cnt)]
    return [rnd.randrange(q) for _ in range(cnt)]


def deep5(cnt, depth, mode):
    """the deeper digits of 5 (a number below depth) for cnt elements of one class"""
    if depth == 1:
        return [0] * cnt
    if mode == 'same':
        return [rnd.randrange(depth)] * cnt
    if mode == 'spread':
        o = rnd.randrange(5)
        return [((j + o) % 5) for j in range(cnt)]
    if mode == 'six':
        o = rnd.randrange(5)
        return [o] * min(cnt, 6) + [((o + 1 + j) % 5) for j in range(max(0, cnt - 6))]
    if mode == 'spread2':   # two groups (1^5) one level further down (needs depth 25)
        if depth >= 25:
            return [(j % 2) + 5 * ((j // 2) % 5) for j in range(cnt)]
        return [(j % 5) for j in range(cnt)]
    if mode == 'pairs':
        out = []
        while len(out) < cnt:
            r = rnd.randrange(depth)
            out += [r, r]
        return out[:cnt]
    return [rnd.randrange(depth) for _ in range(cnt)]


t0 = time.time()
stats = {}
ncount = 0
nnon = 0
fails = []
while time.time() - t0 < secs:
    s = rnd.choice(HEAVY)
    mods = rnd.choice(MODS)
    q5 = mods[0]
    level = 1 if (q5 == 5 or rnd.random() < 0.6) else 2
    depth = q5 // (5 ** level)
    k = rnd.choice(LISTED[s]) if rnd.random() < 0.55 else rnd.choice(ALLK[s])
    a = tuple(y - x for x, y in zip(k, s))
    # residues
    el5 = []
    cls = []
    for t in range(5):
        dm = rnd.choice(['same', 'spread', 'six', 'spread2', 'pairs', 'rand'])
        dd = deep5(a[t], depth, dm)
        for j in range(a[t]):
            el5.append((5 ** (level - 1)) * (t + 5 * dd[j]) % q5)
            cls.append(t)
    comps_res = [el5]
    for q in mods[1:]:
        r0 = rnd.randrange(q)
        glob = rnd.random()
        col = []
        for t in range(5):
            if glob < 0.35:   # aligned as the exceptional vectors need
                mode = 'same' if a[t] == 1 else ('b3' if a[t] in (3, 5) else (rnd.choice(['distinct', 'rd']) if a[t] >= 6 else rnd.choice(['pairs', 'same', 'distinct', 'two'])))
            elif glob < 0.5:
                mode = 'rand'
            else:
                mode = rnd.choice(['same', 'distinct', 'b3', 'pairs', 'two', 'rand'])
            col += class_residues(a[t], q, r0, mode)
        comps_res.append(col)
    n = 1
    for q in mods:
        n *= q
    A = [rfc.crt([c[i] for c in comps_res], list(mods)) for i in range(14)]
    Np, No = rfc.nprime14(A, n)
    cnt = 2 * int(No.sum())
    ncount += 1
    if cnt:
        nnon += 1
    b, kind = bound(s, a)
    key = (s, tuple(sorted(a, reverse=True)) if kind in ('a', '-') else a, kind)
    st = stats.setdefault(key, [0, 0, b])
    st[0] += 1
    st[1] = max(st[1], cnt)
    ok = cnt <= b
    if ok and kind == 'a' and cnt:
        S = rfc.signs(14)[No]
        cs = np.array(cls)
        sums = np.stack([S[:, cs == t].sum(axis=1) for t in range(5)], axis=1)
        ok = bool(((sums == 2).all(axis=1) | (sums == -2).all(axis=1)).all())
    if not ok:
        fails.append((s, a, n, A, cnt, b))
        print('FAILURE', s, a, n, A, cnt, b, flush=True)
print('Lemma H on the fourteen elements alone (referee): seed %d, %d seconds, %d multisets A, %d of them with N°(A) not empty; failures: %d' % (seed, secs, ncount, nnon, len(fails)))
for s in HEAVY:
    print(' s =', s)
    for key in sorted(stats):
        if key[0] == s and key[2] != '-':
            print('    listed, case (%s), a = %s: %d multisets; largest |N°(A)| met %d; Lemma H: %d' % (key[2], key[1], stats[key][0], stats[key][1], stats[key][2]))
    oth = [key for key in stats if key[0] == s and key[2] == '-']
    print('    not listed: %d multisets on %d vectors (up to order); largest |N°(A)| met %d; Lemma H: 0' % (sum(stats[k][0] for k in oth), len(oth), max([stats[k][1] for k in oth] + [0])))
print('all assertions passed' if not fails else 'FAILURES: %d' % len(fails))
