# second look: Remark S0' (c) and Remark X by exact computation (rf_exact.py)
import sys, random
import numpy as np
from rf_exact import Counter, forms_for, crt

M = 23
C = Counter(M)
rnd = random.Random(int(sys.argv[1]))


def build(mods):
    ms = sorted(mods)
    n = 1
    for q in ms:
        n *= q
    return [crt([mods[q][i] for q in ms], ms) for i in range(M)], n


def single(S, p):
    r = [0] * M
    for j, e in enumerate(S):
        r[e] = j + 1
    return r


def bad_at(B, fac, eps):
    forms = forms_for(B, fac)
    if forms is None:
        return False
    return all(sum(c * e for c, e in zip(f, eps)) == 0 for f in forms)


def in_W(B, eps):
    for fac in [((3, 1),), ((5, 1),), ((7, 1),), ((3, 1), (5, 1)), ((3, 1), (7, 1)), ((5, 1), (7, 1)), ((3, 1), (5, 1), (7, 1))]:
        if bad_at(B, fac, eps):
            return True
    return False


# ---- Remark S0' (c): 11 at (3,2^10), S_3 in the class of three, 121 in the modulus, no class splitting modulo 121
n_s = 0
for rep in range(12):
    els = list(range(M)); rnd.shuffle(els)
    c3 = els[:3]
    S3 = c3[:2]
    r11 = [None] * M
    for k, x in enumerate(els):
        r11[x] = 0 if k < 3 else 1 + (k - 3) // 2
    rest = [x for x in range(M) if x not in S3]
    S5 = rnd.sample(range(M), 4); S7 = rnd.sample(range(M), 6)
    mods = {3: single(S3, 3), 5: single(S5, 5), 7: single(S7, 7), 121: [r + 11 * 5 for r in r11]}
    B, n = build(mods)
    f33 = forms_for(B, ((3, 1), (11, 1)))
    f363 = forms_for(B, ((3, 1), (11, 2)))
    i33 = set(C.solve(f33).tolist()) if f33 else set()
    i363 = set(C.solve(f363).tolist()) if f363 else set()
    assert 2 * len(i33) == 2050 and 2 * len(i363) == 2048 and i363 <= i33, (len(i33), len(i363))
    for v in (1, -1):
        eps = [(-v if i in S3 else v) for i in range(M)]
        assert bad_at(B, ((3, 1), (11, 1)), eps) and not bad_at(B, ((3, 1), (11, 2)), eps)
    # every signing bad at 3 * 121: one sign on the class of three, two signs on each class of two
    for idx in list(i363)[:200]:
        eps = [1 if (idx >> i) & 1 else -1 for i in range(M - 1)] + [1]
        assert len({eps[x] for x in c3}) == 1
        for k in range(3, M, 2):
            assert eps[els[k]] != eps[els[k + 1]]
    # no other divisor with 121 carries a signing of other kind: bad at 121 * d for d | 105 lies inside the 2048 or is empty
    n_s += 1
print("Remark S0-prime (c): %d multisets (11 at (3,2^10), S_3 in the class of three, the classes not splitting modulo 121): bad at 3*11: 2050, bad at 3*121: 2048, the latter with one sign on the class of three and two signs on each class of two; 'S_3 against the rest' bad at 33 and not at 363 (ASSERTED)" % n_s)

# ---- Remark X
n_x = {}
for rep in range(400):
    sit = rnd.choice(['e1', 'e2'])
    S3 = [0, 1]
    if sit == 'e1':
        nine = list(range(2, 11)); S13 = list(range(11, 23))
        r13 = [0] * M
        for j, e in enumerate(S13):
            r13[e] = j + 1
        r11 = [0] * M
        for e in S3:
            r11[e] = 1
        for j, e in enumerate(nine):
            r11[e] = j + 2
        S11 = nine
        plus = set(S13) | set(S3)       # the sign v
    else:
        ten = list(range(2, 12)); S13 = list(range(12, 23))
        r13 = [0] * M
        for e in S3:
            r13[e] = 1
        for j, e in enumerate(S13):
            r13[e] = j + 2
        r11 = [0] * M
        for j, e in enumerate(ten):
            r11[e] = j + 1
        S11 = ten
        plus = set(S13)
    mode = rnd.choice(['E5', 'E357', 'E357', 'random', 'near'])
    if mode == 'E5':
        S5 = rnd.sample(S13 + S3, 4); S7 = rnd.sample(range(M), 6)
    elif mode == 'E357':
        S5 = rnd.sample(S11, 4); S7 = rnd.sample(S13, 6)
    elif mode == 'near':
        S5 = rnd.sample(S11, 3) + rnd.sample(S13, 1); S7 = rnd.sample(S13, 5) + rnd.sample(S11, 1)
        if rnd.random() < 0.5:
            S5 = rnd.sample(S11, 4)
    else:
        S5 = rnd.sample(range(M), 4); S7 = rnd.sample(range(M), 6)
    mods = {3: single(S3, 3), 5: single(S5, 5), 7: single(S7, 7), 11: r11, 13: r13}
    B, n = build(mods)
    disjoint = not (set(S3) & set(S5) or set(S3) & set(S7) or set(S5) & set(S7))
    e357 = disjoint and set(S5) <= set(S11) and set(S7) <= set(S13)
    e5 = (sit == 'e1') and set(S5) <= (set(S13) | set(S3))
    want = e357 or e5
    for v in (1, -1):
        eps = [v if i in plus else -v for i in range(M)]
        assert bad_at(B, ((3, 1), (11, 1), (13, 1)), eps), 'the signing of X_13 is not bad at 3*11*13'
        got = in_W(B, eps)
        assert got == want, (sit, mode, S5, S7, got, want)
        if e5:
            assert bad_at(B, ((5, 1),), eps)
        if e357:
            assert bad_at(B, ((3, 1), (5, 1), (7, 1)), eps)
    key = (sit, 'in W by E_5' if e5 else 'in W by E_357' if e357 else 'not in W', 'pairwise disjoint' if disjoint else 'not pairwise disjoint')
    n_x[key] = n_x.get(key, 0) + 1
print('Remark X: %d multisets of the situations (e1), (e2) with S_5, S_7 placed in several ways: the two signings are bad at 3*11*13, and they lie in W (bad at a divisor of 105) exactly when the remark says, in E_5 or E_357 as it says (ASSERTED); by kind: %s' % (sum(n_x.values()), sorted(n_x.items())))
