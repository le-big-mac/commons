"""Referee n24a, second look, copy S: Step 3 of referee n24b's change 2 against exact counts (cntref.py, copied here).
Heavy B with (14,4,2,2,2) or (16,2,2,2,2) at level 1 of 5.  With T2 := the signings of N' bad at some 5·e'' (e'' > 1 prime to
15, level 1 of 5) and not bad at 5, and A := A(B): Step 3 claims |A| + |T2 minus A| <= 2056.
usage: s3.py built            the five structures of the kind 7 on Z_35: T2 minus A = 32, 8, 16 (fourteen) and 16, 14 (sixteen)
       s3.py rand N SEED SEC  random laid families on Z_N (N = 385, 5005, 1925, 25025); on N with 25 the big class is split
                              (4,4,2,2,2) or (4,4,4,2,2) at the second level and |N'| <= 27616 / 26984 is asserted as well"""
import sys, time, random
import numpy as np
from cntref import analyse, union, kinds, crt, structure, live_levels, factor

def parts(B, n):
    res, live = analyse(B, n)
    A = union([s for d, s in res.items() if d % 5]); P = res[5]
    f5 = factor(n)[5]
    hi = union([s for d, s in res.items() if d % 25 == 0]) if f5 > 1 else np.zeros(0, dtype=np.int64)
    T2 = union([s for d, s in res.items() if d % 5 == 0 and d % 25 and d > 5])
    T2 = T2[~np.isin(T2, P)]
    T2nA = T2[~np.isin(T2, A)]
    N = union(list(res.values()))
    kq = {q: len(s) for q, s in kinds(res, live, True).items()}
    return dict(N=len(N), p=len(P), A=len(A), T2=len(T2), T2nA=len(T2nA), hi=len(hi), kq=kq), res, live

def lay(sizes, order):
    r = [None] * 24; pos = 0
    for c, s in enumerate(sizes):
        for _ in range(s): r[order[pos]] = c; pos += 1
    return r

if sys.argv[1] == 'built':
    # elements: (class at 5, class at 7); class 0 at 5 is D, class 0 at 7 is the big class K0
    def mk(cells):
        r5 = []; r7 = []
        for c5, c7, k in cells: r5 += [c5] * k; r7 += [c7] * k
        assert len(r5) == 24, len(r5)
        return [crt([a, b], [5, 7]) for a, b in zip(r5, r7)]
    S = {}
    # fourteen, (10,4,2^5), alpha: K0 = the three classes of two and the class of four; K4 and the pairs in D
    S['(14,4,2,2,2) with (10,4,2^5), K0 = all elements outside D'] = (mk([(1, 0, 4), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 1, 4)] + [(0, j, 2) for j in range(2, 7)]), 32)
    S['(14,4,2,2,2) with (10,4,2^5), two elements of D in K0'] = (mk([(1, 0, 2), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 0, 2), (0, 1, 2), (1, 1, 2)] + [(0, j, 2) for j in range(2, 7)]), 8)
    S['(14,4,2,2,2) with (12,2^6)'] = (mk([(1, 0, 4), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 0, 2)] + [(0, j, 2) for j in range(1, 7)]), 16)
    S['(16,2,2,2,2) with (10,4,2^5)'] = (mk([(1, 0, 2), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 0, 2), (0, 1, 4)] + [(0, j, 2) for j in range(2, 7)]), 16)
    S['(16,2,2,2,2) with (12,2^6)'] = (mk([(1, 0, 2), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 0, 4)] + [(0, j, 2) for j in range(1, 7)]), 14)
    for name, (B, want) in S.items():
        o, res, live = parts(B, 35)
        # is the signing with twenty-four equal signs among T2 minus A ?
        full = (1 << 24) - 1; T2 = union([res[35]]); T2 = T2[~np.isin(T2, res[5])]; T2nA = T2[~np.isin(T2, res[7])]
        print('%s on Z_35: structures %s %s; N\' %d = p %d + A %d + T2 minus A %d (the count of the proof: %d); |A| + |T2 minus A| = %d; twenty-four equal signs in T2 minus A: %s'
              % (name, structure(B, 5, 1), structure(B, 7, 1), o['N'], o['p'], o['A'], o['T2nA'], want, o['A'] + o['T2nA'], bool(np.isin(full, T2nA))))
        assert o['T2nA'] == want and o['A'] + o['T2nA'] <= 2056 and o['N'] == o['p'] + o['A'] + o['T2nA']
    print('all assertions hold')
else:
    N = int(sys.argv[2]); rnd = random.Random(int(sys.argv[3])); SEC = float(sys.argv[4]); T0 = time.time(); F = factor(N)
    L5 = [(14, 4, 2, 2, 2), (16, 2, 2, 2, 2)]; L7 = [(10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2), (8, 6, 2, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2)]
    PT = {(14, 4, 2, 2, 2): (24024, 1536), (16, 2, 2, 2, 2): (22880, 2048)}
    top = {}; n = 0; fails = 0; nT2 = 0
    while time.time() - T0 < SEC:
        l5 = rnd.choice(L5); l7 = rnd.choice(L7 if rnd.random() < 0.85 else L7[:2])
        idx = list(range(24)); r5 = lay(l5, idx)            # elements 0.. in D first
        mode = rnd.choice(['small-in-K0', 'small-in-K0', 'kind11', 'rand'])
        if mode == 'small-in-K0':
            # the elements outside D first into the big class of 7, the rest of D after them (some shuffling of the tail)
            o7 = list(range(l5[0], 24)); tail = list(range(l5[0])); rnd.shuffle(tail)
            if rnd.random() < 0.3:
                k = rnd.choice([2, 4]); o7 = tail[:k] + o7; tail = tail[k:]
            o7 += tail
        elif mode == 'kind11':
            # ten elements of D and Q (class 4 at 5) into the big class, the other six of D u Q one into each small class
            dq = list(range(l5[0])) + [j for j in range(24) if r5[j] == 4]; rnd.shuffle(dq); rest = [j for j in range(24) if j not in dq]; rnd.shuffle(rest)
            big = dq[:10]; six = dq[10:16]; more = dq[16:] + rest
            o7 = big + more[:l7[0] - 10]; more = more[l7[0] - 10:]
            for c in range(1, 7):
                o7 += [six[c - 1]] + more[:l7[c] - 1]; more = more[l7[c] - 1:]
        else:
            o7 = idx[:]; rnd.shuffle(o7)
        r7 = lay(l7, o7)
        res = {5 ** F[5]: None, 7: r7}
        if F[5] == 1: res[5] = r5
        else:
            sub = (4, 4, 2, 2, 2) if l5[0] == 14 else (4, 4, 4, 2, 2); od = list(range(l5[0])); rnd.shuffle(od)
            d2 = lay(sub, od + list(range(l5[0], 24)))[:l5[0]]
            res[25] = [r5[j] + 5 * (d2[j] if j < l5[0] else 0) for j in range(24)]
        for p in (11, 13):
            if p not in F: continue
            t = rnd.random()
            if mode == 'kind11' and p == 11 and t < 0.7:
                rp = [None] * 24; ds = rnd.sample(range(11), 11)
                for i, j in enumerate(big): rp[j] = ds[i]
                for j in six: rp[j] = ds[10]
                others = [j for j in range(24) if rp[j] is None]
                for j in others: rp[j] = rp[rnd.choice(big + six)] if rnd.random() < 0.8 else rnd.randrange(11)
            elif t < 0.3: rp = lay((4,) + (2,) * 10, rnd.sample(range(24), 24)) if p == 11 else [0] * 24
            elif t < 0.75:
                # single elements of p in the big class of 7 first
                lo = 6 if p == 11 else 9; k = rnd.randint(lo, max(lo, min(p - 1, l7[0]))); rest_n = 24 - k
                sizes = [1] * k; m = p - k; base = [2] * m
                if rest_n < 2 * m: sizes = None
                else:
                    for _ in range(rest_n - 2 * m): base[rnd.randrange(m)] += 1
                    sizes += base
                if sizes is None: rp = [rnd.randrange(3) for _ in range(24)]
                else:
                    o = sorted(range(24), key=lambda j: (r7[j] != 0, rnd.random())); ds = rnd.sample(range(p), p); rp = [None] * 24; pos = 0
                    for c, s in enumerate(sizes):
                        for _ in range(s): rp[o[pos]] = ds[c]; pos += 1
            else:
                vals = rnd.sample(range(p), rnd.choice([1, 2, 3])); rp = [rnd.choice(vals) for _ in range(24)]
            res[p] = rp
        mods = list(res); B = [crt([res[m][j] for m in mods], mods) for j in range(24)]
        o, rs, live = parts(B, N); n += 1
        p, t = PT[l5]
        assert o['p'] == p, (o, l5)
        key = (l5, l7); cur = top.setdefault(key, dict(sumAT=0, T2nA=0, A=0, N=0, cnt=0, withT2nA=0))
        cur['cnt'] += 1; cur['sumAT'] = max(cur['sumAT'], o['A'] + o['T2nA']); cur['T2nA'] = max(cur['T2nA'], o['T2nA']); cur['A'] = max(cur['A'], o['A']); cur['N'] = max(cur['N'], o['N'])
        if o['T2nA']: cur['withT2nA'] += 1; nT2 += 1
        bad = o['A'] + o['T2nA'] > 2056 or o['N'] > p + t + 2056
        if bad:
            fails += 1; print('REFUTATION', l5, l7, o, 'n =', N, 'B =', sorted(B), flush=True)
    print('Step 3, modulus %d, seed %s, %.0f s: %d heavy multisets; asserted for each: |A| + |T2 minus A| <= 2056 and |N\'| <= p + t + 2056; refutations: %d; multisets with a signing in T2 minus A: %d' % (N, sys.argv[3], time.time() - T0, n, fails, nT2))
    for key in sorted(top):
        c = top[key]; print('   ', key[0], 'with', key[1], ': %d multisets (%d with T2 minus A not empty); largest |T2 minus A| %d, largest |A| %d, largest |A| + |T2 minus A| %d, largest |N\'| %d' % (c['cnt'], c['withT2nA'], c['T2nA'], c['A'], c['sumAT'], c['N']))
