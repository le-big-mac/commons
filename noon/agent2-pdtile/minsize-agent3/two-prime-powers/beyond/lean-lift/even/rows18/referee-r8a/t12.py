# Second look: the author's clause "if n_X != 0 then n_Y is 0 or 8" under (6,4,4,2,2).
# n_Y = |N'(A^Y)| depends only on the twelve elements A^Y = X u Z.  With n_X != 0, k_X is (4,2,2,0,0) or (0,3,3,1,1)
# ((A')), so the class sizes of A^Y at level i are s - k_Y for k_Y <= s - k_X of sum 6.  For EVERY such vector this
# program builds twelve-element multisets (level 1 or 2 of 5; deeper digits of 5; residues at 7, 49, 11, 13 aimed
# at signings with largest prime 7) and ASSERTS: |N'| is 8 if the vector is (4,2,2,2,2) in some order and 0 otherwise.
# For comparison the vectors (6,3,1,1,1) (where N' with 4 or 6 signings exists) go through the same builder.
# usage: t12.py rand MODULUS SEED SECONDS      (modulus prime to 3)
#        t12.py exh SECONDS                     (Z_35: every 5 x 7 table with the row sums (6,2,2,1,1), my own enumeration)
import sys, time, random, itertools
import numpy as np
import rc

s = (6, 4, 4, 2, 2)
mode = sys.argv[1]
t0 = time.time()
S = rc.signs(12)

def nprime(A, m):
    mk, bm = rc.nprime_mask(A, m)
    return 2 * int(mk.sum())

if mode == 'exh':
    secs = float(sys.argv[2])
    m = 35
    el = {(c5, c7): [x for x in range(35) if x % 5 == c5 and x % 7 == c7][0] for c5 in range(5) for c7 in range(7)}
    def vparts(rem, k, cap):
        # multisets of at most k non-zero column vectors with sum rem, columns in non-increasing order (<= cap)
        if not any(rem):
            yield []
            return
        if k == 0:
            return
        for col in itertools.product(*[range(x, -1, -1) for x in rem]):
            if not any(col) or (cap is not None and col > cap):
                continue
            for rest in vparts(tuple(a - b for a, b in zip(rem, col)), k - 1, col):
                yield [col] + rest
    for rows in ((6, 2, 2, 1, 1), (6, 3, 1, 1, 1)):
        cnt = 0; nonempty = 0; largest = 0; vals = {}
        for tab in vparts(rows, 7, None):
            A = []
            for c7, col in enumerate(tab):
                for c5, k in enumerate(col):
                    A += [el[(c5, c7)]] * k
            assert len(A) == 12
            v = nprime(A, m)
            cnt += 1
            vals[v] = vals.get(v, 0) + 1
            if v:
                nonempty += 1
            largest = max(largest, v)
            if time.time() - t0 > secs:
                print('STOPPED BY THE CLOCK'); break
        print('exh: twelve elements on Z_35, classes %s modulo 5: %d tables (columns up to order); N-prime not empty in %d; values of |N-prime|: %s'
              % (rows, cnt, nonempty, sorted(vals.items())), flush=True)
    print('%.0f seconds' % (time.time() - t0))
    sys.exit(0)

m = int(sys.argv[2]); seed = int(sys.argv[3]); secs = float(sys.argv[4])
rnd = random.Random(seed)
primes = [p for p in (5, 7, 11, 13) if m % p == 0]
pp = {p: p ** rc.vp(m, p) for p in primes}
_crt = {}
def crt(res):
    key = tuple(res[p] for p in primes)
    if key not in _crt:
        for x in range(m):
            if all(x % pp[p] == res[p] for p in primes):
                _crt[key] = x
                break
    return _crt[key]

VEC = set()
for kx in ((4, 2, 2, 0, 0), (0, 3, 3, 1, 1)):
    rest = tuple(a - b for a, b in zip(s, kx))
    for ky in itertools.product(*[range(c + 1) for c in rest]):
        if sum(ky) == 6:
            VEC.add((tuple(a - b for a, b in zip(s, ky)), kx))
VEC = sorted(VEC)
COMP = [((6, 3, 1, 1, 1), None), ((6, 1, 3, 1, 1), None)]
print('vectors (class sizes of X u Z, with k_X): %d' % len(VEC), flush=True)

def seven_part(v_cls, a7):
    """residues modulo 7^a7 for the twelve elements; v_cls[j] = class of 5 of element j"""
    n = 12
    cnt = {}
    for c in v_cls:
        cnt[c] = cnt.get(c, 0) + 1
    big = max(cnt, key=lambda c: (cnt[c], rnd.random()))
    inbig = [j for j in range(n) if v_cls[j] == big]
    rest = [j for j in range(n) if v_cls[j] != big]
    rnd.shuffle(inbig); rnd.shuffle(rest)
    lab = list(range(7)); rnd.shuffle(lab)
    res = [None] * n
    r = rnd.random()
    if r < 0.55:
        # a structure of T12's case "largest prime 7": single elements (from the largest class of 5) in different
        # classes of 7, the others in one, two or three further classes
        kind = rnd.choice(['6,1^6', '4,3,1^5', '4,1^6+2', '1^7+5', '5,1^6+1', '3,3,1^5+1', 'free'])
        nsing = {'6,1^6': 6, '4,3,1^5': 5, '4,1^6+2': 6, '1^7+5': 7, '5,1^6+1': 6, '3,3,1^5+1': 5, 'free': rnd.choice([4, 5, 6])}[kind]
        order = inbig + rest
        if rnd.random() < 0.25:
            rnd.shuffle(order)
        sing = order[:nsing]
        others = order[nsing:]
        rnd.shuffle(others)
        for a, j in enumerate(sing):
            res[j] = lab[a % 7]
        free = lab[nsing:] if nsing < 7 else []
        if kind == '6,1^6' or (kind == 'free' and rnd.random() < 0.5):
            for j in others: res[j] = free[0]
        elif kind == '4,3,1^5':
            for a, j in enumerate(others): res[j] = free[0] if a < 4 else free[1]
        elif kind == '4,1^6+2':
            for a, j in enumerate(others): res[j] = free[0] if a < 4 else ('out', 0)
        elif kind == '1^7+5':
            for j in others: res[j] = ('out', 0)
        elif kind == '5,1^6+1':
            for a, j in enumerate(others): res[j] = free[0] if a < 5 else ('out', 0)
        elif kind == '3,3,1^5+1':
            for a, j in enumerate(others): res[j] = free[0] if a < 3 else free[1] if a < 6 else ('out', 0)
        else:
            for j in others: res[j] = rnd.choice(free) if free else rnd.randrange(7)
    elif r < 0.75:
        pool = rnd.sample(range(7), rnd.choice([2, 3, 4, 7]))
        res = [rnd.choice(pool) for _ in range(n)]
    elif r < 0.9:
        # pairs
        order = list(range(n)); rnd.shuffle(order) if rnd.random() < 0.5 else order.sort(key=lambda j: (v_cls[j], rnd.random()))
        for a in range(6):
            res[order[2 * a]] = lab[a]; res[order[2 * a + 1]] = lab[a]
    else:
        res = [0] * n
    out = []
    g0 = rnd.randrange(7)
    deep = rnd.random()
    for x in res:
        if a7 == 1:
            out.append(rnd.randrange(7) if isinstance(x, tuple) else x)
        else:
            if isinstance(x, tuple):
                # outside elements: another class modulo 7 (one subclass)
                out.append((g0 + 1) % 7 + 7 * 2)
            else:
                out.append(g0 + 7 * x if deep < 0.6 else x + 7 * (0 if deep < 0.8 else rnd.randrange(7)))
    return out

def build(v):
    cls = []
    for t, c in enumerate(v):
        cls += [t] * c
    perm = list(range(5)); rnd.shuffle(perm)
    res = [dict() for _ in range(12)]
    a5 = rc.vp(m, 5)
    if a5 == 1:
        for j in range(12): res[j][5] = perm[cls[j]]
    else:
        r = rnd.random()
        if r < 0.3:
            g = rnd.randrange(5)
            for j in range(12): res[j][5] = g + 5 * perm[cls[j]]          # the structure at level 2
        else:
            seen = {}
            for j in range(12):
                t = cls[j]
                k = seen.get(t, 0); seen[t] = k + 1
                if r < 0.6:
                    d = k % 5 if (t == 0 or rnd.random() < 0.5) else 0     # a full group at level 2 inside a class
                elif r < 0.8:
                    d = rnd.randrange(5)
                else:
                    d = rnd.randrange(2)
                res[j][5] = perm[t] + 5 * d
    a7 = rc.vp(m, 7)
    if a7:
        r7 = seven_part(cls, a7)
        for j in range(12): res[j][7] = r7[j]
    for p in (11, 13):
        if m % p == 0:
            r = rnd.random()
            if r < 0.5:
                vals = [0] * 12
            elif r < 0.8:
                pool = rnd.sample(range(p), 2)
                vals = [rnd.choice(pool) for _ in range(12)]
            else:
                # single elements of the largest class in different classes of p
                vals = [0] * 12
                big = [j for j in range(12) if cls[j] == 0]
                for a, j in enumerate(big): vals[j] = a + 1
            for j in range(12): res[j][p] = vals[j]
    return [crt(r) for r in res]

stat = {}
fails = []
seen = 0
while time.time() - t0 < secs and len(fails) < 10:
    if rnd.random() < 0.85:
        v, kx = rnd.choice(VEC)
        if rnd.random() < 0.35:
            v, kx = (6, 2, 2, 1, 1), (4, 2, 2, 0, 0)
        comp = False
    else:
        v, kx = rnd.choice(COMP); comp = True
    A = build(v)
    nv = nprime(A, m)
    seen += 1
    if comp:
        key = 'comparison (6,3,1,1,1): |N-prime| = %d' % nv
        stat[key] = stat.get(key, 0) + 1
        continue
    want = 8 if sorted(v) == [2, 2, 2, 2, 4] else 0
    key = 'vectors of the clause, |N-prime| = %d' % nv
    stat[key] = stat.get(key, 0) + 1
    if v == (6, 2, 2, 1, 1):
        stat['of them with the classes (6,2,2,1,1)'] = stat.get('of them with the classes (6,2,2,1,1)', 0) + 1
    if min(v) == 0:
        stat['of them not meeting all five classes'] = stat.get('of them not meeting all five classes', 0) + 1
    if nv != want:
        fails.append((v, kx, nv, sorted(A)))
print('t12.py rand: Z_%d, seed %d, %d multisets of twelve elements, %.0f seconds' % (m, seed, seen, time.time() - t0))
for k in sorted(stat):
    print('   %s: %d' % (k, stat[k]))
print('   FAILURES (|N-prime| not 8 for (4,2,2,2,2) or not 0 otherwise): %d' % len(fails))
for f in fails[:10]:
    print('   FAIL', f)
