# Second look.  Sixteen elements on moduli prime to 3: N' and its pieces from the definition (core22.py), held against
# the numbers of Lemma S1066+ (a), (b), (c) for a multiset that is not large (106, 90, 102, 80), against T16's
# Lemma N16 (the decomposition, (a), (b), (e)) and against T17's Lemma C16 (|N_7 \ F_0| <= 70, |N_11| <= 8, |N_13| <= 2).
# usage: t_sixteen.py seed seconds modulus [modulus ...]
import sys, time, random
from collections import Counter
import numpy as np
from core22 import *

def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def groups(A, p, k):
    """the groups at level k of p: classes modulo p^(k-1), each with the sizes of its subclasses modulo p^k"""
    g = {}
    for b in A:
        g.setdefault(b % p ** (k - 1), Counter())[b % p ** k] += 1
    return [tuple(sorted(c.values(), reverse=True)) for c in g.values()]

def live(A, p, k):
    return any(len(s) == p for s in groups(A, p, k))

LARGE = {(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)}

def randtree(m, p, k, rng):
    res = [0] * m
    def rec(idx, lev):
        if lev == k or not idx:
            return
        g = len(idx)
        mode = rng.random()
        if g >= p and mode < 0.55:
            rng.shuffle(idx)
            cls = list(range(p)) + [0 if rng.random() < 0.5 else rng.randrange(p) for _ in range(g - p)]
        elif mode < 0.85:
            c = rng.randrange(p)
            cls = [c] * g
        else:
            pool = rng.sample(range(p), rng.randint(2, min(p - 1, 4)))
            cls = [rng.choice(pool) for _ in range(g)]
        sub = {}
        for i, c in zip(idx, cls):
            res[i] += c * p ** lev
            sub.setdefault(c, []).append(i)
        for s in sub.values():
            rec(s, lev + 1)
    rec(list(range(m)), 0)
    return res

def build(n, rng, fam):
    f = factor(n)
    res = {}
    for p, k in f.items():
        res[p] = randtree(16, p, k, rng)
    if fam == 'pairs':
        for p in f:
            for t in range(0, 16, 2):
                if rng.random() < 0.85:
                    res[p][t + 1] = res[p][t]
    if fam == 'c10' and 7 in f and 5 in f:
        # level 1 of 7: ((10,1^6); 0); the six single elements in one class modulo 5; the ten with b_0 in an odd full group of 5
        r7 = [0] * 10 + [1, 2, 3, 4, 5, 6]
        c = rng.randrange(5)
        o = [x for x in range(5) if x != c]
        shape = rng.choice(['7a', '7b', '53', '333', 'rand'])
        if shape == '7a':
            t5 = [c] * 6 + o
        elif shape == '7b':
            t5 = [o[0]] * 7 + o[1:]
        elif shape == '53':
            t5 = [o[0]] * 5 + [o[1]] * 3 + o[2:]
        elif shape == '333':
            t5 = [o[0]] * 3 + [o[1]] * 3 + [c] * 2 + o[2:]
        else:
            t5 = [rng.randrange(5) for _ in range(10)]
        r5 = t5 + [c] * 6
        for i in range(16):
            res[7][i] = r7[i] + 7 * (res[7][i] // 7 if rng.random() < 0.3 else 0)
            res[5][i] = r5[i] + 5 * (res[5][i] // 5 if rng.random() < 0.3 else 0)
            res[5][i] %= 5 ** f[5]
            res[7][i] %= 7 ** f[7]
        for p in f:
            if p not in (5, 7) and rng.random() < 0.7:
                res[p] = [rng.randrange(p)] * 16
    def others(keep):
        for p in f:
            if p not in keep and rng.random() < 0.7:
                res[p] = [rng.randrange(p)] * 16
    def seven_c():
        # level 1 of 7 with sizes (4,2,2,2,2,2,2) or (2^7) with two elsewhere, pairs kept together
        if 7 in f and rng.random() < 0.6:
            cl = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
            perm = list(range(0, 16, 2))
            rng.shuffle(perm)
            for t, pt in enumerate(perm):
                res[7][pt] = cl[2 * t]
                res[7][pt + 1] = cl[2 * t + 1]
            return [7]
        return []
    if fam == 'e5' and f.get(5, 0) >= 2:
        r5 = [0] * 5 + [1] * 5 + [2, 2, 3, 3, 4, 4]
        pd = [rng.randrange(5) for _ in range(3)]
        eq = rng.random() < 0.8
        for i in range(16):
            res[5][i] = r5[i] + 5 * (i % 5 if i < 10 else (pd[(i - 10) // 2] if eq else rng.randrange(5)))
        others([5])
    if fam == 'n5odd' and f.get(5, 0) >= 2:
        a, b = rng.sample(range(5), 2)
        shape = rng.choice([[7, 1, 1, 1, 1], [5, 3, 1, 1, 1], [3, 3, 3, 1, 1]])
        dg = [k for k, s in enumerate(shape) for _ in range(s)]
        rng.shuffle(dg)
        r5 = [a + 5 * d for d in dg] + [b + 5 * d for d in range(5)]
        rng.shuffle(r5)
        r5.sort(key=lambda x: (x % 5 != a))
        for i in range(16):
            res[5][i] = r5[i]
        others([5] + seven_c())
    if fam == 'n5even' and f.get(5, 0) >= 2:
        a, b = rng.sample(range(5), 2)
        shape = rng.choice([[4, 4, 2, 2, 2], [6, 2, 2, 2, 2], [4, 2, 2, 2, 2], [2, 2, 2, 2, 2]])
        dg = [k for k, s in enumerate(shape) for _ in range(s)]
        r5 = [a + 5 * d for d in dg]
        bd = rng.randrange(5)
        r5 += [b + 5 * bd] * (16 - len(r5))
        for i in range(16):
            res[5][i] = r5[i]
        others([5] + seven_c())
    if fam == 'n11' and 11 in f and 5 in f:
        c = rng.randrange(5)
        o = [x for x in range(5) if x != c]
        r11 = [0] * 6 + list(range(1, 11))
        t5 = rng.choice([[c, c] + o, [o[0]] * 3 + o[1:], [rng.randrange(5) for _ in range(6)]])
        for i in range(16):
            res[11][i] = r11[i]
            res[5][i] = (t5 + [c] * 10)[i]
        if 7 in f and rng.random() < 0.5:
            for i in range(16):
                res[7][i] = ([1, 2, 3, 4, 5, 6] + [0] * 10)[i]
            others([5, 7, 11])
        else:
            others([5, 11])
    if fam == 'n13' and 13 in f and 5 in f:
        c = rng.randrange(5)
        o = [x for x in range(5) if x != c]
        for i in range(16):
            res[13][i] = ([0] * 4 + list(range(1, 13)))[i]
            res[5][i] = (o + [c] * 12)[i]
        others([5, 13])
    A = []
    for i in range(16):
        b, mod = 0, 1
        for p, k in f.items():
            q = p ** k
            while b % q != res[p][i] % q:
                b += mod
            mod *= q
        A.append(b)
    return A

def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    mods = [int(x) for x in sys.argv[3:]]
    rng = random.Random(seed)
    t0 = time.time()
    st = Counter()
    mx = Counter()
    fails = []
    sm = sums(16)
    F0 = sm == 0
    while time.time() - t0 < secs and len(fails) < 8:
        n = rng.choice(mods)
        f = factor(n)
        fam = rng.choice(['rand', 'pairs', 'c10', 'c10', 'e5', 'e5', 'n5odd', 'n5odd', 'n5even', 'n11', 'n13'])
        A = build(n, rng, fam)
        bs = badsets(A, n)
        bad = {}
        for d, ix in bs.items():
            a = np.zeros(1 << 16, bool)
            a[ix] = True
            bad[d] = a
        divs = [d for d in divisors(n) if d > 1]
        Np = np.zeros(1 << 16, bool)
        for d in divs:
            Np |= bad[d]
        Np &= ~F0
        lv = {p: [k for k in range(1, f[p] + 1) if live(A, p, k)] for p in f}
        def alllive(e):
            return all(vp(e, p) in lv[p] for p in factor(e))
        i1 = lv[5][0] if lv.get(5) else None
        large = False
        if 5 in f:
            for k in range(1, f[5] + 1):
                g = groups(A, 5, k)
                if len(g) == 1 and g[0] in LARGE:
                    large = True
        N5 = (bad[5 ** i1] & ~F0) if i1 else np.zeros(1 << 16, bool)
        E5 = np.zeros(1 << 16, bool)
        N7w = np.zeros(1 << 16, bool)     # T17's N_7 \ F_0
        N7 = np.zeros(1 << 16, bool)      # T16's N_7c + N_7x
        N11 = np.zeros(1 << 16, bool)
        N13 = np.zeros(1 << 16, bool)
        for d in divs:
            k5 = vp(d, 5)
            if i1 and k5 > i1 and k5 in lv[5]:
                E5 |= bad[d] & Np
            if alllive(d):
                q = max(factor(d))
                t16 = k5 == 0 or k5 == i1
                if q == 7:
                    N7w |= bad[d] & ~F0
                    if t16:
                        N7 |= bad[d] & Np
                if q == 11 and t16:
                    N11 |= bad[d] & Np
                if q == 13 and t16:
                    N13 |= bad[d] & Np
        c = {k: int(v.sum()) for k, v in (('Np', Np), ('N5', N5), ('E5', E5), ('N7w', N7w), ('N7', N7), ('N11', N11), ('N13', N13))}
        st['multisets'] += 1
        st['large'] += large
        st['not large'] += not large
        if not (Np == (N5 | E5 | N7 | N11 | N13)).all():
            fails.append(('decomposition of Lemma N16', A, n, c))
        if c['N7w'] > 70 or c['N11'] > 8 or c['N13'] > 2:
            fails.append(('T17 Lemma C16', A, n, c))
        if c['E5'] > 16 or (c['E5'] and (c['N5'] or (5, 5, 2, 2, 2) not in groups(A, 5, i1) or len(groups(A, 5, i1)) != 1)):
            fails.append(('Lemma N16 (b)', A, n, c))
        if c['Np'] > 136 or (c['N5'] and c['Np'] > c['N5'] + 8):
            fails.append(('Lemma N16 (e)', A, n, c))
        if not large:
            key = 'not large, E5 empty' if not c['E5'] else 'not large, E5 not empty'
            mx[key + ': largest N\''] = max(mx[key + ': largest N\''], c['Np'])
            mx['not large: largest N_5'] = max(mx['not large: largest N_5'], c['N5'])
            mx['not large: largest N_7c + N_7x'] = max(mx['not large: largest N_7c + N_7x'], c['N7'])
            mx['not large, N_5 empty: largest N\''] = max(mx['not large, N_5 empty: largest N\''], 0 if c['N5'] else c['Np'])
            if c['N5'] > 70 or (c['N5'] and c['Np'] > 78):
                fails.append(('not large: N_5 <= 70, N\' <= 78', A, n, c))
            if c['Np'] > 106 or (not c['E5'] and c['Np'] > 90):
                fails.append(('S1066+ (b): 106, 90', A, n, c))
            if not c['E5'] and c['Np'] > 102:
                fails.append(('S1066+ (c): 102', A, n, c))
            if c['Np'] > 96 or (not c['E5'] and c['Np'] > 80):
                fails.append(('S1066+ (a) / Remark N16\': 96, 80', A, n, c))
        else:
            mx['large: largest N\''] = max(mx['large: largest N\''], c['Np'])
        mx['all: largest N_7 outside F_0 (T17)'] = max(mx['all: largest N_7 outside F_0 (T17)'], c['N7w'])
        mx['all: largest E_5'] = max(mx['all: largest E_5'], c['E5'])
        mx['all: largest N_11'] = max(mx['all: largest N_11'], c['N11'])
        mx['all: largest N_13'] = max(mx['all: largest N_13'], c['N13'])
    print('seed', seed, 'moduli', mods, 'seconds', round(time.time() - t0))
    for k in st:
        print('  ', k, st[k])
    for k in sorted(mx):
        print('  ', k, mx[k])
    print('FAILURES:', len(fails))
    for x in fails:
        print(x)

main()
