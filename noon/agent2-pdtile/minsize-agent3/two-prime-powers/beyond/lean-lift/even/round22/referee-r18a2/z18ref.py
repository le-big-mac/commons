# Second look: the class of eighteen.  Z(C) from the definition (signings bad at some 3^j*e, j >= 1, 3 not dividing e, and at no
# divisor of this e, 1 included), with the pieces of Lemma Z18 and the clauses of Remark Z18' (1), (2), (3) asserted, and
# Remark W22' on built multisets of twenty-two elements.  usage: z18ref.py MODE SECONDS SEED
import sys, time, random
import numpy as np
from rc_lib import *

viol = []
st = {'n': 0, 'maxZ': {}, 'best': {}, 'n888': 0, 'maxS_888': 0, 'maxS_666': 0, 'maxS_not888': 0, 'maxZ_all': 0,
      'ncs': {}, 'ZandN': 0, 'fine': {}}
ZMAX = {(6, 6, 6): 8528, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k

def split3(vals, a3):
    """3-split of a list of residues: (level, list of index lists), classes by size, largest first; (None, [all]) if none"""
    for j in range(1, a3 + 1):
        cl = {}
        for t, b in enumerate(vals):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None, [list(range(len(vals)))]

def sizes_of(vals, a3):
    return tuple(len(c) for c in split3(vals, a3)[1])

def nprime_count(A, m3, rng):
    divs = divisors(m3)
    mask = bad_masks(A, divs, rng)
    return 2 * int((((mask & np.uint64(1)) == 0) & (mask != 0)).sum())

def analyse18(C, n, rng, tag, quiet=True):
    def V(msg):
        viol.append((tag, n, list(C), msg))
        print('VIOLATION', tag, n, list(C), msg, flush=True)
    m = len(C)
    assert m == 18
    fac = factorize(n)
    a3 = fac[3]
    m3 = n // 3 ** a3
    divs = divisors(n)
    dset_index = {d: k for k, d in enumerate(divs)}
    mask = bad_masks(C, divs, rng)
    j1, cls = split3(C, a3)
    sp = tuple(len(c) for c in cls)
    vals, inv = np.unique(mask, return_inverse=True)
    pF0 = np.zeros(len(vals), dtype=bool)
    pN = np.zeros(len(vals), dtype=bool)
    pII = np.zeros(len(vals), dtype=bool)
    pIII = np.zeros(len(vals), dtype=bool)
    pZ = np.zeros(len(vals), dtype=bool)
    pBad = np.zeros(len(vals), dtype=bool)
    for t, v in enumerate(vals):
        v = int(v)
        if v == 0:
            continue
        D = [divs[k] for k in range(len(divs)) if (v >> k) & 1]
        Ds = set(D)
        pBad[t] = True
        pF0[t] = 1 in Ds
        pN[t] = (1 not in Ds) and any(d > 1 and d % 3 for d in D)
        if j1 is not None:
            pII[t] = any(v3(d) == j1 for d in D)
            pIII[t] = any(v3(d) > j1 for d in D)
        z = False
        for d in D:
            if d % 3 == 0:
                e = d // 3 ** v3(d)
                if not any(g in Ds for g in divisors(e)):
                    z = True
                    break
        pZ[t] = z
    F0 = pF0[inv]
    N = pN[inv]
    Z = pZ[inv]
    II = pII[inv] & ~F0
    III = pIII[inv] & ~F0
    nZ = 2 * int(Z.sum())
    nN = 2 * int(N.sum())
    nZN = 2 * int((Z & N).sum())
    nIII = 2 * int(III.sum())
    r = {'split': sp, 'Z': nZ, 'N': nN, 'ZN': nZN, 'III': nIII, 'bad_out0': 2 * int((pBad[inv] & ~F0).sum())}
    if np.any(Z & F0):
        V('a signing of Z(C) with sum 0')
    # first sentence of Lemma Z18: Z(C) in (II u III) minus F_0; for two classes in III minus F_0
    if np.any(Z & ~(II | III)):
        V('Lemma Z18, first sentence: a signing of Z(C) outside II u III')
    if len(sp) == 2 and np.any(Z & ~III):
        V('Lemma Z18, first sentence: two classes and a signing of Z(C) outside III')
    if len(sp) == 1 and nZ:
        V('Z(C) not empty for a class that does not split')
    nE = nS = nSZ = 0
    if len(sp) == 3:
        idx = np.flatnonzero(II)
        sg = np.ones((len(idx), m), dtype=np.int64)
        for j in range(1, m):
            sg[:, j] = ((idx >> (j - 1)) & 1) * 2 - 1
        s = [sg[:, c].sum(axis=1) for c in cls]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        nE = 2 * int(eq.sum())
        nS = 2 * int((~eq).sum())
        nSZ = 2 * int((Z[idx] & ~eq).sum())
    r.update({'E': nE, 'S': nS, 'SZ': nSZ})
    bound = ZMAX.get(sp, 8412)
    if nZ > bound:
        V('Lemma Z18: |Z(C)| = %d > %d for %s' % (nZ, bound, sp))
    fine = None
    if sp == (6, 6, 6):
        ncs = []
        for c in range(3):
            A = [C[t] % m3 for cc in range(3) if cc != c for t in cls[cc]]
            ncs.append(nprime_count(A, m3, rng))
        r['ncs'] = tuple(sorted(ncs, reverse=True))
        st['ncs'][r['ncs']] = max(st['ncs'].get(r['ncs'], 0), nS)
        if nE != 7184:
            V('(6,6,6): |E| = %d' % nE)
        if nIII > 1248:
            V('(6,6,6): |III - F_0| = %d' % nIII)
        if nZ > 7184 + 1248 + nSZ:
            V('(6,6,6): |Z| = %d > 7184 + 1248 + %d' % (nZ, nSZ))
        if any(x not in (0, 4, 6, 8) for x in ncs):
            V('N12: n_c = %s' % ncs)
        e666 = (ncs[0] * ncs[1] + ncs[0] * ncs[2] + ncs[1] * ncs[2]) // 2
        if nS > e666:
            V('T18 Lemma E666 (1): |S\'| = %d > %d, n = %s' % (nS, e666, ncs))
        if nS > 96:
            V('(6,6,6): |S\'| = %d > 96' % nS)
        if ncs == [8, 8, 8]:
            st['n888'] += 1
            st['maxS_888'] = max(st['maxS_888'], nS)
            if nS > 36:
                V('Remark Z18\' (2): |S\'| = %d > 36 with n = (8,8,8)' % nS)
        else:
            st['maxS_not888'] = max(st['maxS_not888'], nS)
            if nS > 80:
                V('Remark Z18\' (2) / T18 Remark E666\': |S\'| = %d > 80, n = %s' % (nS, ncs))
        st['maxS_666'] = max(st['maxS_666'], nS)
        if nZ > 8512:
            V('Remark Z18\' (2): |Z(C)| = %d > 8512' % nZ)
        fine = ('666',)
    elif sp == (10, 4, 4):
        c10 = [C[t] for t in cls[0]]
        s10 = sizes_of(c10, a3)
        full = False
        for cc in (1, 2):
            A = [C[t] % m3 for t in cls[0] + cls[cc]]
            a5 = factorize(m3).get(5, 0)
            fs = first_split(A, 5, a5) if a5 else None
            if fs is not None and fs[1] == (4, 4, 2, 2, 2):
                full = True
        if s10 != (6, 2, 2) and nZ > 8426:
            V('Remark Z18\' (3): (10,4,4), class of ten %s, |Z| = %d > 8426' % (s10, nZ))
        if full and nZ > 8458:
            V('Remark Z18\' (3): (10,4,4) with a union (4,4,2,2,2), |Z| = %d > 8458' % nZ)
        fine = ('1044', s10, full)
    elif sp == (14, 2, 2):
        c14 = [C[t] for t in cls[0]]
        j14, cl14 = split3(c14, a3)
        s14 = tuple(len(c) for c in cl14)
        s10 = None
        if s14 != (10, 2, 2):
            if nZ > 8422:
                V('Remark Z18\' (3): (14,2,2), class of fourteen %s, |Z| = %d > 8422' % (s14, nZ))
        else:
            s10 = sizes_of([c14[t] for t in cl14[0]], a3)
            if s10 != (6, 2, 2) and nZ > 8430:
                V('Remark Z18\' (3): (14,2,2) over (10,2,2), class of ten %s, |Z| = %d > 8430' % (s10, nZ))
        fine = ('1422', s14, s10)
    elif sp == (8, 6, 4):
        fine = ('864',)
    else:
        fine = ('other',)
    if nZ > 8432:
        ok = sp in ((6, 6, 6), (8, 6, 4)) or (sp == (10, 4, 4) and fine[1] == (6, 2, 2)) or \
            (sp == (14, 2, 2) and fine[1] == (10, 2, 2) and fine[2] == (6, 2, 2))
        if not ok:
            V('Remark Z18\' (3), last sentence: |Z| = %d with %s %s' % (nZ, sp, fine))
    st['fine'][fine] = max(st['fine'].get(fine, 0), nZ)
    st['n'] += 1
    if nZ > st['maxZ'].get(sp, -1):
        st['maxZ'][sp] = nZ
        st['best'][sp] = (n, list(C), dict(r))
    st['maxZ_all'] = max(st['maxZ_all'], nZ)
    if nZN:
        st['ZandN'] += 1
    r['fine'] = fine
    r['Zmask'] = Z
    r['Nmask'] = N
    return r

def crt(res, qs):
    n = 1
    for q in qs:
        n *= q
    x = 0
    for r, q in zip(res, qs):
        N = n // q
        x += r * N * pow(N, -1, q)
    return x % n

def coords(n):
    return [p ** a for p, a in sorted(factorize(n).items())]

def lift(C, n0, n, rnd, how):
    """the multiset C of Z_n0 on Z_n (n0 | n, n/n0 coprime to n0 or a higher power of a prime of n0)"""
    q0 = coords(n0)
    q1 = coords(n)
    out = []
    extra = {}
    for b in C:
        res = []
        for q in q1:
            p = min(factorize(q))
            old = [x for x in q0 if x % p == 0]
            if old:
                r = b % old[0]
                if q > old[0]:
                    key = (q, r)
                    if how == 'zero':
                        r = r
                    else:
                        if key not in extra:
                            extra[key] = rnd.randrange(q // old[0])
                        r = r + old[0] * extra[key]
                res.append(r % q)
            else:
                if how == 'zero':
                    res.append(0)
                elif how == 'class5':
                    # copy the residue modulo 5 into the new coordinate (aligned with the classes of 5)
                    res.append((b % 5) % q)
                else:
                    res.append(rnd.randrange(q))
        out.append(crt(res, q1))
    return out

def perturb(C, n, rnd, k, w3):
    qs = coords(n)
    C = list(C)
    for _ in range(k):
        j = rnd.randrange(len(C))
        res = [C[j] % q for q in qs]
        if rnd.random() < w3:
            t = 0
        else:
            t = rnd.randrange(1, len(qs)) if len(qs) > 1 else 0
        if rnd.random() < 0.5:
            res[t] = rnd.randrange(qs[t])
        else:
            res[t] = C[rnd.randrange(len(C))] % qs[t]
        C[j] = crt(res, qs)
        if rnd.random() < 0.3:
            j2 = rnd.randrange(len(C))
            r2 = [C[j2] % q for q in qs]
            r2[t] = res[t]
            C[j2] = crt(r2, qs)
    return C

E1 = (1215, [71, 137, 176, 218, 260, 260, 320, 320, 368, 464, 557, 662, 704, 785, 785, 854, 866, 1193])
NAMED = [
    E1,
    (2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
    (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
    (4725, [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890]),
    (2835, [648, 648, 489, 489, 2112, 2112, 1297, 1297, 820, 820, 424, 424, 1298, 1298, 596, 596, 380, 380]),
]

def show(tag, n, C, r):
    print('%s Z_%d %s: 3-split %s %s, |Z(C)| = %d, |E| = %d, |III - F_0| = %d, |S\'| = %d, S\' in Z: %d, |N\'(C)| = %d, |Z & N\'| = %d%s'
          % (tag, n, C, r['split'], r['fine'], r['Z'], r['E'], r['III'], r['S'], r['SZ'], r['N'], r['ZN'],
             ', n_c = %s' % (r['ncs'],) if 'ncs' in r else ''), flush=True)

def pairs_check(C, n, rng, rnd, tag):
    """Remark W22': B = 3C u {p,p} u {q,q} on Z_(3n), p = 1 mod 3, q = 2 mod 3"""
    n3 = 3 * n
    C3 = [3 * c % n3 for c in C]
    p = (1 + 3 * rnd.randrange(n)) % n3
    q = (2 + 3 * rnd.randrange(n)) % n3
    B = C3 + [p, p, q, q]
    r = analyse18(C3, n3, rng, tag + ' (3C)')
    divs = divisors(n3)
    mask = bad_masks(B, divs, rng)
    be = np.uint64(sum(1 << k for k, d in enumerate(divs) if d > 1 and d % 3))
    b3 = np.uint64(sum(1 << k for k, d in enumerate(divs) if d % 9 == 0))
    notF0 = (mask & np.uint64(1)) == 0
    W = np.flatnonzero(notF0 & ((mask & b3) != 0) & ((mask & be) == 0))
    low = np.unique(W & ((1 << 17) - 1))
    XW = 2 * len(low)
    nW = 2 * len(W)
    want = 2 * int((r['Zmask'] & ~r['Nmask']).sum())
    ok = (XW == want) and (nW == 4 * XW)
    # the same set, signing by signing
    zn = np.flatnonzero(r['Zmask'] & ~r['Nmask'])
    same = len(zn) == len(low) and np.array_equal(np.sort(zn), np.sort(low))
    if not (ok and same):
        viol.append((tag, n3, B, 'W22\''))
        print('VIOLATION', tag, n3, B, 'Remark W22\': X_W = %d, |Z(C) - N\'(C)| = %d, |W| = %d, same set %s' % (XW, want, nW, same), flush=True)
    return XW, want, nW, r

def main():
    mode, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    if mode == 'named':
        for n, C in NAMED:
            r = analyse18(C, n, rng, 'named')
            show('named', n, C, r)
        r = analyse18(E1[1], E1[0], rng, 'E1')
        assert r['Z'] == 8468 and r['E'] == 7184 and r['III'] == 1248 and r['S'] == 36 and r['SZ'] == 36 and r['N'] == 0, r
        print('asserted for the class on Z_1215: |Z(C)| = 8468, |E| = 7184, |III - F_0| = 1248, |S\'| = 36, all of S\' in Z(C), N\'(C) empty; classes modulo 5: %s'
              % (sorted([sum(1 for b in E1[1] if b % 5 == x) for x in range(5)], reverse=True),))
    elif mode == 'pairs':
        npairs = 0
        zn_cases = 0
        while time.time() - t0 < secs:
            n, C = rnd.choice(NAMED)
            if rnd.random() < 0.7:
                C = perturb(C, n, rnd, rnd.choice([1, 2, 3]), 0.2)
            XW, want, nW, r = pairs_check(C, n, rng, rnd, 'pairs')
            npairs += 1
            if r['ZN']:
                zn_cases += 1
            if npairs <= 6:
                print('pairs: Z_%d, 3-split %s: X_W = %d, |Z(C) - N\'(C)| = %d, |W| = %d, |Z(C)| = %d, |N\'(C)| = %d' % (3 * n, r['split'], XW, want, nW, r['Z'], r['N']), flush=True)
        print('Remark W22\': multisets of twenty-two elements with two pairs of equal elements:', npairs, '; of them with Z(C) meeting N\'(C):', zn_cases)
    elif mode == 'deal666':
        # the 3-tree of the class on Z_1215 (three classes of six, |E| = 7184, |III - F_0| = 1248), the residues at 5
        # (or 25) and 7 dealt again: each class of six gets a size vector over the classes of 5
        base3 = [b % 243 for b in E1[1]]
        j1, cls = split3(base3, 5)
        vecs = [(2, 1, 1, 1, 1), (3, 0, 1, 1, 1), (1, 2, 1, 1, 1), (2, 2, 0, 1, 1), (2, 0, 2, 1, 1), (0, 2, 2, 1, 1), (2, 2, 2, 0, 0),
                (4, 2, 0, 0, 0), (3, 3, 0, 0, 0), (2, 2, 1, 1, 0), (4, 1, 1, 0, 0), (6, 0, 0, 0, 0), (3, 1, 1, 1, 0), (1, 1, 1, 1, 2),
                (0, 0, 2, 2, 2), (4, 0, 0, 1, 1), (0, 4, 0, 1, 1), (2, 4, 0, 0, 0), (0, 2, 4, 0, 0), (5, 1, 0, 0, 0), (1, 1, 2, 2, 0)]
        while time.time() - t0 < secs:
            n = rnd.choice([1215, 8505, 8505, 6075, 42525])
            qs = coords(n)
            res5 = [0] * 18
            for c in cls:
                v = list(rnd.choice(vecs))
                if rnd.random() < 0.5:
                    rnd.shuffle(v)
                slots = [x for x, k in enumerate(v) for _ in range(k)]
                rnd.shuffle(slots)
                for t, x in zip(c, slots):
                    res5[t] = x
            C = []
            lev2 = {}
            for t in range(18):
                res = []
                for q in qs:
                    if q == 243:
                        res.append(base3[t])
                    elif q == 5:
                        res.append(res5[t])
                    elif q == 25:
                        style = lev2.setdefault('style', rnd.choice(['class', 'rand', 'pairs']))
                        if style == 'class':
                            d2 = lev2.setdefault(res5[t], rnd.randrange(5))
                        elif style == 'pairs':
                            d2 = lev2.setdefault((res5[t], base3[t] % 27), rnd.randrange(5))
                        else:
                            d2 = rnd.randrange(5)
                        res.append(res5[t] + 5 * d2)
                    else:
                        st7 = lev2.setdefault('s7', rnd.choice(['zero', 'by5', 'rand', 'by3']))
                        if st7 == 'zero':
                            res.append(0)
                        elif st7 == 'by5':
                            res.append((res5[t] * lev2.setdefault('m7', rnd.randrange(1, 7))) % q)
                        elif st7 == 'by3':
                            res.append(lev2.setdefault(('c7', base3[t] % 9), rnd.randrange(q)))
                        else:
                            res.append(rnd.randrange(q))
                C.append(crt(res, qs))
            analyse18(C, n, rng, 'deal666')
    elif mode == 'climb':
        targets = [1215, 8505, 6075, 13365, 2835, 4725, 8505, 14175]
        while time.time() - t0 < secs:
            n0, C0 = rnd.choice(NAMED + [E1, E1])
            cands = [x for x in targets if x % n0 == 0]
            n = rnd.choice(cands)
            C = lift(C0, n0, n, rnd, rnd.choice(['zero', 'rand', 'class5'])) if n != n0 else list(C0)
            r = analyse18(C, n, rng, 'climb start')
            cur, curZ = C, r['Z']
            stall = 0
            w3 = rnd.choice([0.0, 0.0, 0.15, 0.4])
            while stall < 60 and time.time() - t0 < secs:
                cand = perturb(cur, n, rnd, rnd.choice([1, 1, 2, 3]), w3)
                r = analyse18(cand, n, rng, 'climb')
                if r['Z'] >= curZ:
                    if r['Z'] > curZ:
                        stall = 0
                    cur, curZ = cand, r['Z']
                stall += 1
    print('mode', mode, 'seed', seed, 'seconds %.0f' % (time.time() - t0))
    for k, v in st.items():
        if k == 'best':
            for sp, b in v.items():
                print('   best', sp, b[0], b[1], {x: y for x, y in b[2].items() if x not in ('Zmask', 'Nmask')})
        else:
            print('  ', k, v)
    print('violations:', len(viol))
    print('done')

main()
