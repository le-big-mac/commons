# Referee z20a: Propositions 3, 4, 5 and Lemma D at the split level, on multisets of twenty elements under (H) with i = 1
# (so C = D u D' u F u F' with sizes (6,6,4,4) modulo 5), three classes modulo 3, modulus 3 * 5^a * Q (one 3: every witness is (1, e)).
# Everything is formed from the definitions by zdef.py / parts.py (Y = S' n Z_II; kind E by testing eta_st itself at the divisors prime to 15).
# ASSERTED for every multiset: see the lines marked ASSERT.   usage: split20.py SEED SECONDS
import sys, time, random
import numpy as np
import zdef, parts
from gen import crt
from ii_mine import E as Ek, bound, SIG, EPS, ROWS

seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); rng = np.random.default_rng(seed)
II = {k: bound(k) for k in ROWS}
MODS = [(2, ()), (3, ()), (2, (7,)), (2, (7,)), (2, (11,)), (2, (13,)), (3, (7,)), (2, (7, 11)), (2, (7, 13)), (1, (7,)), (1, (7, 11)), (1, (7, 13)), (2, (49,))]


def build():
    k = rnd.choice(ROWS + [(8, 6, 6), (16, 2, 2), (16, 2, 2)])
    a, qs = rnd.choice(MODS)
    cl3 = []
    perm = rnd.sample(range(3), 3)
    for t, s in enumerate(k):
        cl3 += [t] * s                      # class index t has k[t] elements
    # labels at 5: 0 = D, 1 = D', 2 = F, 3 = F'
    style = rnd.choice(['P4', 'P4', 'P4', 'P4x', 'random'])
    lab = [None] * 20
    if style == 'random':
        l = [0] * 6 + [1] * 6 + [2] * 4 + [3] * 4; rnd.shuffle(l); lab = l
    else:
        big = [t for t in range(3) if k[t] >= 8]
        K3 = rnd.choice(big)
        pos = {t: [x for x in range(20) if cl3[x] == t] for t in range(3)}
        free = {t: list(pos[t]) for t in range(3)}
        for L in (0, 1):
            for _ in range(4):
                lab[free[K3].pop()] = L
            for t in range(3):
                if t != K3:
                    lab[free[t].pop()] = L
        rest = [x for t in range(3) for x in free[t]]
        if rnd.random() < 0.3:
            rnd.shuffle(rest)
        for j, x in enumerate(rest):
            lab[x] = 2 + (j // 4)
        if style == 'P4x':
            for _ in range(rnd.choice([1, 1, 2])):
                x, y = rnd.sample(range(20), 2); lab[x], lab[y] = lab[y], lab[x]
    cls5 = rnd.sample(range(5), 4)
    r5 = [0] * 20
    top = 5 ** (a - 1)
    for L in range(4):
        X = [x for x in range(20) if lab[x] == L]
        if L < 2 and a >= 2:
            kk = rnd.randrange(2, a + 1)
            pre = rnd.randrange(5 ** (kk - 2))
            sub = rnd.sample(range(5), 5)
            K3s = max(range(3), key=lambda t: sum(1 for x in X if cl3[x] == t))
            ins = [x for x in X if cl3[x] == K3s][:4]; outs = [x for x in X if x not in ins]
            hs = {}
            for j, x in enumerate(ins):
                hs[x] = pre + 5 ** (kk - 2) * sub[j] + 5 ** (kk - 1) * rnd.randrange(5 ** (a - kk))
            for x in outs:
                hs[x] = pre + 5 ** (kk - 2) * sub[min(len(ins), 4)] + 5 ** (kk - 1) * rnd.randrange(5 ** (a - kk))
            if rnd.random() < 0.25:
                x = rnd.choice(X); hs[x] = rnd.randrange(top)
        else:
            pat = rnd.choice(['same', 'same', 'pairs', 'by3', 'random'])
            if pat == 'same':
                h = rnd.randrange(top); hs = {x: h for x in X}
            elif pat == 'random':
                hs = {x: rnd.randrange(top) for x in X}
            elif pat == 'by3':
                hh = [rnd.randrange(top) for _ in range(3)]; hs = {x: hh[cl3[x]] for x in X}
            else:
                hs = {}
                Y = list(X); rnd.shuffle(Y)
                for j in range(0, len(Y), 2):
                    h = rnd.randrange(top)
                    for x in Y[j:j + 2]:
                        hs[x] = h
        for x in X:
            r5[x] = cls5[L] + 5 * hs[x]
    res = [[perm[cl3[x]], r5[x]] for x in range(20)]; ms = [3, 5 ** a]
    for q in qs:
        pat = rnd.choice(['zero', 'E', 'E', 'E', 'pairs', 'random']) if q in (7, 49) else rnd.choice(['zero', 'pairs', 'big', 'random', 'single'])
        v = [0] * 20
        if pat == 'random':
            v = [rnd.randrange(q) for _ in range(20)]
        elif pat == 'pairs':
            order = list(range(20)); rnd.shuffle(order)
            for j in range(0, 20, 2):
                h = rnd.randrange(q); v[order[j]] = h; v[order[j + 1]] = h
        elif pat == 'big':
            order = list(range(20)); rnd.shuffle(order); bigsz = rnd.choice([6, 8])
            for j, x in enumerate(order):
                v[x] = 0 if j < bigsz else 1 + (j - bigsz) % (q - 1)
        elif pat == 'single':
            order = list(range(20)); rnd.shuffle(order)
            for j, x in enumerate(order):
                v[x] = j % q
        elif pat == 'E':
            # a union of two classes of 14, 16 or 18 elements as one full group at 7 of even sizes; the third class copies or is laid in pairs
            prs = [(s, t) for s in range(3) for t in range(s + 1, 3) if k[s] + k[t] >= 14]
            if prs:
                s, t = rnd.choice(prs); r = 3 - s - t
                Us = [x for x in range(20) if cl3[x] in (s, t)]; rnd.shuffle(Us)
                nU = len(Us)
                sizes = {14: [[2] * 7], 16: [[4] + [2] * 6], 18: [[4, 4] + [2] * 5, [6] + [2] * 6]}[nU]
                sz = rnd.choice(sizes); rs = rnd.sample(range(7), 7); j = 0
                if rnd.random() < 0.6:   # each class of C in pairs: sort so that pairs stay inside a class
                    Us.sort(key=lambda x: cl3[x])
                for c7, cnt in zip(rs, sz):
                    for x in Us[j:j + cnt]:
                        v[x] = c7 + 7 * rnd.randrange(q // 7) if q == 49 and rnd.random() < 0.5 else c7
                    j += cnt
                R = [x for x in range(20) if cl3[x] == r]
                T = [x for x in range(20) if cl3[x] == t]; S = [x for x in range(20) if cl3[x] == s]
                mode = rnd.choice(['copy', 'copy', 'pairs', 'random'])
                src = T if len(T) == len(R) else (S if len(S) == len(R) else None)
                if mode == 'copy' and src is not None:
                    for x, y in zip(R, src):
                        v[x] = v[y]
                elif mode == 'random':
                    for x in R:
                        v[x] = rnd.randrange(q)
                else:
                    for j in range(0, len(R), 2):
                        h = rnd.randrange(q)
                        for x in R[j:j + 2]:
                            v[x] = h
        for x in range(20):
            res[x].append(v[x])
        ms.append(q)
    C = [crt(r, ms) for r in res]
    n = 1
    for x in ms:
        n *= x
    return k, C, n, a, lab


def mF(parts_sizes):
    s = sorted(parts_sizes, reverse=True)
    return 6 if s == [4, 0, 0] else 4 if s == [2, 2, 0] else 0


t0 = time.time(); stats = {}; nm = 0
sumstat = {}
while time.time() - t0 < secs:
    k, C, n, a, lab = build()
    P = zdef.zparts(C, n, rng)
    res = parts.parts3(C, n, P)
    nm += 1
    assert res['sizes'] == k and res['j1'] == 1
    K = res['K']; aS = res['a']
    assert int(res['E'].sum()) == Ek(k) and res['E_in_Z'] == Ek(k)                                   # ASSERT |E(C)|, E inside Z
    assert int(P['Z'].sum()) == Ek(k) + int(res['Y'].sum())                                          # ASSERT Z = E u Y (no witness above the split level here)
    st = stats.setdefault(k, dict(n=0, w5=0, wE=0, max5=0, maxE=0, maxY=0, both=0))
    st['n'] += 1
    Y5, YE = res['Y5'], res['YE']
    etaE = {}
    for c, sums, kinds in res['info']:
        for (s, t), kE in kinds.items():
            nU = k[s] + k[t]; d = sums[s] - sums[t]
            if kE:
                assert nU >= 14 and d in SIG[nU], (C, n, c, sums)                                    # ASSERT Proposition 3, kind E
                sumstat[(nU, abs(d), n)] = sumstat.get((nU, abs(d), n), 0) + 1
                sg = zdef.signs_of([c], 20)[0]
                etaE.setdefault((s, t), set()).add(tuple([int(sg[x]) for x in K[s]] + [-int(sg[x]) for x in K[t]]))
            else:
                assert d in (10, -10), (C, n, c, sums)                                               # ASSERT Proposition 3, the other kind
    for (s, t), S in etaE.items():
        assert len(S) <= EPS[k[s] + k[t]], (C, n)                                                    # ASSERT at most epsilon signings of the kind E of a union
    assert len(YE) <= II[k], (C, n, len(YE))                                                         # ASSERT Proposition 5
    if k == (16, 2, 2):
        assert len(YE) <= 32, (C, n, len(YE))                                                        # ASSERT Lemma D's number
        imgs = set()
        for c in YE:
            sg = zdef.signs_of([c], 20)[0]
            imgs.add(tuple(int(sg[x]) for x in K[0]) + tuple(-int(sg[x]) for x in K[1]))
        assert len(imgs) == len(YE), (C, n)                                                          # ASSERT Lemma D: c -> eta one-to-one on Y_E
    if k == (8, 6, 6):
        for c in YE:
            sg = zdef.signs_of([c], 20)[0]
            assert len(set(int(sg[x]) for x in K[0])) == 1 and all(int(sg[x]) == -int(sg[K[0][0]]) for x in K[1] + K[2]), (C, n)   # ASSERT the two signings
    if Y5:
        D = [x for x in range(20) if lab[x] == 0]; D2 = [x for x in range(20) if lab[x] == 1]
        F = [x for x in range(20) if lab[x] == 2]; F2 = [x for x in range(20) if lab[x] == 3]
        cnt = lambda X, t: sum(1 for x in X if x in K[t])
        K3 = [t for t in range(3) if cnt(D, t) == 4]
        assert len(K3) == 1 and cnt(D2, K3[0]) == 4, (C, n)                                          # ASSERT the shares (1,1,4), one class for both
        K3 = K3[0]
        assert sorted(cnt(D, t) for t in range(3)) == [1, 1, 4] and sorted(cnt(D2, t) for t in range(3)) == [1, 1, 4], (C, n)
        ks = []
        for kk in range(2, a + 1):
            ok = True
            for X in (D, D2):
                if len(set(C[x] % 5 ** (kk - 1) for x in X)) != 1:
                    ok = False; continue
                cl = {}
                for x in X:
                    cl.setdefault(C[x] % 5 ** kk, []).append(x)
                if sorted(len(v) for v in cl.values()) != [1, 1, 1, 1, 2]:
                    ok = False; continue
                singles = [v[0] for v in cl.values() if len(v) == 1]
                if any(x not in K[K3] for x in singles):
                    ok = False
            if ok:
                ks.append(kk)
        assert len(ks) == 1, (C, n, ks)                                                              # ASSERT one level k, (2,1,1,1,1), single elements in K_3
        for c in Y5:
            sg = zdef.signs_of([c], 20)[0]
            sums = [int(aS[t][c]) for t in range(3)]
            o = [t for t in range(3) if t != K3]
            assert sums[o[0]] == sums[o[1]] and abs(sums[o[0]] - sums[K3]) == 10, (C, n, sums)       # ASSERT exactly two equal sums, a_1 = a_2 = a_3 + 10w
            w = (sums[o[0]] - sums[K3]) // 10
            for x in D + D2:
                assert int(sg[x]) == (-w if x in K[K3] else w), (C, n)                               # ASSERT the signs on D u D'
            for X in (F, F2):
                ps = [sum(int(sg[x]) for x in X if x in K[t]) for t in range(3)]
                assert ps[0] == ps[1] == ps[2], (C, n)                                               # ASSERT equal sums of the three parts of F, F'
        m1 = mF([cnt(F, t) for t in range(3)]); m2 = mF([cnt(F2, t) for t in range(3)])
        assert len(Y5) <= 2 * m1 * m2, (C, n, len(Y5), m1, m2)                                       # ASSERT |Y_5| <= 2 m(F) m(F')
    st['w5'] += 1 if Y5 else 0; st['wE'] += 1 if YE else 0; st['both'] += 1 if (Y5 and YE) else 0
    st['max5'] = max(st['max5'], len(Y5)); st['maxE'] = max(st['maxE'], len(YE)); st['maxY'] = max(st['maxY'], len(Y5) + len(YE))
print("seed %d, %d s, %d multisets; all assertions held" % (seed, time.time() - t0, nm))
for k in ROWS:
    if k in stats:
        s = stats[k]
        print("row %s: multisets %d, with kind 5: %d, with kind E: %d, with both: %d; largest |Y_5| %d (72), largest |Y_E| %d (%d), largest |Y| %d" % (
            k, s['n'], s['w5'], s['wE'], s['both'], s['max5'], s['maxE'], II[k] if k != (16, 2, 2) else 32, s['maxY']))

print('signings eta_st of the kind E met in Y, by (elements of the union, size of the sum, modulus): %s' % sorted(sumstat.items()))
