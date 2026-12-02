# Referee z20a: Lemma B.  mode "split": multisets of 12, 14, 16 or 18 elements under (H) (i = 1; at most two classes modulo 5 of five or six
# elements, the others of at most four, at most four classes met), three classes modulo 3 of even sizes of at most six, modulus 3 * 5^a * Q:
# ASSERTED: Y(C') is empty (so Z(C') = E(C')).  mode "full": sixteen elements under (H) on Z_14175 with a 3-tree: ASSERTED |Z(C_16)| <= 2208,
# and for the 3-split (6,6,4): Y empty and |Z_III| <= 336.  A control with (H) broken is printed first.
# usage: sixteen.py split|full SEED SECONDS
import sys, time, random
import numpy as np
import zdef, parts
from gen import crt

mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rnd = random.Random(seed); rng = np.random.default_rng(seed)
ctl = [0, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]
P = zdef.zparts(ctl, 15, rng); res = parts.parts3(ctl, 15, P)
print("control, (H) broken (five classes modulo 5 met), %s on Z_15: 3-split %s, |Z| = %d, |E| = %d, |Y| = %d" % (ctl, res['sizes'], int(P['Z'].sum()), int(res['E'].sum()), int(res['Y'].sum())))
SIZES5 = {12: [(6, 6, 0, 0), (6, 4, 2, 0), (5, 5, 2, 0), (6, 5, 1, 0), (4, 4, 4, 0), (6, 2, 2, 2), (5, 5, 1, 1), (4, 4, 2, 2), (6, 6, 0, 0)],
          14: [(6, 6, 2, 0), (6, 4, 4, 0), (5, 5, 4, 0), (5, 5, 2, 2), (6, 6, 1, 1), (6, 4, 2, 2), (6, 5, 3, 0), (4, 4, 4, 2)],
          16: [(6, 6, 4, 0), (6, 6, 2, 2), (6, 4, 4, 2), (5, 5, 4, 2), (6, 5, 4, 1), (6, 6, 3, 1), (5, 5, 3, 3), (4, 4, 4, 4), (6, 6, 4, 0)],
          18: [(6, 6, 4, 2), (6, 6, 3, 3), (6, 4, 4, 4), (5, 5, 4, 4), (6, 5, 4, 3), (6, 6, 4, 2)]}
SPLIT3 = {12: [(4, 4, 4), (6, 4, 2), (6, 6)], 14: [(6, 4, 4), (6, 6, 2)], 16: [(6, 6, 4)], 18: [(6, 6, 6)]}


def lay5(m, cl3, a):
    sz = rnd.choice(SIZES5[m]); cls5 = rnd.sample(range(5), 4); top = 5 ** (a - 1)
    order = list(range(m))
    if rnd.random() < 0.7:
        rnd.shuffle(order)
    r5 = [0] * m; j = 0
    for c, s in zip(cls5, sz):
        X = order[j:j + s]; j += s
        if s >= 5 and a >= 2 and rnd.random() < 0.8:
            kk = rnd.randrange(2, a + 1); pre = rnd.randrange(5 ** (kk - 2)); sub = rnd.sample(range(5), 5)
            for t, x in enumerate(X):
                r5[x] = c + 5 * (pre + 5 ** (kk - 2) * sub[min(t, 4)] + 5 ** (kk - 1) * rnd.randrange(5 ** (a - kk)))
        else:
            pat = rnd.choice(['same', 'pairs', 'random', 'by3'])
            hh = [rnd.randrange(top) for _ in range(3)]; h = rnd.randrange(top)
            for t, x in enumerate(X):
                if t % 2 == 0:
                    hp = rnd.randrange(top)
                r5[x] = c + 5 * (h if pat == 'same' else hp if pat == 'pairs' else hh[cl3[x] % 3] if pat == 'by3' else rnd.randrange(top))
    return r5


t0 = time.time(); nm = 0; st = {}
if mode == 'split':
    MODS = [(1, ()), (2, ()), (3, ()), (2, (7,)), (2, (11,)), (1, (7,)), (2, (13,)), (1, (7, 11)), (2, (7,))]
    while time.time() - t0 < secs:
        m = rnd.choice([12, 14, 16, 16, 18, 18]); k = rnd.choice(SPLIT3[m])
        if len(k) < 3:
            continue
        a, qs = rnd.choice(MODS)
        cl3 = []
        for t, s in enumerate(k):
            cl3 += [t] * s
        r5 = lay5(m, cl3, a)
        res_ = [[cl3[x], r5[x]] for x in range(m)]; ms = [3, 5 ** a]
        for q in qs:
            pat = rnd.choice(['zero', 'pairs', 'random', 'spread'])
            for x in range(m):
                res_[x].append(0 if pat == 'zero' else rnd.randrange(q) if pat == 'random' else (x // 2) % q if pat == 'pairs' else x % q)
            ms.append(q)
        C = [crt(r, ms) for r in res_]; n = 1
        for x in ms:
            n *= x
        P = zdef.zparts(C, n, rng); res = parts.parts3(C, n, P)
        assert res['sizes'] == k
        assert int(res['Y'].sum()) == 0, ("REFUTATION of Lemma B", C, n)
        assert int(P['Z'].sum()) == int(res['E'].sum()), (C, n)
        nm += 1; key = (m, k); st[key] = st.get(key, 0) + 1
    print("split, seed %d: %d multisets in %d s; Y empty and Z = E in every one (asserted); by (elements, classes modulo 3): %s" % (seed, nm, time.time() - t0, sorted(st.items())))
else:
    SPL = {16: [(6, 6, 4), (6, 6, 4), (6, 6, 4), (10, 4, 2), (8, 4, 4), (12, 2, 2), (8, 6, 2)], 12: [(4, 4, 4), (8, 2, 2)], 10: [(4, 4, 2), (6, 2, 2)], 8: [(4, 2, 2)], 6: [(2, 2, 2), (2, 2, 2), (4, 1, 1)], 4: [(2, 1, 1), (2, 2)]}
    n = 14175; mx = {}
    while time.time() - t0 < secs:
        m = 16; r81 = [0] * m
        k = rnd.choice(SPL[16]); classes = []; j = 0
        for d, c in zip(rnd.sample(range(3), 3), k):
            sub = list(range(j, j + c)); j += c
            for x in sub:
                r81[x] += d
            classes.append(sub)
        for level in (2, 3, 4):
            cand = [c for c in classes if len(c) >= 4]
            if not cand:
                break
            top = max(len(c) for c in cand)
            c = rnd.choice([c for c in cand if len(c) == top]) if rnd.random() < 0.7 else rnd.choice(cand)
            sp = rnd.choice(SPL[len(c)]); j = 0; classes.remove(c)
            for d, cnt in zip(rnd.sample(range(3), 3), sp):
                sub = c[j:j + cnt]; j += cnt
                for x in sub:
                    r81[x] += d * 3 ** (level - 1)
                if cnt <= 2 or True:
                    classes.append(sub) if cnt >= 4 else None
        cl3 = [r % 3 for r in r81]
        r5 = lay5(m, cl3, 2)
        pat = rnd.choice(['zero', 'pairs', 'random'])
        hh = {}
        C = [crt([r81[x], r5[x], 0 if pat == 'zero' else rnd.randrange(7) if pat == 'random' else hh.setdefault(r81[x], rnd.randrange(7))], [81, 25, 7]) for x in range(m)]
        P = zdef.zparts(C, n, rng); res = parts.parts3(C, n, P); z = int(P['Z'].sum())
        assert z <= 2208, ("REFUTATION of 2208", C, n, z)
        if res.get('sizes') == (6, 6, 4):
            assert int(res['Y'].sum()) == 0 and int(res['ZIII'].sum()) <= 336, ("REFUTATION (6,6,4)", C, n)
        nm += 1; key = res.get('sizes'); mx[key] = max(mx.get(key, 0), z); st[key] = st.get(key, 0) + 1
    print("full, seed %d: %d multisets of sixteen elements in %d s; |Z| <= 2208 in every one (asserted); by 3-split: number, largest |Z|: %s" % (seed, nm, time.time() - t0, sorted((k, st[k], mx[k]) for k in st)))
