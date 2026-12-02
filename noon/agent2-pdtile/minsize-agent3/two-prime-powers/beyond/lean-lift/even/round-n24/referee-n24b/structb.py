# Referee n24b: Lemma E24 with R = 2, 4, 6, Lemma O24 and the other structures at 5, and multisets built so that
# signings of the kind T'' exist; every count from the definition (cntb.py); the text's clauses ASSERTED.
import random, sys
from math import comb
import numpy as np
import cntb, buildb

def Z(r):
    return comb(r, r // 2)

NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
def tool1(g):
    m = min(g); tot = 0
    for s in range(-m, m + 1):
        if (s - g[0]) % 2 or s == 0:
            continue
        w = 1
        for r in g:
            w *= comb(r, (r + s) // 2)
        tot += w
    return tot
def t_of(s, R):
    a = b = 1
    for r in s:
        a *= Z(r) + NP[r]; b *= Z(r)
    return (a - b) * Z(R)
def t2_of(s, R):
    s = sorted(s, reverse=True); tot = s[0] + s[-1]; mid = s[1:-1]
    if tot <= 12:
        return 0
    if tot == 14:
        w = 2
        for r in mid:
            w *= comb(r, r // 2 + 1)
        return w * Z(R)
    w = 10 if tot == 16 else 40
    for r in mid:
        w *= Z(r)
    return w * Z(R)

def even_lists(total, k):
    out = []
    def rec(n, k, hi, cur):
        if k == 0:
            if n == 0:
                out.append(tuple(cur))
            return
        for a in range(min(hi, n - 2 * (k - 1)), 1, -2):
            rec(n - a, k - 1, a, cur + [a])
    rec(total, k, total, [])
    return out

def digits3(first, second_split, third_split, rng, levels):
    """residues modulo 5^levels: first digits given per element; second_split: dict first digit -> sizes (how the
    class splits at the second digit); third_split: sizes for the largest subclass of the group with first digit 0
    (or None); every class not named stays whole"""
    n = len(first)
    d2 = [0] * n
    d3 = [0] * n
    for f in set(first):
        idx = [j for j in range(n) if first[j] == f]
        if f in second_split:
            sz = second_split[f]
            assert sum(sz) == len(idx)
            digs = rng.sample(range(5), len(sz))
            rng.shuffle(idx)
            pos = 0
            for dg, s in zip(digs, sz):
                sub = idx[pos:pos + s]; pos += s
                for j in sub:
                    d2[j] = dg
                if f == 0 and third_split and s == max(sz) and levels == 3:
                    # split this subclass once (the first largest only)
                    if all(d3[j] == 0 for j in sub) and third_split.get('done') is None:
                        t3 = third_split['sizes']
                        assert sum(t3) == s
                        dg3 = rng.sample(range(5), len(t3))
                        q = 0
                        for e3, s3 in zip(dg3, t3):
                            for j in sub[q:q + s3]:
                                d3[j] = e3
                            q += s3
                        third_split['done'] = True
                        continue
                c3 = rng.randrange(5)
                for j in sub:
                    d3[j] = c3
        else:
            c2 = rng.randrange(5); c3 = rng.randrange(5)
            for j in idx:
                d2[j] = c2; d3[j] = c3
    if levels == 2:
        return [first[j] + 5 * d2[j] for j in range(n)]
    return [first[j] + 5 * d2[j] + 25 * d3[j] for j in range(n)]

def others_first(R, rng):
    # R others in other classes modulo 5 (first digits 1..), each of even size
    ways = {2: [(2,)], 4: [(4,), (2, 2)], 6: [(6,), (4, 2), (2, 2, 2)]}[R]
    w = rng.choice(ways)
    out = []
    for k, s in enumerate(w):
        out += [k + 1] * s
    return out

if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    which = sys.argv[2] if len(sys.argv) > 2 else 'all'
    rng = random.Random(seed)
    if which in ('all', 'E'):
        # ---- Lemma E24, R = 2, 4, 6, at the second level of 5
        nE = 0; worst = {}
        for R in (2, 4, 6):
            for g in even_lists(24 - R, 5):
                for rep in range(3):
                    levels = 3 if (g[0] >= 10 and rep < 2) else 2
                    first = [0] * (24 - R) + others_first(R, rng)
                    third = {'sizes': buildb.SPLIT[g[0]]} if g[0] >= 10 else None
                    r5 = digits3(first, {0: g}, third, rng, levels)
                    if rep == 2 and R <= 4:
                        r7 = [rng.randrange(3) for _ in range(24)]; r11 = [rng.randrange(2) for _ in range(24)]
                    else:
                        r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
                    B, n = buildb.combine([r5, r7, r11], [5 ** levels, 7, 11])
                    r = buildb.parts(B, n, 2)
                    p, t, t2 = tool1(g) * Z(R), t_of(g, R), t2_of(g, R)
                    assert r['p'] <= p, (g, R, r)
                    assert r['hi_all'] <= t, (g, R, r)
                    assert r['t2'] <= t2, (g, R, r)
                    assert r['left'] == 0, (g, R, r)
                    assert r['Nprime'] <= p + t + t2 + 2056, (g, R, r)
                    assert r['a'] <= 2056
                    nE += 1
                    key = (g, R)
                    if key not in worst or r['Nprime'] > worst[key][0]:
                        worst[key] = (r['Nprime'], r['p'], r['hi_all'], r['t2'], r['a'], p, t, t2, levels)
        print('Lemma E24 with R = 2, 4, 6:', nE, 'multisets over', len(worst), 'structures on Z_1925 and Z_9625; asserted for each: bad at 5^2 outside sum 0 at most p; '
              'bad at a divisor with 125 at most t; T″ at most t″; nothing of N′ outside the four sets; N′ at most p + t + t″ + 2056: no assertion failed')
        for key in sorted(worst, key=lambda k: -worst[k][0])[:10]:
            v = worst[key]
            print('   ', buildb.fmt(key[0]), '; R =', key[1], ': largest N′', v[0], '= p', v[1], '+ higher', v[2], '+ T″', v[3], '+ a', v[4], '| bounds p', v[5], 't', v[6], 't″', v[7], '| levels of 5 in the modulus', v[8])
        assert max(v[0] for v in worst.values()) == 17440
    if which in ('all', 'O'):
        # ---- two full groups of odd sizes at the second level of 5 (the brief's lead), all of B
        from itertools import product
        oddstructs = [((1,1,1,1,1), (15,1,1,1,1)), ((1,1,1,1,1), (13,3,1,1,1)), ((3,1,1,1,1), (13,1,1,1,1)), ((1,1,1,1,1), (11,5,1,1,1)),
                      ((5,1,1,1,1), (11,1,1,1,1)), ((1,1,1,1,1), (9,7,1,1,1)), ((7,1,1,1,1), (9,1,1,1,1)), ((3,3,1,1,1), (11,1,1,1,1)),
                      ((5,5,5,3,1), (1,1,1,1,1)), ((3,3,3,1,1), (5,3,3,1,1))]
        for gs in oddstructs:
            vals = []
            for rep in range(4):
                first = [0] * sum(gs[0]) + [1] * sum(gs[1])
                r5 = digits3(first, {0: gs[0], 1: gs[1]}, None, rng, 2)
                if rep < 2:
                    r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
                elif rep == 2:
                    r7 = [rng.randrange(2) for _ in range(24)]; r11 = [rng.randrange(2) for _ in range(24)]
                else:
                    # the class of the largest size with one single element laid as (4,2^6) at 7 where it has sixteen
                    r7 = [rng.randrange(7) for _ in range(24)]; r11 = buildb.classes(buildb.R11, 11, rng)
                B, n = buildb.combine([r5, r7, r11], [25, 7, 11])
                r = buildb.parts(B, n, 2)
                g1, g2 = gs
                # Tool 1 for two full groups of odd sizes: common sums s1, s2 odd with s1 + s2 != 0
                tot = 0
                for s1 in range(-min(g1), min(g1) + 1, 2):
                    for s2 in range(-min(g2), min(g2) + 1, 2):
                        if s1 + s2:
                            w = 1
                            for x in g1:
                                w *= comb(x, (x + s1) // 2)
                            for x in g2:
                                w *= comb(x, (x + s2) // 2)
                            tot += w
                assert r['p'] <= tot, (gs, r, tot)
                assert r['hi_all'] == 0 and r['left'] == 0
                assert r['Nprime'] <= 24868
                if gs == oddstructs[0]:
                    assert r['Nprime'] <= 14946 and r['t2_new'] <= 20, r
                vals.append((r['Nprime'], r['p'], r['a'], r['t2_new']))
            print('two full groups', buildb.fmt(gs[0]), 'and', buildb.fmt(gs[1]), 'at the second level of 5, Tool 1:', tot, '; four multisets (N′, bad at 25, prime to 5, other):', vals)
        print('odd structures: asserted for each: bad at 25 outside sum 0 at most Tool 1\'s number; N′ at most 24868 (14946 for (1^5) with (15,1^4)): no assertion failed')
    if which in ('all', 'T'):
        # ---- multisets built so that signings of the kind T'' exist (cofactor 7): heavy lists with a class of twelve,
        # fourteen, sixteen.  D = the largest class, Q = one class of two.  Modulo 7: Q in the class 0.
        CL = {(12,4,4,2,2): 28584, (12,6,2,2,2): 27126, (14,4,2,2,2): 27952, (16,2,2,2,2): 27432}
        MET = {(12,4,4,2,2): 28552, (12,6,2,2,2): 27096, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984}
        for lst in CL:
            best = None; nT = 0; ntr = 0
            for rep in range(400):
                # classes of 5 in a fixed order: D first, then the middle classes, Q last
                first = []
                for k, s in enumerate(lst):
                    first += [k] * s
                sp = {0: buildb.SPLIT[lst[0]]}
                r25 = buildb.second_digits(first, sp, rng)
                D = [j for j in range(24) if first[j] == 0]
                Q = [j for j in range(24) if first[j] == 4]
                r7 = [0] * 24
                # D with Q: two in each class modulo 7 (twelve), or (4,2^6) (fourteen), or (4,4,2^5) (sixteen); Q in class 0
                if lst[0] == 12:
                    cls = [1,1,2,2,3,3,4,4,5,5,6,6]
                elif lst[0] == 14:
                    cls = [0,0,1,1,2,2,3,3,4,4,5,5,6,6]
                else:
                    cls = rng.choice([[0,0,1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1,2,2,3,3,4,4,5,5,6,6,1,1]])
                rng.shuffle(cls)
                for j, c in zip(D, cls):
                    r7[j] = c
                # the other classes: as many elements in the class 0 as Q has, the rest in pairs in random classes
                for k in (1, 2, 3):
                    idx = [j for j in range(24) if first[j] == k]
                    mode = rng.random()
                    if mode < 0.7:
                        r7[idx[0]] = 0; r7[idx[1]] = 0
                        rest = idx[2:]
                    else:
                        rest = idx
                    for a in range(0, len(rest), 2):
                        c = rng.randrange(7)
                        r7[rest[a]] = c; r7[rest[a + 1]] = c
                r11 = buildb.classes(buildb.R11, 11, rng) if rng.random() < 0.7 else [rng.randrange(2) for _ in range(24)]
                B, n = buildb.combine([r25, r7, r11], [25, 7, 11])
                r = buildb.parts(B, n, 1)
                ntr += 1
                assert r['Nprime'] <= CL[lst], (lst, B, r)
                if r['t2'] > 0:
                    nT += 1
                cand = (r['Nprime'], r['t2'], r['t2_new'], r['a'], r['hi'], buildb.fmt(tuple(sorted([r7.count(c) for c in range(7)], reverse=True))))
                if best is None or cand[0] > best[0]:
                    best = cand
                if r['t2_new'] > 0:
                    bn = getattr(sys.modules[__name__], 'bn_' + str(lst[0]) + str(lst[1]), None)
                    if bn is None or cand[0] > bn[0]:
                        setattr(sys.modules[__name__], 'bn_' + str(lst[0]) + str(lst[1]), cand)
            bn = getattr(sys.modules[__name__], 'bn_' + str(lst[0]) + str(lst[1]), None)
            print('heavy', buildb.fmt(lst), ':', ntr, 'multisets laid for T″ at 7;', nT, 'of them with a signing bad at 5e″ and not at 5; largest N′', best[0],
                  '(T″', best[1], ', of them in no other set', best[2], ', a', best[3], ', higher', best[4], ', sizes at 7', best[5], ');',
                  'largest N′ among those with a T″-signing in no other set:', bn, '; the text\'s bound', CL[lst], ', met by the text', MET[lst])
            assert best[0] <= MET[lst], (lst, best)
        print('T″-builds: asserted for each multiset: N′ at most the text\'s bound, and (my claim) at most the value that the text met: no assertion failed')
