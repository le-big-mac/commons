# Referee z20a, second look: Proposition 5+ (the form of Y_E for the first split (8,6,6)) against exact counts, by my own counter (zdef.py, parts.py).
# C: twenty elements, three classes at its split level of sizes (8,6,6) (split level 1, or 2 on a modulus with 9), modulus 3^j * 5^b * 7^a * Q.
# mode "H":   (H) holds with i = 1 (sizes (6,6,4,4) modulo 5).  ASSERTED for every multiset:
#     Y_E(C) is not empty  <=>  FORM(l) holds for some l (FORM formed from its definition);  that l is unique and level l of 7 is live for C;
#     then Y_E(C) = {c_0, -c_0}, and c_0 is bad at 3^(j_1) 7^l and at no 7^m, 0 <= m <= l (the witness);
#     FORM(l) => shape (A) with one of the four lists of sizes, or shape (B), every clause; K_6 and K_6' have the same residues modulo 7^l.
# mode "noH": (H) fails (the classes modulo 5 drawn freely); ASSERTED: FORM(l) => c_0 and -c_0 lie in Y_E(C) with the witness (j_1, 7^l).
# usage: form5.py H|noH SEED SECONDS
import sys, time, random
import numpy as np
import zdef, parts
from gen import crt, live

mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rnd = random.Random(seed); rng = np.random.default_rng(seed)
LISTS = [(2, 2, 2, 2, 0, 0, 0), (2, 2, 2, 1, 1, 0, 0), (2, 2, 1, 1, 1, 1, 0), (2, 1, 1, 1, 1, 1, 1)]
MODS = [(1, 1, 1, ()), (1, 1, 2, ()), (1, 1, 2, ()), (1, 2, 1, ()), (1, 1, 1, (11,)), (1, 1, 1, (13,)), (2, 1, 1, ()), (1, 1, 2, (11,)), (1, 2, 2, ()), (2, 1, 2, ())]


def form(C, K, l):
    """FORM(l) from its definition: each of U = K8 u K6, U' = K8 u K6' has, in every class modulo 7^(l-1) that it meets, the same number of elements in each of the seven classes modulo 7^l"""
    for U in (K[0] + K[1], K[0] + K[2]):
        groups = {}
        for x in U:
            groups.setdefault(C[x] % 7 ** (l - 1), {}).setdefault(C[x] % 7 ** l, 0)
            groups[C[x] % 7 ** (l - 1)][C[x] % 7 ** l] += 1
        for g in groups.values():
            if len(g) != 7 or len(set(g.values())) != 1:
                return False
    return True


def shape(C, K, l):
    """'A' + list, or 'B', or None, each clause from the statement"""
    cl_low = sorted(set(C[x] % 7 ** (l - 1) for x in range(20)))
    cnt = {}
    for t in range(3):
        for x in K[t]:
            cnt.setdefault(C[x] % 7 ** l, [0, 0, 0])[t] += 1
    if len(cl_low) == 1:
        if len(cnt) != 7:
            return None
        nq = sorted((v[0] for v in cnt.values()), reverse=True)
        if any(v[0] not in (0, 1, 2) or v[1] != 2 - v[0] or v[2] != 2 - v[0] for v in cnt.values()) or sum(nq) != 8:
            return None
        sizes = tuple(sorted((4 - v for v in nq), reverse=True))
        if sizes not in ((4, 4, 4, 2, 2, 2, 2), (4, 4, 3, 3, 2, 2, 2), (4, 3, 3, 3, 3, 2, 2), (3, 3, 3, 3, 3, 3, 2)):
            return None
        return 'A' + str(sizes)
    if len(cl_low) == 2 and l >= 2:
        per = {c: sum(1 for q in cnt if q % 7 ** (l - 1) == c) for c in cl_low}
        if any(v != 7 for v in per.values()) or len(cnt) != 14:
            return None
        k8 = sum(1 for v in cnt.values() if v == [1, 0, 0]); k66 = sum(1 for v in cnt.values() if v == [0, 1, 1])
        if k8 == 8 and k66 == 6:
            return 'B'
    return None


def build():
    j, b, a, qs = rnd.choice(MODS)
    cl3 = [0] * 8 + [1] * 6 + [2] * 6
    if mode == 'H':
        l5 = [0] * 6 + [1] * 6 + [2] * 4 + [3] * 4; rnd.shuffle(l5)
        r5 = [l5[x] + 5 * rnd.randrange(5 ** (b - 1)) for x in range(20)]
    else:
        r5 = [rnd.randrange(5 ** b) for x in range(20)] if rnd.random() < 0.5 else [(x % 5) for x in range(20)]
    P7 = 7 ** a
    style = rnd.choice(['A', 'A', 'A', 'B', 'B', 'Ax', 'Bx', 'Ax', 'pairs', 'random', 'mixA'])
    r7 = [0] * 20
    K8, K6, K6b = list(range(8)), list(range(8, 14)), list(range(14, 20))
    if style in ('A', 'Ax', 'mixA'):
        l = rnd.randrange(1, a + 1)
        low = rnd.randrange(7 ** (l - 1))
        nq = list(rnd.choice(LISTS)); rnd.shuffle(nq)
        dig = list(range(7))
        i8 = i6 = i6b = 0
        for q in range(7):
            base = low + 7 ** (l - 1) * dig[q]
            for _ in range(nq[q]):
                r7[K8[i8]] = base + 7 ** l * rnd.randrange(7 ** (a - l)); i8 += 1
            for _ in range(2 - nq[q]):
                r7[K6[i6]] = base + 7 ** l * rnd.randrange(7 ** (a - l)); i6 += 1
                r7[K6b[i6b]] = base + 7 ** l * rnd.randrange(7 ** (a - l)); i6b += 1
        if style == 'mixA':        # U keeps the form, U' is spoiled in a way that keeps its class counts odd-looking: exchange residues of an element of K6' and one of K8
            x, y = rnd.choice(K6b), rnd.choice(K8); r7[x], r7[y] = r7[y], r7[x]
    elif style in ('B', 'Bx') and a >= 2:
        l = a
        lows = rnd.sample(range(7 ** (l - 1)), 2)
        k = rnd.randrange(1, 8)
        slots = [lows[0] + 7 ** (l - 1) * d for d in range(7)] + [lows[1] + 7 ** (l - 1) * d for d in range(7)]
        first = rnd.sample(slots[:7], k); second = rnd.sample(slots[7:], 8 - k)
        s8 = first + second; s6 = [s for s in slots if s not in s8]
        for x, s in zip(K8, s8):
            r7[x] = s
        rnd.shuffle(s6)
        for x, s in zip(K6, s6):
            r7[x] = s
        rnd.shuffle(s6)
        for x, s in zip(K6b, s6):
            r7[x] = s
    elif style == 'pairs':
        for t in range(0, 20, 2):
            h = rnd.randrange(P7); r7[t] = h; r7[t + 1] = h
    else:
        r7 = [rnd.randrange(P7) for _ in range(20)]
    if style in ('Ax', 'Bx'):
        for _ in range(rnd.choice([1, 1, 2])):
            mv = rnd.randrange(3); x, y = rnd.sample(range(20), 2)
            if mv == 0:
                r7[x] = rnd.randrange(P7)
            elif mv == 1:
                r7[x], r7[y] = r7[y], r7[x]
            else:
                r7[x] = r7[y]
    # the classes modulo 3^j: split level j
    r3 = []
    dig3 = rnd.sample(range(3), 3)
    for x in range(20):
        r3.append((1 if j == 2 else 0) * 1 + (3 ** (j - 1)) * dig3[cl3[x]] if j == 2 else dig3[cl3[x]])
    res = [[r3[x], r5[x], r7[x]] for x in range(20)]; ms = [3 ** j, 5 ** b, P7]
    for q in qs:
        pat = rnd.choice(['zero', 'pairs', 'random', 'spread'])
        for x in range(20):
            res[x].append(0 if pat == 'zero' else (x // 2) % q if pat == 'pairs' else rnd.randrange(q) if pat == 'random' else x % q)
        ms.append(q)
    n = 1
    for m_ in ms:
        n *= m_
    return [crt(r, ms) for r in res], n, a, j, style


t0 = time.time(); st = {}; nm = 0; nonempty = 0; shapes = {}; levels = {}; other_live = 0
while time.time() - t0 < secs:
    C, n, a, j, style = build()
    P = zdef.zparts(C, n, rng); res = parts.parts3(C, n, P)
    assert res['sizes'] == (8, 6, 6) and res['j1'] == j, (C, n, res.get('sizes'), res.get('j1'))
    K = res['K']; nm += 1
    ls = [l for l in range(1, a + 1) if form(C, K, l)]
    c0 = sum(1 << x for x in K[0])          # + on K_8, - elsewhere
    c0m = (1 << 20) - 1 - c0
    YE = set(res['YE'])
    key = (mode, style); s = st.setdefault(key, [0, 0, 0]); s[0] += 1
    if ls:
        s[1] += 1
        assert len(ls) == 1, ("two levels with FORM", C, n, ls)                                   # ASSERT l unique
        l = ls[0]
        assert live(C, 7, l), (C, n)                                                               # ASSERT level l of 7 live for C
        d = 3 ** j * 7 ** l
        for c in (c0, c0m):
            assert P['B'][d][c] and not any(P['B'][7 ** m][c] for m in range(0, l + 1)), ("no witness (j_1, 7^l)", C, n)   # ASSERT the witness
            assert c in YE, ("FORM without the signing", C, n)                                     # ASSERT 'if'
        sh = shape(C, K, l)
        assert sh is not None, ("FORM outside the two shapes", C, n, l)                             # ASSERT the two shapes
        r6 = sorted(C[x] % 7 ** l for x in K[1]); r6b = sorted(C[x] % 7 ** l for x in K[2])
        assert r6 == r6b, (C, n)                                                                    # ASSERT same residues of K_6, K_6'
        shapes[(sh, l, j)] = shapes.get((sh, l, j), 0) + 1
        if any(live(C, p, 1) for p in (11, 13) if n % p == 0) or any(live(C, 7, m) for m in range(1, a + 1) if m != l):
            other_live += 1
    if mode == 'H':
        if YE:
            s[2] += 1; nonempty += 1
            assert ls, ("Y_E not empty without FORM", C, n, sorted(YE))                             # ASSERT 'only if'
            assert YE == {c0, c0m}, ("Y_E is not the two signings", C, n)                           # ASSERT Y_E = {c_0, -c_0}
        else:
            assert not ls
    else:
        if YE:
            s[2] += 1
print("mode %s, seed %d: %d multisets in %d s; every assertion held; by (mode, style): [multisets, with FORM, with Y_E not empty]: %s" % (mode, seed, nm, time.time() - t0, sorted(st.items())))
print("   FORM met, by (shape, level l, split level j_1): %s; of them with another live level of 7 or a live level of 11 or 13: %d" % (sorted(shapes.items()), other_live))
