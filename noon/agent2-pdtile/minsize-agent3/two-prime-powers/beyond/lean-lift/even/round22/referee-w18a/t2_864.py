"""Second look: eighteen elements with first split (8,6,4) on Z_(3*25*49): Statement 6+ and Proposition 6 against counts.
usage: t2_864.py SEED SECONDS
X = 0, Y = 1, Z = 2 modulo 3.  S' is counted fast (eps in S' iff sum not 0, class sums not all equal, and for some e | 1225
(eps|X, -eps|Z) and (eps|Y, -eps|Z) are bad at e: exact) and, for every multiset with |S'| >= 60 and every 60th, from the
definition too (rf.analyse; asserted equal, with |E| = 7056 and Lemma 1).
Asserted: |S'| <= f(n_X, n_Y, n_Z); n_X <= 2, n_Y in {0,4,6,8}, n_Z <= 22 or in {30,32,34} (case (0), Remark N14');
Proposition 6: |S'| <= 158, <= 120 if n_X = 0; Statement 6+: <= 126, and 118, 106, 124, 112 by its cases;
and the referee's sharpening (case (4) for n_Z = 30 too): <= 108 if n_Y = 6 and n_Z = 30, so <= 124 always.
"""
import sys, time, random, itertools
import numpy as np
import rf
SEED, SECS = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(SEED)
m0 = 25 * 49; n = 3 * m0
es = rf.divisors(m0)
def sums(m):
    return rf.sumarr(m, range(m)).astype(np.int64)
sX, sY, sZ = sums(8), sums(6), sums(4)
A1 = sX[:, None, None]; A2 = sY[None, :, None]; A3 = sZ[None, None, :]
cond = ((A1 + A2 + A3) != 0) & ~((A1 == A2) & (A2 == A3))
t10, t12, t14 = sums(10), sums(12), sums(14)

def evaluate(X, Y, Z):
    bXZ = {e: rf.bad_at(X + Z, e) for e in es}
    bYZ = {e: rf.bad_at(Y + Z, e) for e in es}
    bXY = {e: rf.bad_at(X + Y, e) for e in es}
    T = np.zeros((256, 64, 16), bool)
    NXZ = np.zeros(4096, bool); NYZ = np.zeros(1024, bool); NXY = np.zeros(16384, bool)
    for e in es:
        NXZ |= bXZ[e]; NYZ |= bYZ[e]; NXY |= bXY[e]
        A = bXZ[e].reshape(16, 256)[::-1, :].T      # [sX, sZ]: (eps|X, -eps|Z) bad at e
        B = bYZ[e].reshape(16, 64)[::-1, :].T       # [sY, sZ]
        if A.any() and B.any():
            T |= A[:, None, :] & B[None, :, :]
    T &= cond
    nY = int((NXZ & (t12 != 0)).sum()); nX = int((NYZ & (t10 != 0)).sum()); nZ = int((NXY & (t14 != 0)).sum())
    return int(T.sum()), nX, nY, nZ

stats = {}
def add(k, v=1):
    stats[k] = stats.get(k, 0) + v
best = {}
full = [0]
def check(X, Y, Z, count):
    sp, nX, nY, nZ = evaluate(X, Y, Z)
    C = [rf.crt([0, v], [3, m0]) for v in X] + [rf.crt([1, v], [3, m0]) for v in Y] + [rf.crt([2, v], [3, m0]) for v in Z]
    info = (C, n, sp, nX, nY, nZ)
    assert nX in (0, 2) and nY in (0, 4, 6, 8), ('n_X, n_Y', info)
    assert nZ <= 22 or nZ in (30, 32, 34), ('case (0)', info)
    f = nY * nZ // 2 + nX * (nZ + nY) // 2
    assert sp <= f, ('E864 (1)', info)
    assert sp <= 158 and (nX != 0 or sp <= 120), ('Proposition 6', info)
    assert sp <= 126, ('Statement 6+', info)
    if nZ <= 22:
        key, lim = 'n_Z <= 22', 118
    elif nY <= 4:
        key, lim = 'n_Y <= 4, n_Z >= 30', 106
    elif nY == 6 and nZ == 30:
        key, lim = 'n_Y = 6, n_Z = 30 (text 126; referee 108)', 108
    elif nY == 8:
        key, lim = 'n_Y = 8, n_Z >= 30', 124
    else:
        key, lim = 'n_Y = 6, n_Z >= 32', 112
    assert sp <= lim, ('case bound', key, info)
    add('multisets, ' + key)
    if sp > best.get(key, (-1,))[0]:
        best[key] = (sp, lim, (nX, nY, nZ), C)
    if sp >= 60 or count % 60 == 0:
        r = rf.analyse(C, n)
        full[0] += 1
        assert r['split'] == (8, 6, 4) and r['Sp'] == sp and r['E'] == 7056 and r['L1a'] and r['L1b'] and r['L1c'] and r['Z'] == 7056 + r['s'], ('definition', info, r['Sp'], r['E'])
    return sp, nX, nY, nZ

def digits(k, mode):
    if mode == 0:
        return [rnd.randrange(5) for _ in range(k)]
    if mode == 1:
        st = rnd.randrange(5); return [(st + j) % 5 for j in range(k)]
    if mode == 2:
        return [rnd.randrange(5)] * k
    st = rnd.randrange(5); return [(st + j // 2) % 5 for j in range(k)]     # pairs: (2,2,2,..)

def gen():
    lst = list(rnd.choice([(6, 2, 2, 2, 2), (4, 4, 2, 2, 2)])); rnd.shuffle(lst)
    kind = rnd.choice(['B', 'B', 'A', 'A', 'free', 'n7', 'n7', 's6'])
    # vectors over the five classes at level 1 of 5
    for _ in range(200):
        if kind == 'B':
            c1 = rnd.randrange(5)
            kX = [0 if t == c1 else 2 for t in range(5)]
            kZ = [4 if t == c1 else 0 for t in range(5)]
        elif kind == 'A':
            P = list((4, 2, 2, 2, 2)); rnd.shuffle(P)
            kZ = [0] * 5
            for _ in range(4):
                t = rnd.randrange(5)
                if kZ[t] < P[t]: kZ[t] += 1
            if sum(kZ) != 4: continue
            kX = [P[t] - kZ[t] for t in range(5)]
        else:
            kX = [0] * 5
            for _ in range(8):
                kX[rnd.randrange(5)] += 1
            kZ = [0] * 5
            for _ in range(4):
                kZ[rnd.randrange(5)] += 1
        kY = [lst[t] - kX[t] for t in range(5)]
        if min(kY) >= 0 and sum(kY) == 6:
            break
    else:
        return None
    md = rnd.choice([0, 0, 1, 2, 3])
    def lay(k):
        el = []
        for t in range(5):
            el += [t + 5 * d for d in digits(k[t], rnd.choice([md, md, 0, 2, 3]))]
        return el
    X5, Y5, Z5 = lay(kX), lay(kY), lay(kZ)
    if kind == 's6':
        # X u Z: groups (3,1,1,1,1) and (1,1,1,1,1) at level 2 inside two classes a, b; Y three pairs in the other classes
        a, b, o1, o2, o3 = rnd.sample(range(5), 5)
        g7 = [a + 5 * d for d in (0, 0, 0, 1, 2, 3, 4)]; g5 = [b + 5 * d for d in range(5)]
        rnd.shuffle(g7); rnd.shuffle(g5)
        if rnd.random() < .5:
            X5 = g7[:4] + g5[:4]; Z5 = g7[4:] + g5[4:]
        else:
            X5 = g7[:6] + g5[:2]; Z5 = g7[6:] + g5[2:]
        Y5 = [o + 5 * rnd.randrange(5) for o in (o1, o1, o2, o2, o3, o3)]
    u = rnd.random()
    pl = [rnd.randrange(49) for _ in range(rnd.choice([1, 1, 2, 3]))]
    X7 = [rnd.choice(pl) for _ in range(8)]; Y7 = [rnd.choice(pl) for _ in range(6)]; Z7 = [rnd.choice(pl) for _ in range(4)]
    if kind == 'n7':
        # a full group (6,1^6) of 7 on X u Z: six single elements in one class of 5, the six others in one residue modulo 7
        XZ = [('X', i) for i in range(8)] + [('Z', i) for i in range(4)]
        v5 = {('X', i): X5[i] % 5 for i in range(8)}; v5.update({('Z', i): Z5[i] % 5 for i in range(4)})
        cnt = {}
        for key, v in v5.items(): cnt.setdefault(v, []).append(key)
        big = max(cnt.values(), key=len)
        if len(big) >= 6:
            rnd.shuffle(big)
            singles = big[:6]
            z = rnd.randrange(7); others = [x for x in range(7) if x != z]; rnd.shuffle(others)
            for key in XZ:
                r = others[singles.index(key)] if key in singles else z
                r += 7 * rnd.randrange(7) if rnd.random() < .3 else 0
                if key[0] == 'X': X7[key[1]] = r
                else: Z7[key[1]] = r
    X = [rf.crt([a, b], [25, 49]) for a, b in zip(X5, X7)]
    Y = [rf.crt([a, b], [25, 49]) for a, b in zip(Y5, Y7)]
    Z = [rf.crt([a, b], [25, 49]) for a, b in zip(Z5, Z7)]
    return kind, X, Y, Z

def mutate(v, pool):
    a, b = v % 25, v % 49
    u = rnd.random()
    if u < .5:
        a = rnd.choice([a % 5 + 5 * rnd.randrange(5), rnd.randrange(25), rnd.choice(pool) % 25])
    else:
        b = rnd.choice([b % 7 + 7 * rnd.randrange(7), rnd.randrange(49), rnd.choice(pool) % 49])
    return rf.crt([a, b], [25, 49])

t0 = time.time(); count = 0; climbs = 0; ends = {}
while time.time() - t0 < SECS:
    g = gen()
    if g is None:
        continue
    kind, X, Y, Z = g
    count += 1
    cur = check(X, Y, Z, count)[0]
    add('starts of kind ' + kind)
    stale = 0
    while stale < 25 and time.time() - t0 < SECS:
        W = [X, Y, Z][rnd.randrange(3)]
        k = rnd.randrange(len(W)); old = W[k]
        W[k] = mutate(old, X + Y + Z)
        count += 1
        sp = check(X, Y, Z, count)[0]
        if sp >= cur:
            stale = 0 if sp > cur else stale + 1
            cur = sp
        else:
            W[k] = old; stale += 1
    ends[cur] = ends.get(cur, 0) + 1
print('modulus', n, 'seed', SEED, 'seconds', int(time.time() - t0), '; multisets', count, '; of them counted from the definition too', full[0], '; no assertion failed')
for k in sorted(stats):
    print('  ', k, ':', stats[k])
print('   climbs ended at |S\'| =', sorted(ends.items()))
for k in sorted(best):
    print("   largest |S'| met, %s: %d (asserted at most %d) ; (n_X, n_Y, n_Z) = %s ; %s" % (k, best[k][0], best[k][1], best[k][2], best[k][3]))
