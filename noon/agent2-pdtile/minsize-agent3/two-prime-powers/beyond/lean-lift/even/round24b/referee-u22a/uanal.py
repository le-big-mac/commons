# Referee u22a: for a multiset A of twenty-two elements on Z_n (n prime to 3): the sets D(eta), M(eta) of every signing of N'(A)
# from my own count (ucount.py), and the clauses of U22's Statements 2, 3 (I), (II), (III), 4 (1) and Tool Y as assertions.
# A failed assertion is RECORDED (list 'fails'), not raised.
import numpy as np
from collections import Counter
import ucount as U

HEAVY6 = {(6, 4, 4, 4, 4): 7692, (6, 6, 4, 4, 2): 7200, (8, 4, 4, 4, 2): 7168, (6, 6, 6, 2, 2): 6750,
          (8, 6, 4, 2, 2): 6720, (8, 8, 2, 2, 2): 6272}
FORMS = {(7,): {14}, (11,): {22}, (7, 11): {4, 18}, (7, 13): {6, 20}, (11, 13): {2}, (7, 17): {10}}


def minimal(D):
    return [d for d in D if not any(e != d and d % e == 0 for e in D)]


def is_pow(d, p):
    while d % p == 0:
        d //= p
    return d == 1


def struct17(A, n):
    """the structures of Statement 2 (P), q = 17: (set of the sixteen, set of the six) or None"""
    lv = U.live_levels(A, n, 17)
    if len(lv) != 1:
        return None
    g = U.level_groups(A, 17, lv[0])
    if len(g) != 1:
        return None
    sub = list(g.values())[0]
    if sorted(len(c) for c in sub.values()) != [1] * 16 + [6]:
        return None
    six = set([c for c in sub.values() if len(c) == 6][0])
    sixteen = set(range(22)) - six
    l7 = U.live_levels(A, n, 7)
    if not l7:
        return None
    g7 = U.level_groups(A, 7, l7[0])
    if len(g7) != 1:
        return None
    sub7 = list(g7.values())[0]
    if sorted(len(c) for c in sub7.values()) != [1] * 6 + [16]:
        return None
    big = set([c for c in sub7.values() if len(c) == 16][0])
    if big != sixteen:
        return None
    return sixteen, six


def analyse(A, n, rng, want_examples=False):
    assert n % 3 != 0 and n % 2 == 1
    res = {'fails': []}
    F = res['fails']
    divs, mask, sig, rej = U.count_all(A, n, rng)
    res['rejected'] = rej
    nd = len(divs)
    live = {p: U.live_levels(A, n, p) for p in U.primes_of(n)}
    first = {p: (live[p][0] if live[p] else None) for p in live}
    inN = (mask != 0) & (sig != 0)
    idxN = np.nonzero(inN)[0]
    res['N'] = 2 * len(idxN)
    key = (mask[idxN] << np.uint64(6)) | ((sig[idxN] + 22) // 2).astype(np.uint64)
    uk, first_idx, inv, cnt = np.unique(key, return_index=True, return_inverse=True, return_counts=True)
    hv = U.heavy_list(A, n)
    res['heavy'] = hv[1] if hv else None
    exc = 0
    a_cnt = 0
    p5 = 0
    p7 = 0
    pure_i = 0
    formcnt = Counter()
    pairkinds = Counter()
    res['examples'] = {}
    maxM = 0
    i5 = hv[0] if hv else None
    six = hv is not None and hv[1] in HEAVY6
    kind17_in_exc = False
    exc_kinds = Counter()
    zsub = {}
    for u in range(len(uk)):
        m = int(uk[u]) >> 6
        s = abs(int(uk[u] & np.uint64(63)) * 2 - 22)
        c2 = 2 * int(cnt[u])
        D = [divs[t] for t in range(nd) if (m >> t) & 1]
        M = minimal(D)
        maxM = max(maxM, len(M))
        D15 = [d for d in D if d % 5 != 0]
        g = None
        gp = None
        if D15:
            a_cnt += c2
            g = min(D15)
            if any(d % g for d in D15):
                F.append(('S2L no least divisor prime to 15', D15, s))
            gp = tuple(U.primes_of(g))
            if gp not in FORMS or s not in FORMS[gp]:
                F.append(('S2L form/sum', g, s))
            for p in gp:
                if U.vp(g, p) != first.get(p):
                    F.append(('S2L exponent not the first live level', g, p, live.get(p)))
            formcnt[(gp, s)] += c2
            members = idxN[inv == u]
            # structure clauses of (P)
            if gp == (7, 17):
                st = struct17(A, n)
                if st is None:
                    F.append(('S2P q=17 structure', g, s))
                else:
                    for ix in members:
                        e = U.signs_of(ix)
                        if len(set(e[i] for i in st[0])) != 1 or len(set(e[i] for i in st[1])) != 1 or e[min(st[0])] == e[min(st[1])]:
                            F.append(('S2P q=17 signs', g, s))
            if gp == (11,):
                a = first[11]
                gr = U.level_groups(A, 11, a)
                sizes = sorted(tuple(sorted(len(c) for c in sub.values())) for sub in gr.values())
                if sizes not in ([tuple([2] * 11)], [tuple([1] * 11), tuple([1] * 11)]):
                    F.append(('S2P q=11 alone: structure', sizes))
            if gp == (7, 11):
                a = first[11]
                gr = U.level_groups(A, 11, a)
                full = [sub for sub in gr.values() if len(sub) == 11]
                if len(full) != 1 or not any(len(c) == 1 for c in full[0].values()):
                    F.append(('S2P q=11 with 7: not one full group with a single element',))
            if gp == (11, 13):
                c13 = first[13]
                gr = U.level_groups(A, 13, c13)
                ok = len(gr) == 1 and sorted(len(c) for c in list(gr.values())[0].values()) == [1] * 12 + [10]
                if ok:
                    ten = set([c for c in list(gr.values())[0].values() if len(c) == 10][0])
                    g11 = U.level_groups(A, 11, first[11])
                    ok = len(g11) == 1 and sorted(len(c) for c in list(g11.values())[0].values()) == [1] * 10 + [12]
                    if ok:
                        tw = set([c for c in list(g11.values())[0].values() if len(c) == 12][0])
                        ok = tw == set(range(22)) - ten
                        for ix in members:
                            e = U.signs_of(ix)
                            if len(set(e[i] for i in ten)) != 1 or len(set(e[i] for i in tw)) != 1:
                                ok = False
                if not ok:
                    F.append(('S2P q=13 with 11: structure of (A13)',))
            if gp == (7, 13) and s == 20:
                c13 = first[13]
                gr = U.level_groups(A, 13, c13)
                full = [sub for sub in gr.values() if len(sub) == 13]
                if len(full) != 1:
                    F.append(('S2C: not one full group of 13',))
                else:
                    fs = tuple(sorted((len(c) for c in full[0].values()), reverse=True))
                    outs = tuple(sorted((len(c) for sub in gr.values() if len(sub) != 13 for c in sub.values()), reverse=True))
                    allowed = {((8, 3) + (1,) * 11, ()), ((3,) + (1,) * 12, (7,)), ((10,) + (1,) * 12, ()),
                               ((8,) + (1,) * 12, (2,)), ((1,) * 13, (7, 2)), ((1,) * 13, (9,))}
                    if (fs, outs) not in allowed:
                        F.append(('S2C structure of level c not in the list of six', fs, outs))
                    for ix in members:
                        e = U.signs_of(ix)
                        tot = sum(e)
                        zz = [i for i in range(22) if e[i] * tot < 0]
                        assert len(zz) == 1
                        z = zz[0]
                        cls = [tuple(c) for sub in gr.values() for c in sub.values() if z in c][0]
                        zsub.setdefault('v', set()).add(cls)
                        zsub.setdefault('n', Counter())[len(cls)] += 1
        pw5 = [d for d in D if is_pow(d, 5)]
        if any(is_pow(d, 7) for d in D):
            p7 += c2
        inLp = any(U.vp(d, 7) >= 1 and first.get(7) is not None and U.vp(d, 7) > first[7] and U.vp(d, 7) in live[7] for d in D)
        if pw5:
            p5 += c2
            k5 = min(pw5)
            if s not in (10, 20):
                F.append(('S3I sum', s))
            if k5 not in M or not set(M) <= {k5, g}:
                F.append(('S3I M not inside {5^k, g}', M, s))
            if (len(M) == 2) != bool(D15):
                F.append(('S3I |M| = 2 exactly if', M, D15))
            if D15 and (gp, s) not in (((7, 17), 10), ((7, 13), 20)):
                F.append(('S3I second kind', gp, s))
            if D15:
                formcnt['S3I two'] += c2
        if len(M) >= 2:
            exc += c2
            kind = (tuple(sorted(tuple(U.primes_of(d)) for d in M)), s)
            pairkinds[kind] += c2
            exc_kinds[(tuple(sorted(M)), s)] += c2
            if kind not in res['examples']:
                res['examples'][kind] = sorted(M)
            if not (any(max(U.primes_of(d)) >= 11 for d in M) or inLp):
                F.append(('S3II', M, s))
            if gp == (7, 17) and pw5:
                kind17_in_exc = True
        if six:
            q = 5 ** i5
            if any(d % q == 0 for d in D) and q not in D:
                F.append(('S3IIIa', D))
            if not set(M) <= {q, g}:
                F.append(('S3IIIb', M))
            if (len(M) >= 2) != (q in D and bool(D15)):
                F.append(('S3IIIc', M, D))
            if q in D:
                pure_i += c2
    res.update(Exc=exc, AA=a_cnt, P5=p5, P7=p7, maxM=maxM, pairkinds=pairkinds, formcnt=formcnt, exc_kinds=exc_kinds)
    # (C)
    if formcnt[((7, 17), 10)] > 2:
        F.append(('S2C 17', formcnt[((7, 17), 10)]))
    if formcnt[((11, 13), 2)] > 2:
        F.append(('S2C 13.11', formcnt[((11, 13), 2)]))
    if formcnt[((11,), 22)] > 2:
        F.append(('S2C 11', formcnt[((11,), 22)]))
    if formcnt[((7, 13), 20)] > 8:
        F.append(('S2C 8', formcnt[((7, 13), 20)]))
    if len(zsub.get('v', ())) > 1:
        F.append(('S2C the places z are not in one subclass', zsub['v']))
    res['z20'] = formcnt[((7, 13), 20)]
    res['zsizes'] = dict(zsub.get('n', {}))
    if formcnt['S3I two'] > 10:
        F.append(('S3I more than 10', formcnt['S3I two']))
    if exc > 560:
        F.append(('S3II 560', exc))
    if six:
        ps = HEAVY6[hv[1]]
        if pure_i != ps:
            F.append(('p(s)', pure_i, ps))
        if res['N'] + exc != ps + a_cnt:
            F.append(('S4(1) identity', res['N'], exc, ps, a_cnt))
        if a_cnt > 514:
            F.append(('514', a_cnt))
        st = struct17(A, n)
        placed = False
        if st is not None:
            placed = all(len(set(c) & st[1]) == (len(c) - 2) // 2 for c in hv[2])
        res['placed17'] = placed
        if hv[1] != (6, 4, 4, 4, 4):
            if exc not in (0, 2) or (exc == 2 and not kind17_in_exc):
                F.append(('S3IIIc five lists: Exc', exc))
            if (exc > 0) != placed:
                F.append(('S3IIIc exactly if', exc, placed))
        else:
            if exc > 10:
                F.append(('S3IIIc 10', exc))
            if placed != kind17_in_exc:
                F.append(('S3IIIc (6,4,4,4,4): kind 17 in Exc exactly if placed', placed, kind17_in_exc))
        if exc > 0 and a_cnt > 350:
            F.append(('S3IIId 350', a_cnt))
        if kind17_in_exc and (p7 > 0 or a_cnt > 94):
            F.append(('S3IIId 94', p7, a_cnt))
        if exc > 0 and res['N'] + exc > ps + 350:
            F.append(('S4(1) p(s)+350',))
    # Tool Y, over ALL signings (sum 0 included: bad at t = 1 means sum 0)
    allidx = np.nonzero(mask != 0)[0]
    k2 = (mask[allidx] << np.uint64(1)) | (sig[allidx] == 0).astype(np.uint64)
    ypairs = 0
    for kk in np.unique(k2):
        m = int(kk) >> 1
        z0 = int(kk) & 1
        D = [divs[t] for t in range(nd) if (m >> t) & 1]
        Ds = set(D)
        for x in range(len(D)):
            for y in range(x + 1, len(D)):
                d1, d2 = D[x], D[y]
                t = np.gcd(d1, d2)
                r1, r2 = d1 // t, d2 // t
                if r1 == 1 or r2 == 1:
                    # (Y2): p^i t' and p^i' t' with i < i'
                    big, small = (d2, d1) if r1 == 1 else (d1, d2)
                    r = big // small
                    pr = U.primes_of(r)
                    if len(pr) == 1 and small % pr[0] == 0:
                        p = pr[0]
                        tt = small // p ** U.vp(small, p)
                        ypairs += 1
                        if not (tt in Ds or (tt == 1 and z0)):
                            F.append(('Y2', d1, d2, tt))
                    continue
                p1, p2 = U.primes_of(r1), U.primes_of(r2)
                if len(p1) == 1 and len(p2) == 1 and p1[0] != p2[0] and t % p1[0] and t % p2[0]:
                    ypairs += 1
                    if not (t in Ds or (t == 1 and z0)):
                        F.append(('Y', d1, d2, int(t)))
    res['ypairs'] = ypairs
    return res
