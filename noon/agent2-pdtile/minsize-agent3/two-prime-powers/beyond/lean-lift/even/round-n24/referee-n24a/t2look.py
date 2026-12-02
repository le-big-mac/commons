"""Referee n24a, second look, 1 December 2026: counts against the statements added after the reports (referee n24b's
arguments as the author wrote them out): Fact P24, Proposition T24 (a), (c), Proposition P24 (i), (ii); by-product: the
largest |N'| met for (14,4,2,2,2) and (16,2,2,2,2) by list of 7.  Counter: cntref.py (from the definition).
usage: t2look.py MODE MODULUS SEED SECONDS
MODE: factp  fourteen, sixteen, eighteen elements on a modulus prime to 105: no signing outside sum 0 is bad at any divisor
      t24    fourteen or sixteen elements on a modulus 5^a 7^b (11): the signings outside sum 0 bad at 5^k m, k a live level of
             5 for A, m prime to 15: at most 32 (fourteen), 128 (sixteen); fourteen equal signs are not among them
      p24    twenty-four elements, heavy at level 1 of 5 with (12,4,4,2,2), (12,6,2,2,2), (14,4,2,2,2), (16,2,2,2,2), the big
             class split modulo 25; 7 laid so that the big class with a class of two can have its signings of the kind 7;
             asserted: T+ at most t; under the three lists of 7 of P24 (i): T'' inside A(B); (ii): |N'| <= 28552, 27096;
             for fourteen and sixteen: |N'| <= 27808, 27240 (the text's bounds); counted: multisets above 27616, 26984"""
import sys, time
import numpy as np
from tref import MODE, N, SEED, SECONDS, rnd, F, T0, lay, compositions, order_by      # tref's own modes do not run
from cntref import factor, divisors, bad_set, analyse, union, kinds, crt, structure, live_levels, level

fails = []
def refute(what, B, extra=''):
    fails.append(what); print('REFUTATION', what, 'n =', N, 'B =', sorted(B), extra, flush=True)

def single(p, m, order, kmin):
    """residues modulo p: k single elements first, the others in p - k classes of at least two (or fewer classes)"""
    for _ in range(200):
        k = rnd.randint(kmin, min(p, m)); rest = m - k
        if k == p:
            if rest == 0: return lay(p, 1, [[1] * p], order, rnd)
            continue
        parts = p - k if rnd.random() < 0.7 else rnd.randint(1, p - k)
        if rest < 2 * parts: continue
        least = 3 if rest >= 3 * parts and rnd.random() < 0.5 else 2
        return lay(p, 1, [[1] * k + compositions(rest, parts, least, rnd)], order, rnd)
    return lay(p, 1, [[m]], order, rnd)

def tree(p, a, size, depth, full_at_top):
    """digits of `size` elements of one class at the levels depth..a of p (as numbers below p^(a-depth+1))"""
    if depth > a: return [0] * size
    t = rnd.random()
    if size >= p and (full_at_top or t < 0.6):
        u = rnd.random()
        if u < 0.35: sizes = [size - (p - 1)] + [1] * (p - 1)
        elif u < 0.7 and size >= 2 * p: sizes = compositions(size, p, 2, rnd)
        else: sizes = compositions(size, p, 1, rnd)
    elif t < 0.8: sizes = [size]
    else: sizes = compositions(size, min(size, rnd.choice([2, 2, 3])), 1, rnd)
    digs = rnd.sample(range(p), len(sizes)); out = []
    for d, z in zip(digs, sizes): out += [d + p * x for x in tree(p, a, z, depth + 1, False)]
    return out

if MODE == 'factp':
    assert N % 3 and N % 5 and N % 7
    n = 0; withbad = 0; by_m = {}
    while time.time() - T0 < SECONDS:
        m = rnd.choice([14, 16, 18]); res = {}; prev = None
        for p, a in F.items():
            order = order_by(prev[0], prev[1], rnd, rnd.choice(['big', 'big', 'small', 'rand'])) if prev else list(range(m))
            t = rnd.random()
            if a >= 2 and t < 0.5:
                r = tree(p, a, m, 1, rnd.random() < 0.5); rp = [None] * m
                for j, x in zip(order, r): rp[j] = x
            elif t < 0.75: rp = single(p, m, order, max(1, p - 7))
            elif t < 0.9:
                k = rnd.choice([1, 2, 2, 3]); rp = lay(p, 1, [compositions(m, k, 1, rnd)], order, rnd)
            else:
                vals = rnd.sample(range(p), rnd.choice([2, 3, 4])); rp = [rnd.choice(vals) for _ in range(m)]
            if a >= 2 and len(set(x % p for x in rp)) == len(rp) and False: pass
            res[p ** a] = rp if max(rp) < p ** a else [x % p ** a for x in rp]
            if a >= 2 and max(res[p ** a]) < p and rnd.random() < 0.5: res[p ** a] = [x + p * rnd.choice([0, 0, 1]) for x in res[p ** a]]
            prev = (res[p ** a], p ** a)
        mods = list(res); B = [crt([res[q][j] for q in mods], mods) for j in range(m)]; n += 1; by_m[m] = by_m.get(m, 0) + 1
        anybad = False
        for d in divisors(N):
            if d == 1: continue
            s = bad_set(B, d, outside_f0=False)
            if len(s):
                anybad = True
                sg = (((s[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).sum(axis=1)
                if (sg != 0).any(): refute('Fact P24: %d elements, a signing outside sum 0 bad at %d' % (m, d), B)
        withbad += anybad
    print('Fact P24, modulus %d, seed %d, %.0f s: %d multisets (by number of elements %s), %d of them with a bad signing at some divisor > 1 (all of sum 0, asserted); refutations: %d' % (N, SEED, time.time() - T0, n, dict(sorted(by_m.items())), withbad, len(fails)))

elif MODE == 't24':
    n = 0; top = {14: 0, 16: 0}; cnt = {14: 0, 16: 0}; withlive = {14: 0, 16: 0}; eq14 = 0; npmax = {14: 0, 16: 0}
    L5 = {14: [[4, 4, 2, 2, 2], [10, 1, 1, 1, 1], [6, 2, 2, 2, 2], [2, 2, 2, 2, 2, 4], [1, 1, 1, 1, 1, 9], [8, 1, 1, 1, 1, 2], [3, 3, 3, 3, 1, 1], [6, 4, 2, 1, 1]],
          16: [[4, 4, 4, 2, 2], [6, 4, 2, 2, 2], [8, 2, 2, 2, 2], [12, 1, 1, 1, 1], [4, 4, 2, 2, 2, 2], [2, 2, 2, 2, 2, 6], [10, 1, 1, 1, 1, 2], [4, 3, 3, 3, 3]]}
    L7 = {14: [[2] * 7, [8] + [1] * 6, [4, 4, 2, 2, 1, 1], [7, 7], [14], [6, 3, 1, 1, 1, 1, 1]], 16: [[4] + [2] * 6, [10] + [1] * 6, [2] * 7 + [2], [8, 8], [16], [3, 3, 3, 3, 2, 1, 1]]}
    a5 = F[5]
    while time.time() - T0 < SECONDS:
        m = rnd.choice([14, 16]); res = {}
        t = rnd.random()
        if t < 0.6:
            g = rnd.choice(L5[m]); sizes = g[:5]; out = g[5:]
            r = []
            digs = rnd.sample(range(5), 5)
            if a5 == 1 and out: continue
            for d, z in zip(digs, sizes): r += [d + 5 * x for x in tree(5, a5, z, 2, False)]
            if out:      # the others: another class modulo 5 is impossible at level 1; lay everything one level up
                base = rnd.randrange(5); r = [base + 5 * (x % 5 ** (a5 - 1)) for x in r]; ob = rnd.choice([b for b in range(5) if b != base])
                for z in out: r += [ob + 5 * x for x in tree(5, a5, z, 2, False)]
        else:
            r = tree(5, a5, m, 1, rnd.random() < 0.7)
        r = [x % 5 ** a5 for x in r]; res[5 ** a5] = r
        for p in (7, 11):
            if p not in F: continue
            order = order_by(r, 5 ** a5, rnd, rnd.choice(['big', 'small', 'rand', 'rand'])); u = rnd.random()
            if p == 7 and u < 0.6:
                g = rnd.choice(L7[m])
                if len(g) <= 7: rp = lay(7, F[7], [g], order, rnd)
                elif F[7] >= 2: rp = lay(7, F[7], [g[:7], g[7:]], order, rnd)
                else: rp = lay(7, 1, [compositions(m, 7, 1, rnd)], order, rnd)
            elif u < 0.8: rp = single(p, m, order, max(1, p - 6))
            else:
                k = rnd.choice([1, 2, 3]); rp = lay(p, 1, [compositions(m, k, 1, rnd)], order, rnd)
            res[p ** F[p]] = [x % p ** F[p] for x in rp]
        mods = list(res); B = [crt([res[q][j] for q in mods], mods) for j in range(m)]; n += 1; cnt[m] += 1
        rs, live = analyse(B, N); l5 = live[5]
        npmax[m] = max(npmax[m], len(union(list(rs.values()))))
        if not l5: continue
        withlive[m] += 1
        S = union([s for d, s in rs.items() if d % 5 == 0 and factor(d)[5] in l5])
        top[m] = max(top[m], len(S))
        if len(S) > (32 if m == 14 else 128): refute('T24 (a): %d elements, %d signings' % (m, len(S)), B)
        if m == 14 and len(S) and (np.isin([0, 2 ** 14 - 1], S)).any():
            eq14 += 1; refute('T24 (a): fourteen equal signs bad at 5^k m with k live', B)
    print('Proposition T24 (a), modulus %d, seed %d, %.0f s: %d multisets (fourteen: %d, sixteen: %d), with a live level of 5: %d and %d; asserted: at most 32, 128 signings outside sum 0 bad at 5^k m with k live, and fourteen equal signs not among them; the largest numbers met: %d, %d; the largest |N\'| met: %d, %d; refutations: %d'
          % (N, SEED, time.time() - T0, n, cnt[14], cnt[16], withlive[14], withlive[16], top[14], top[16], npmax[14], npmax[16], len(fails)))

elif MODE == 'p24':
    assert F.get(5) == 2 and 7 in F
    HEAVY = {(12, 4, 4, 2, 2): (25344, 1152, 28552, 28552), (12, 6, 2, 2, 2): (23760, 1280, 27096, 27096), (14, 4, 2, 2, 2): (24024, 1536, 27808, 27616), (16, 2, 2, 2, 2): (22880, 2048, 27240, 26984)}
    SPLIT = {12: [4, 2, 2, 2, 2], 14: [4, 4, 2, 2, 2], 16: [4, 4, 4, 2, 2]}
    TOP7 = [(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2), (8, 6, 2, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2)]
    THREE = TOP7[:3]
    TARGET = {14: [[2] * 7], 16: [[4] + [2] * 6, [3, 3] + [2] * 5 + [0] * 0], 18: [[4, 4] + [2] * 5, [6] + [2] * 6]}
    n = 0; stat = {}; above = {}; t2A = 0; nthree = 0; nT2 = 0; tplus = {}
    while time.time() - T0 < SECONDS:
        L5 = rnd.choice(list(HEAVY)); p, t, bound, met = HEAVY[L5]
        # elements: class by class of 5; D = the first class, Q = the last class
        digs = rnd.sample(range(5), 5); r25 = []
        for ci, z in enumerate(L5):
            if ci == 0 and rnd.random() < 0.85:
                d2 = rnd.sample(range(5), 5); r25 += [digs[ci] + 5 * d for d, zz in zip(d2, SPLIT[z]) for _ in range(zz)]
            elif rnd.random() < 0.85: r25 += [digs[ci] + 5 * rnd.randrange(5)] * z
            else: r25 += [digs[ci] + 5 * rnd.randrange(5) for _ in range(z)]
        D = list(range(L5[0])); Q = [22, 23]; DQ = D + Q; rest = [j for j in range(24) if j not in DQ]
        L7 = rnd.choice(TOP7) if rnd.random() < 0.9 else tuple(compositions(24, 7, 2, rnd))
        r7 = [None] * 24; d7 = rnd.sample(range(7), 7)
        tg = rnd.choice(TARGET[len(DQ)]) if rnd.random() < 0.85 else compositions(len(DQ), 7, 0, rnd)
        tg = sorted(tg, reverse=True); zs = sorted(L7, reverse=True); perm = list(range(7))
        if rnd.random() < 0.5: rnd.shuffle(perm)
        tg = [tg[i] for i in perm] if len(tg) == 7 else tg
        if len(tg) != 7 or any(a > b for a, b in zip(tg, zs)):
            tg = sorted(tg, reverse=True)
            if len(tg) != 7 or any(a > b for a, b in zip(tg, zs)): continue
        dq = DQ[:]; rnd.shuffle(dq)
        if rnd.random() < 0.5:      # Q together in the first (largest) class of 7
            dq = [j for j in dq if j not in Q] + Q
        rs_ = rest[:]; rnd.shuffle(rs_)
        for c in range(7):
            for _ in range(tg[c]): r7[dq.pop()] = d7[c]
        dq_left = dq
        for c in range(7):
            for _ in range(zs[c] - tg[c]): r7[rs_.pop()] = d7[c]
        assert not dq_left and not rs_ and None not in r7
        res = {25: r25, 7 ** F[7]: [x + (7 * rnd.choice([0, 0, 1]) if F[7] > 1 else 0) for x in r7]}
        if 11 in F:
            u = rnd.random(); order = list(range(24)); rnd.shuffle(order)
            if u < 0.5: res[11] = lay(11, 1, [[4] + [2] * 10], order, rnd)
            elif u < 0.8:
                order = order_by(r7, 7, rnd, 'big'); k = rnd.randint(6, 10); rest_ = 24 - k
                res[11] = lay(11, 1, [[1] * k + compositions(rest_, 11 - k, 2 if rest_ < 3 * (11 - k) else 3, rnd)], order, rnd)
            else: res[11] = [rnd.randrange(11)] * 24
        mods = list(res); B = [crt([res[q][j] for q in mods], mods) for j in range(24)]; n += 1
        rs, live = analyse(B, N)
        assert structure(B, 5, 1) == ((tuple(sorted(L5, reverse=True)),), 0)
        Np = union(list(rs.values())); A = union([s for d, s in rs.items() if d % 5])
        pure = rs[5]; assert len(pure) == p, (L5, len(pure))
        Tp = union([s for d, s in rs.items() if d % 25 == 0 and 2 in live[5]])
        if len(Tp) > t: refute('T+ = %d > t = %d for %s' % (len(Tp), t, L5), B)
        tplus[L5] = max(tplus.get(L5, 0), len(Tp))
        T2 = np.setdiff1d(union([s for d, s in rs.items() if d % 5 == 0 and d % 25 and d > 5]), pure)
        T2A = np.setdiff1d(T2, A)
        other = np.setdiff1d(Np, union([pure, A, Tp, T2]))
        if len(other): refute('a signing of N\' in none of the four sets of Lemma E24 (b)', B)
        l7 = live[7]; s7 = structure(B, 7, l7[0]) if l7 else None
        is_three = bool(s7 and len(s7[0]) == 1 and s7[1] == 0 and s7[0][0] in THREE)
        if len(T2): nT2 += 1
        if is_three:
            nthree += 1
            if len(T2): t2A += 1
            if len(T2A): refute('P24 (i): %d signings of T\'\' outside A(B) under %s at 7' % (len(T2A), s7), B)
        if len(Np) > bound: refute('|N\'| = %d > %d for %s' % (len(Np), bound, L5), B)
        key = (L5, s7[0][0] if s7 and len(s7[0]) == 1 and s7[1] == 0 else 'other')
        v = stat.get(key, (0, 0, 0)); stat[key] = (max(v[0], len(Np)), max(v[1], len(T2A)), v[2] + 1)
        if len(Np) > met:
            above[L5] = above.get(L5, 0) + 1; print('ABOVE the value met:', L5, len(Np), '>', met, 's7 =', s7, 'A =', len(A), 'T2 outside A =', len(T2A), 'B =', sorted(B), flush=True)
    print('Proposition P24, modulus %d, seed %d, %.0f s: %d heavy multisets; %d with a signing of T\'\'; %d with one of the three lists of P24 (i) at 7, of them %d with a signing of T\'\' (each inside A(B): asserted); T+ at most t asserted (largest met %s); |N\'| at most 28552, 27096, 27808, 27240 asserted; multisets above 27616 / 26984 (Step 3): %s; refutations: %d'
          % (N, SEED, time.time() - T0, n, nT2, nthree, t2A, {str(k): v for k, v in tplus.items()}, above, len(fails)))
    for key in sorted(stat, key=str): print('    %s at 5, %s at 7: %d multisets; largest |N\'| %d; largest |T\'\' outside A(B)| %d' % (key[0], key[1], stat[key][2], stat[key][0], stat[key][1]))
print('refutations:', len(fails), fails[:4])
