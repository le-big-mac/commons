# Referee's test of Statement N14++ (i), (ii), (iii) on multisets of fourteen elements.
# usage: t14.py MODULUS SEED SECONDS
import sys, time, random, itertools
import numpy as np
import rc

m = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
MODE = sys.argv[4] if len(sys.argv) > 4 else 'std'
rnd = random.Random(seed)
t0 = time.time()
primes = [p for p in (5, 7, 11, 13) if m % p == 0]
pp = {p: p ** rc.vp(m, p) for p in primes}

def crt(res):
    # res: dict p -> residue modulo pp[p]
    for x in range(m):
        if all(x % pp[p] == res[p] for p in primes):
            return x
_crt = {}
def crtc(res):
    key = tuple(res[p] for p in primes)
    if key not in _crt:
        _crt[key] = crt(res)
    return _crt[key]

def all_levels_live(A, e):
    for p in (5, 7, 11, 13):
        k = rc.vp(e, p)
        if k:
            if not any(i == k for i, _, _ in rc.live_levels(A, m, p)):
                return False
    return True

def n7x_divs(A):
    """the e' > 1 dividing m, all of whose levels are live for A, with largest prime 7, whose level of 7 has
    exactly one full group and that group has a single element (T14's definition of N_7x)"""
    out = []
    for e in rc.divisors(m):
        if e == 1 or e % 11 == 0 or e % 13 == 0 or e % 7:
            continue
        if not all_levels_live(A, e):
            continue
        l = rc.vp(e, 7)
        for i, full, groups in rc.live_levels(A, m, 7):
            if i == l and len(full) == 1:
                sub = list(full.values())[0]
                if 1 in sub.values():
                    out.append(e)
    return out

SEVEN = [(8,1,1,1,1,1,1), (6,1,1,1,1,1,1), (5,4,1,1,1,1,1), (6,3,1,1,1,1,1), (4,3,3,1,1,1,1), (4,3,1,1,1,1,1),
         (4,1,1,1,1,1,1), (3,1,1,1,1,1,1), (1,1,1,1,1,1,1), (2,2,2,2,2,2,2), (5,1,1,1,1,1,1), (7,1,1,1,1,1,1),
         (3,3,1,1,1,1,1), (5,3,1,1,1,1,1), (4,4,1,1,1,1,1), (3,3,3,1,1,1,1), (4,2,2,2,2,1,1), (3,3,2,2,2,1,1),
         (4,4,2,1,1,1,1), (6,2,2,1,1,1,1), (5,2,2,2,1,1,1), (7,2,1,1,1,1,1), (3,2,2,2,2,2,1), (4,3,2,2,1,1,1)]

def build():
    """fourteen elements: residues per prime power, structured at 7 and biased at 5"""
    res = [dict() for _ in range(14)]
    # --- 7
    a7 = rc.vp(m, 7)
    kind = rnd.random()
    if a7 == 0:
        seven_cls = [0] * 14
    else:
        st = list(rnd.choice(SEVEN))
        G = sum(st)
        if G > 14:
            st = [1] * 7; G = 7
        R = 14 - G
        seven_cls = []
        for t, sz in enumerate(st):
            seven_cls += [t] * sz
        if a7 == 1:
            # one level: the outside elements cannot be outside; give them random classes (other structures arise)
            seven_cls += [rnd.randrange(7) for _ in range(R)]
            for j in range(14):
                res[j][7] = seven_cls[j]
        else:
            # two levels: with prob 1/2 the group G is at level 2 inside one class modulo 7, outside elements in
            # other classes modulo 7 (as subclasses of sizes 2, 4, 5, 7 or random); else level 1 with second digits
            if rnd.random() < 0.6:
                g0 = rnd.randrange(7)
                for j in range(G):
                    res[j][7] = g0 + 7 * seven_cls[j]
                out = []
                rem = R
                while rem > 0:
                    sz = rnd.choice([2, 2, 4, 5, 7, 1, 3]) if rnd.random() < 0.8 else 1
                    sz = min(sz, rem)
                    v = rnd.randrange(49)
                    if rnd.random() < 0.8:
                        while v % 7 == g0:
                            v = rnd.randrange(49)
                    out += [v] * sz
                    rem -= sz
                for j in range(G, 14):
                    res[j][7] = out[j - G]
                seven_cls = seven_cls + [7 + (v) for v in out]
            else:
                seven_cls += [rnd.randrange(7) for _ in range(R)]
                mode2 = rnd.random()
                for j in range(14):
                    d2 = 0 if mode2 < 0.4 else (rnd.randrange(7) if mode2 < 0.7 else rnd.randrange(2))
                    res[j][7] = seven_cls[j] + 7 * d2
    # --- 5: the single elements of the 7-structure in one class with high probability
    a5 = rc.vp(m, 5)
    cnt = {}
    for c in seven_cls:
        cnt[c] = cnt.get(c, 0) + 1
    k5 = rnd.random()
    c0 = rnd.randrange(5)
    nclass = rnd.choice([2, 3, 4, 5, 5, 5])
    pool = rnd.sample(range(5), nclass)
    first = []
    for j in range(14):
        if cnt[seven_cls[j]] == 1 and k5 < 0.75:
            first.append(c0 if rnd.random() < 0.93 else rnd.randrange(5))
        else:
            first.append(rnd.choice(pool) if rnd.random() < 0.5 else rnd.randrange(5))
    if k5 < 0.45:
        # targeted: single elements in c0; a subclass of four in the four other classes; of three: one in c0 and
        # two in one other class; of five: one or three in c0, the others in pairs; of six: 3 + 1 + 1 + 1 outside
        # c0; larger or pairs: pairs of congruent elements, or random
        others = [c for c in range(5) if c != c0]
        bycls = {}
        for j in range(14):
            bycls.setdefault(seven_cls[j], []).append(j)
        for c, js in bycls.items():
            r = len(js)
            o = others[:]; rnd.shuffle(o)
            if r == 1:
                v = [c0]
            elif r == 4:
                v = o
            elif r == 3:
                v = [c0, o[0], o[0]]
            elif r == 5:
                v = rnd.choice([[c0, o[0], o[0], o[1], o[1]], [c0, c0, c0, o[0], o[0]], [c0, o[0], o[0], o[0], o[0]]])
            elif r == 6:
                v = rnd.choice([[o[0], o[0], o[0], o[1], o[2], o[3]], [o[0], o[0], o[1], o[1], o[2], o[2]]])
            elif r == 2:
                q = rnd.randrange(5); v = [q, q]
            else:
                v = [rnd.choice(others) for _ in range(r)]
            if rnd.random() < 0.12:
                v[rnd.randrange(r)] = rnd.randrange(5)
            for j, x in zip(js, v):
                first[j] = x
    if k5 >= 0.9:
        # no live level at level 1: at most four classes
        pool = rnd.sample(range(5), rnd.choice([1, 2, 3, 4]))
        first = [rnd.choice(pool) for _ in range(14)]
    if a5 == 1:
        for j in range(14):
            res[j][5] = first[j]
    else:
        m2 = rnd.random()
        lvl2 = rnd.random() < 0.3   # the whole structure one level down
        for j in range(14):
            if lvl2:
                res[j][5] = 3 + 5 * first[j]
            else:
                if m2 < 0.3:
                    d2 = 0
                elif m2 < 0.6:
                    d2 = rnd.randrange(5)
                elif m2 < 0.8:
                    d2 = rnd.randrange(5) if first[j] == c0 else rnd.randrange(2)
                else:
                    d2 = first[(j * 3 + 1) % 14]
                res[j][5] = first[j] + 5 * d2
    if a5 == 2 and MODE == 'r14':
        # the family of Lemma R14 (i): level 1 of 5 is one full group (6,2,2,2,2) and the class of six is a full
        # group (2,1,1,1,1) at level 2 (both levels live); the pairs congruent modulo 25 or not; which elements
        # get which residue is random or follows the classes of 7
        perm = list(range(5)); rnd.shuffle(perm)
        d = list(range(5)); rnd.shuffle(d)
        vals = [perm[0] + 5 * x for x in (d[0], d[0], d[1], d[2], d[3], d[4])]
        if rnd.random() < 0.3:
            vals[0] = perm[0] + 5 * rnd.randrange(5)
        for t in range(1, 5):
            u = rnd.randrange(5)
            v = u if rnd.random() < 0.7 else rnd.randrange(5)
            vals += [perm[t] + 5 * u, perm[t] + 5 * v]
        idx = list(range(14))
        r = rnd.random()
        if r < 0.5:
            rnd.shuffle(idx)
        elif r < 0.75:
            idx.sort(key=lambda j: (cnt[seven_cls[j]], rnd.random()))      # single elements of 7 first: in the class of six
        else:
            idx.sort(key=lambda j: (-cnt[seven_cls[j]], rnd.random()))
        for j, v in zip(idx, vals):
            res[j][5] = v
    if a5 == 2 and MODE == 'nine':
        # the nine structures of N_5 (T14) at level 2 of 5: the full groups in different classes modulo 5, the
        # outside elements in a further class modulo 5; at times one residue redrawn
        strs = [([(4, 4, 2, 2, 2)], 0), ([(6, 2, 2, 2, 2)], 0), ([(5, 1, 1, 1, 1), (1, 1, 1, 1, 1)], 0), ([(3, 1, 1, 1, 1), (3, 1, 1, 1, 1)], 0),
                ([(3, 3, 1, 1, 1), (1, 1, 1, 1, 1)], 0), ([(4, 2, 2, 2, 2)], 2), ([(3, 1, 1, 1, 1), (1, 1, 1, 1, 1)], 2), ([(2, 2, 2, 2, 2)], 4),
                ([(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)], 4)]
        grs, nout = rnd.choice(strs)
        firsts = rnd.sample(range(5), 4)
        vals = []
        for gi, szs in enumerate(grs):
            d = list(range(5)); rnd.shuffle(d)
            for t, sz in enumerate(szs):
                vals += [firsts[gi] + 5 * d[t]] * sz
        g = firsts[len(grs)]
        if nout == 2:
            u = rnd.randrange(5); v = u if rnd.random() < 0.8 else rnd.randrange(5)
            vals += [g + 5 * u, g + 5 * v]
        elif nout == 4:
            r = rnd.random()
            if r < 0.4:
                u = rnd.randrange(5); vals += [g + 5 * u] * 4
            elif r < 0.8:
                u, v = rnd.sample(range(5), 2); vals += [g + 5 * u] * 2 + [g + 5 * v] * 2
            else:
                vals += [g + 5 * rnd.randrange(5) for _ in range(4)]
        if rnd.random() < 0.15:
            vals[rnd.randrange(14)] = rnd.randrange(25)
        idx = list(range(14))
        r = rnd.random()
        if r < 0.5:
            rnd.shuffle(idx)
        elif r < 0.75:
            idx.sort(key=lambda j: (cnt[seven_cls[j]], rnd.random()))
        else:
            idx.sort(key=lambda j: (-cnt[seven_cls[j]], rnd.random()))
        for j, v in zip(idx, vals):
            res[j][5] = v
    # --- 11, 13
    for p in (11, 13):
        if m % p == 0:
            r = rnd.random()
            if r < 0.4:
                vals = [0] * 14
            elif r < 0.7:
                pool = rnd.sample(range(p), rnd.choice([2, 3]))
                vals = [rnd.choice(pool) for _ in range(14)]
            elif r < 0.9 and p == 11:
                # structure (4,1^10) of 11, the four with the others' class of 5 completed
                vals = list(range(1, 11)) + [0] * 4
                rnd.shuffle(vals)
            else:
                vals = [rnd.randrange(p) for _ in range(14)]
            for j in range(14):
                res[j][p] = vals[j]
    return sorted(crtc(r) for r in res)

S = rc.signs(14)
allsame = np.zeros(S.shape[0], dtype=bool); allsame[0] = True   # first sign +, all + : row 0
assert S[0].sum() == 14
stat = {}
def inc(k, v=1):
    stat[k] = stat.get(k, 0) + v
def mx(k, v):
    stat[k] = max(stat.get(k, 0), v)
fails = []
seen = 0
while time.time() - t0 < secs:
    A = build()
    seen += 1
    mk, bm = rc.nprime_mask(A, m)
    nN = 2 * int(mk.sum())
    fl = rc.first_live(A, m, 5)
    if fl is None:
        inc('no live level of 5')
        mx('largest N-prime without a live level of 5', nN)
        if nN:
            inc('no live level of 5, N-prime not empty')
        # (i): every signing of N' has fourteen equal signs
        if np.any(mk & ~allsame):
            fails.append(('(i)', A))
        # N_7x empty
        for e in n7x_divs(A):
            if np.any(bm[e] & mk):
                fails.append(('(i) N_7x', A, e))
        continue
    i1, full, groups = fl
    sizes = rc.class_sizes(A, 5 ** i1)
    big = max(sizes.values())
    n5 = bm[5 ** i1] & mk
    # N_7x by its definition
    n7x = np.zeros(S.shape[0], dtype=bool)
    for e in n7x_divs(A):
        n7x |= (bm[e] & mk)
    if np.any(n7x):
        inc('N_7x not empty')
        mx('largest N_7x', 2 * int(n7x.sum()))
        stat['least largest class beside N_7x'] = min(stat.get('least largest class beside N_7x', 99), big)
        if big < 6:
            fails.append(('(ii)', A))
    other = mk & ~n5 & ~allsame
    if np.any(other):
        inc('N-prime has a signing outside N_5 and outside fourteen equal signs')
        stat['least largest class beside such a signing'] = min(stat.get('least largest class beside such a signing', 99), big)
    if big < 6:
        inc('live level of 5, classes of at most five')
        mx('largest N-prime, classes of at most five', nN)
        if nN:
            inc('live level of 5, classes of at most five, N-prime not empty')
        if np.any(other):
            fails.append(('(iii)', A))
    else:
        inc('live level of 5, a class of six or more')
        if nN:
            inc('a class of six or more, N-prime not empty')
    if len(rc.live_levels(A, m, 5)) > 1:
        inc('two live levels of 5')
        if nN:
            inc('two live levels of 5, N-prime not empty')
    if len(rc.live_levels(A, m, 7)) > 1:
        inc('two live levels of 7')
        if nN:
            inc('two live levels of 7, N-prime not empty')
    # the nine structures: N_5 not empty => at least ten elements in full groups of level i1;
    # all fourteen in one group => sizes (4,4,2,2,2) or (6,2,2,2,2)
    if np.any(n5):
        inc('N_5 not empty')
        infull = sum(sum(sub.values()) for sub in full.values())
        key = tuple(sorted((tuple(sorted(sub.values(), reverse=True)) for sub in full.values()), reverse=True)) + (14 - infull,)
        inc('N_5 structure %s' % (key,))
        mx('N_5 largest for %s' % (key,), 2 * int(n5.sum()))
        if infull < 10:
            fails.append(('nine structures: fewer than ten in full groups', A))
        if len(groups) == 1 and key not in (((4, 4, 2, 2, 2), 0), ((6, 2, 2, 2, 2), 0)):
            fails.append(('nine structures: one group', A, key))
    mx('largest N-prime', nN)
    if len(fails) > 20:
        break

print('t14.py (mode %s): modulus %d, seed %d, %d multisets of fourteen elements, %.0f seconds' % (MODE, m, seed, seen, time.time() - t0))
for k in sorted(stat):
    print('   %s: %s' % (k, stat[k]))
print('   FAILURES: %d' % len(fails))
for f in fails[:20]:
    print('   FAIL', f)
