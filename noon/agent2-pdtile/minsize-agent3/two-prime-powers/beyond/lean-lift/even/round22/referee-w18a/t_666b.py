"""Eighteen elements with first split (6,6,6) on Z_(3 m), m = 25*49*EXTRA: Proposition 7 (a) to (f) against counts.
usage: t_666.py EXTRA SEED SECONDS [climb]
S'(C) is counted in two ways:
  fast: eps is in S' iff its sum is not 0, its class sums are not all equal and for some e | m the three class slices at a
        root of order e are equal, i.e. (eps|K_a, -eps|K_c) and (eps|K_b, -eps|K_c) are bad at e (exact; 4096 signings a union);
  from the definition (rf.analyse: all 262144 signings, every divisor of 3m): for every multiset with |S'| >= 12 or with
        two or three unions that have a signing of N' of a sum other than +-10, and for every 40th multiset; the two counts
        are asserted equal, and Lemma 1, |E| = 7184, s_C <= |S'| are asserted there.
Asserted for every multiset: (a); |S'| <= 36, 32, 26, 36 by the number of unions with a signing of N' of sum other than +-10;
(b) if n = (8,8,8): |S'| <= 36, 32, 24 by the sizes modulo 5^i.
"""
import sys, time, random, itertools
import numpy as np
import rf

EXTRA, SEED, SECS = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
CLIMB = len(sys.argv) > 4 and sys.argv[4] == 'climb'
m0 = 25 * 49 * EXTRA
n = 3 * m0
rnd = random.Random(SEED)
mods = [25, 49] + ([EXTRA] if EXTRA > 1 else [])
es = rf.divisors(m0)
s6 = rf.sumarr(6, range(6)).astype(np.int64)          # sums of the 64 signings of a class
tot12 = rf.sumarr(12, range(12))
S1 = s6[:, None, None]; S2 = s6[None, :, None]; S3 = s6[None, None, :]
cond = ((S1 + S2 + S3) != 0) & ~((S1 == S2) & (S2 == S3))

def union_bad(Ka, Kc):
    U = list(Ka) + list(Kc)
    return {e: rf.bad_at(U, e) for e in es}

def nstat(bad):
    Nn = np.zeros(4096, bool)
    for b in bad.values():
        Nn |= b
    Np = Nn & (tot12 != 0)
    sums = tot12[Np]
    return int(Np.sum()), bool((abs(sums) != 10).any())

def fast(K):
    b13 = union_bad(K[0], K[2]); b23 = union_bad(K[1], K[2]); b12 = union_bad(K[0], K[1])
    T = np.zeros((64, 64, 64), bool)
    for e in es:
        A = b13[e].reshape(64, 64)[::-1, :].T      # A[s1, s3]: (eps|K_1, -eps|K_3) bad at e
        B = b23[e].reshape(64, 64)[::-1, :].T      # B[s2, s3]
        if A.any() and B.any():
            T |= A[:, None, :] & B[None, :, :]
    T &= cond
    n3, h3 = nstat(b12); n2, h2 = nstat(b13); n1, h1 = nstat(b23)
    return int(T.sum()), (n1, n2, n3), (h1, h2, h3)

def elem(a, b, c=0):
    return rf.crt([a, b, c], mods) if EXTRA > 1 else rf.crt([a, b], mods)

def r5(level, cls, base=0):
    return cls + 5 * rnd.randrange(5) if level == 1 else base + 5 * cls
def r7(level, cls, base=0):
    return cls + 7 * rnd.randrange(7) if level == 1 else base + 7 * cls

def gen():
    """returns (kind, K) with K three lists of six pairs (res mod 25, res mod 49)"""
    kind = rnd.choice(['n7share', 'n7mix', 'f3', 'f3', 'vec', 'vec', 'vec', 'n5mix', 'n5mix', 'pool', 'b1', 'b2', 'b3'])
    i5 = rnd.choice([1, 2]); l7 = rnd.choice([1, 2])
    p5 = list(range(5)); rnd.shuffle(p5); p7 = list(range(7)); rnd.shuffle(p7)
    b5 = rnd.randrange(5); b7 = rnd.randrange(7)
    f5 = lambda t: r5(i5, p5[t], b5)
    f7 = lambda t: r7(l7, p7[t], b7)
    pool7 = [rnd.randrange(49) for _ in range(rnd.choice([1, 1, 2, 3]))]
    if kind in ('b1', 'b2', 'b3'):
        vecs = {'b1': ((2, 1, 1, 1, 1),) * 3, 'b2': ((3, 0, 1, 1, 1), (1, 2, 1, 1, 1), (1, 2, 1, 1, 1)), 'b3': ((2, 2, 0, 1, 1), (2, 0, 2, 1, 1), (0, 2, 2, 1, 1))}[kind]
        K = [[(f5(t), rnd.choice(pool7)) for t in range(5) for _ in range(v[t])] for v in vecs]
    elif kind == 'vec':
        # random vectors of the three classes over the five classes of one level of 5
        K = []
        for c in range(3):
            w = [rnd.choice([0, 1, 1, 2, 2, 3, 4]) for _ in range(5)]
            cl = rnd.choices(range(5), [x + .2 for x in w], k=6)
            K.append([(f5(t), rnd.choice(pool7)) for t in cl])
    elif kind == 'n5mix':
        # the structures of N_5 at level 2 of 5: groups in classes b5, o5 modulo 5
        o5 = (b5 + 1 + rnd.randrange(4)) % 5
        cand = [b5 + 5 * t for t in range(5)] * 2 + [o5 + 5 * t for t in range(5)] * 2
        K = [[(rnd.choice(cand), rnd.choice(pool7)) for _ in range(6)] for c in range(3)]
    elif kind in ('n7share', 'n7mix'):
        # K_3 = six single elements of a full group of 7 (one class at the level of 5); K_1, K_2 in the seventh subclass
        def Tpart():
            t = rnd.choice(['a', 'b', 'c'])
            if t == 'a':
                cl = [0, 0, 1, 2, 3, 4]
            elif t == 'b':
                cl = [1, 1, 1, 2, 3, 4]
            else:
                cl = [0, 1, 1, 2, 3, 4] if rnd.random() < .5 else [rnd.randrange(5) for _ in range(6)]
            return [(f5(t), f7(0)) for t in cl]
        K3 = [(f5(0), f7(t)) for t in range(1, 7)]
        K = [Tpart(), Tpart(), K3]
        if kind == 'n7mix':
            # the structures (4,3,1^5): five singles, T_4, T_3, split among the classes at random
            el = [(f5(0), f7(t)) for t in range(2, 7)] + [(f5(t), f7(0)) for t in (1, 2, 3, 4)] + [(f5(t), f7(1)) for t in rnd.choice([(0, 0, 0), (0, 1, 1)])]
            rnd.shuffle(el)
            K = [el[:6], el[6:], [rnd.choice(el) for _ in range(6)] if rnd.random() < .5 else Tpart()]
    elif kind == 'f3':
        # three unions with a signing of N' of sum +-2: K_1 six singles modulo 7, one residue modulo 25;
        # K_2 = one class modulo 49, classes (0,0,1,2,3,4) modulo 5; K_3 six singles modulo 49 inside the class of K_2
        # modulo 7, one class modulo 5 and (0,0,1,2,3,4) at level 2 of 5
        a0 = rnd.randrange(5); d0 = rnd.randrange(5)
        rho = a0 + 5 * d0
        others5 = [x for x in range(5) if x != a0]
        z = rnd.randrange(7); z2 = rnd.randrange(7)
        o7 = [x for x in range(7) if x != z]
        K1 = [(rho, o7[t] + 7 * rnd.randrange(7)) for t in range(6)]
        K2 = [(a0 + 5 * rnd.randrange(5), z + 7 * z2), (a0 + 5 * rnd.randrange(5), z + 7 * z2)] + [(others5[t] + 5 * rnd.randrange(5), z + 7 * z2) for t in range(4)]
        od = [x for x in range(5) if x != d0]
        oz = [x for x in range(7) if x != z2]
        K3 = [(a0 + 5 * dd, z + 7 * oz[t]) for t, dd in enumerate([d0, d0] + od)]
        K = [K1, K2, K3]
    else:
        P5 = [rnd.randrange(25) for _ in range(rnd.choice([2, 3, 5, 6, 8]))]
        P7 = [rnd.randrange(49) for _ in range(rnd.choice([1, 2, 3, 7, 8]))]
        K = [[(rnd.choice(P5), rnd.choice(P7)) for _ in range(6)] for c in range(3)]
    u = rnd.random()
    for _ in range(0 if u < .45 else (1 if u < .8 else 2)):
        c = rnd.randrange(3); k = rnd.randrange(6)
        a, b = K[c][k]
        c2 = rnd.randrange(3); k2 = rnd.randrange(6)
        if rnd.random() < .5:
            a = rnd.choice([a % 5 + 5 * rnd.randrange(5), rnd.randrange(25), K[c2][k2][0]])
        else:
            b = rnd.choice([b % 7 + 7 * rnd.randrange(7), rnd.randrange(49), K[c2][k2][1]])
        K[c][k] = (a, b)
    return kind, K

def to_res(K, x=None):
    if EXTRA > 1:
        if x is None:
            u = rnd.random()
            if u < .6:
                x = [[rnd.randrange(EXTRA)] * 6] * 3 if u < .4 else [[rnd.randrange(EXTRA)] * 6 for _ in range(3)]
            else:
                pl = [rnd.randrange(EXTRA) for _ in range(rnd.choice([2, 3, EXTRA]))]
                x = [[rnd.choice(pl) for _ in range(6)] for _ in range(3)]
        return [[elem(a, b, x[c][k]) for k, (a, b) in enumerate(K[c])] for c in range(3)]
    return [[elem(a, b) for (a, b) in K[c]] for c in range(3)]

def sizes5(Kr, level):
    q = 5 ** level
    cnt = {}
    for c in range(3):
        for v in Kr[c]:
            cnt[v % q] = cnt.get(v % q, 0) + 1
    return tuple(sorted(cnt.values(), reverse=True))

stats = {}
def add(key, v=1):
    stats[key] = stats.get(key, 0) + v
best = {}
bestex = {}
t0 = time.time(); count = 0; full = 0
BOUND = {0: 36, 1: 32, 2: 26, 3: 18}   # 18: the referee's sharpening of (f), asserted here
best30 = [0]

def check(kind, Kr, count):
    global full
    sp, ns, hs = fast(Kr)
    k = sum(hs)
    C = [rf.crt([c, v], [3, m0]) for c in range(3) for v in Kr[c]]
    assert 2 * sp <= ns[0] * ns[1] + ns[0] * ns[2] + ns[1] * ns[2], ('(a)', C, n, sp, ns)
    assert sp <= BOUND[k], ('(d)(e)(f)', C, n, sp, ns, hs)
    # the referee's refinements of (d) (asserted in this variant only)
    if ns.count(8) == 2:
        c3 = [c for c in range(3) if ns[c] != 8][0]
        assert ns[c3] == 0 or hs[c3], ('two n_c are 8, the third neither 0 nor of the kind with sum +-2', C, n, ns, hs)
        add('two n_c are 8: the third is 0' if ns[c3] == 0 else 'two n_c are 8: the third has a signing of sum other than +-10')
    if k == 0 and ns != (8, 8, 8):
        assert sp <= 32, ('refinement 32', C, n, sp, ns)
        if ns.count(8) <= 1:
            assert sp <= 30, ('refinement 30', C, n, sp, ns)
            best30[0] = max(best30[0], sp)
    if ns == (8, 8, 8):
        add('n = (8,8,8)')
        sz = [sizes5(Kr, 1), sizes5(Kr, 2)]
        lim = None
        for s in sz:
            if s == (6, 3, 3, 3, 3): lim = 36
            if s == (5, 4, 3, 3, 3): lim = 32
            if s == (4, 4, 4, 3, 3): lim = 24
        assert lim is not None, ('(b) sizes', C, n, sz)
        assert sp <= lim, ('(b)', C, n, sp, sz)
        add('n = (8,8,8) with |S\'| = %d' % sp)
    add('multisets with %d such unions' % k)
    if sp > 0:
        add('multisets with %d such unions and |S\'| > 0' % k)
    if sp > best.get(k, -1):
        best[k] = sp; bestex[k] = (C, ns, kind)
    if sp >= 12 or k >= 2 or count % 40 == 0:
        r = rf.analyse(C, n)
        full += 1
        assert r['split'] == (6, 6, 6) and r['Sp'] == sp, ('fast against definition', C, n, sp, r['Sp'])
        assert r['E'] == 7184 and r['Z&E'] == 7184 and r['L1a'] and r['L1b'] and r['L1c'] and r['s'] <= r['Sp'], ('Lemma 1 / E', C, n, r)
        assert r['Z'] == 7184 + r['s'], ('Z on Z_3m', C, n, r)
        if r['s'] < r['Sp']:
            add('counted from the definition with s_C < |S\'|')
    return sp, ns, hs

if not CLIMB:
    while time.time() - t0 < SECS:
        kind, K = gen()
        Kr = to_res(K)
        count += 1
        sp, ns, hs = check(kind, Kr, count)
        add('kind ' + kind + ': multisets')
        if sum(hs) == 3:
            add('kind ' + kind + ': three such unions')
else:
    # climbs: change one element's residue, keep if (number of such unions with |S'| > 0, |S'|) does not fall
    climbs = 0
    while time.time() - t0 < SECS:
        kind, K = gen()
        x = [[rnd.randrange(EXTRA) for _ in range(6)] for _ in range(3)] if EXTRA > 1 else None
        Kr = to_res(K, x)
        count += 1
        sp, ns, hs = check(kind, Kr, count)
        cur = sp
        stale = 0
        while stale < 60 and time.time() - t0 < SECS:
            c = rnd.randrange(3); k = rnd.randrange(6)
            old = K[c][k]
            a, b = old
            c2 = rnd.randrange(3); k2 = rnd.randrange(6)
            if rnd.random() < .5:
                a = rnd.choice([a % 5 + 5 * rnd.randrange(5), rnd.randrange(25), K[c2][k2][0]])
            else:
                b = rnd.choice([b % 7 + 7 * rnd.randrange(7), rnd.randrange(49), K[c2][k2][1]])
            K[c][k] = (a, b)
            Kr = to_res(K, x)
            count += 1
            sp, ns, hs = check('climb from ' + kind, Kr, count)
            if sp >= cur:
                stale = 0 if sp > cur else stale + 1
                cur = sp
            else:
                K[c][k] = old
                stale += 1
        climbs += 1
        add('climbs ended at |S\'| = %d' % cur)

print('VARIANT with the referee\'s refinements asserted; largest |S\'| met with no such union and at most one n_c = 8:', best30[0])
print('modulus', n, 'seed', SEED, 'climb' if CLIMB else 'families', 'seconds', int(time.time() - t0), '; multisets', count, '; of them counted from the definition too', full, '; no assertion failed')
for key in sorted(stats):
    print('  ', key, ':', stats[key])
for k in sorted(best):
    print("   largest |S'| met with %d such unions: %d (bound %d) ; n_1, n_2, n_3 = %s ; kind %s ; %s" % (k, best[k], BOUND[k], bestex[k][1], bestex[k][2], bestex[k][0]))
