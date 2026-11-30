# Second look, referee's own programs for the statements read as new: Remark E1, E3, E4 (pairs of the classes of ten and six).
# usage: rf2_e.py e3 | e1 SECONDS SEED | e824 SECONDS SEED | e4 SECONDS SEED
import sys, time, random, itertools
import numpy as np
import rfcount as rc
mode = sys.argv[1]
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
def split_of(C):
    s = rc.split3(C)
    if s is None: return None, (len(C),), [list(range(len(C)))]
    j, cl = s
    return j, tuple(len(c) for c in cl), cl
def pairs_count(X, Y, n):
    # the signings (eta, kappa) of X u Y with: bad at some d with v_3(d) above the level at which X and Y part, sum not 0,
    # and NOT bad at any e > 1 prime to 3 (as a signing of X u Y): with a class Z of equal elements, |III°| = (number of
    # signings of Z of sum 0) times this number
    B = list(X) + list(Y)
    j0 = rc.split3(B)[0]
    bs = rc.bad_sets(B, n)
    s = rc.subset_sum(len(B), range(len(B)))
    N = 1 << len(B)
    III = np.zeros(N, dtype=bool); Nn = np.zeros(N, dtype=bool)
    for d, b in bs.items():
        v = rc.v3(d)
        if v > j0: III |= b
        elif v == 0 and d > 1: Nn |= b
    return int((III & (s != 0) & ~Nn).sum()), int((III & (s != 0)).sum()), j0
def proof_set(X, Y, n):
    # the set that the proof of Lemma A counts: pairs with one common d above the first split at which both parts are bad,
    # the sums not adding up to 0, not both bad at the part e of d prime to 3; and the set P+ (no common divisor prime to 3)
    j0 = rc.split3(list(X) + list(Y))[0]
    bx = rc.bad_sets(list(X), n); by = rc.bad_sets(list(Y), n)
    sx = rc.subset_sum(len(X), range(len(X))); sy = rc.subset_sum(len(Y), range(len(Y)))
    nz = (sx[:, None] + sy[None, :]) != 0
    A = np.zeros((1 << len(X), 1 << len(Y)), dtype=bool); ALL = A.copy(); P3 = A.copy()
    for d in bx:
        v = rc.v3(d)
        if v > j0:
            e = d // 3 ** v
            both = np.outer(bx[d], by[d])
            A |= both & ~np.outer(bx[e], by[e]); ALL |= both
        if v == 0: P3 |= np.outer(bx[d], by[d])
    return int((A & nz).sum()), int((ALL & nz & ~P3).sum())
def iiio(B, n):
    # |III \ (F_0 u N')| of a whole multiset, any number of elements, from the definition
    j0, cl = rc.split3(B)
    bs = rc.bad_sets(B, n); N = 1 << len(B)
    s = rc.subset_sum(len(B), range(len(B)))
    III = np.zeros(N, dtype=bool); Nn = np.zeros(N, dtype=bool)
    for d, b in bs.items():
        v = rc.v3(d)
        if v > j0: III |= b
        elif v == 0 and d > 1: Nn |= b
    return int((III & (s != 0) & ~Nn).sum()), tuple(len(c) for c in cl)
def has_O(C, n):
    bs = rc.bad_sets(list(C), n); s = rc.subset_sum(len(C), range(len(C)))
    u = np.zeros(1 << len(C), dtype=bool)
    for b in bs.values(): u |= b
    return bool((u & (s != 0)).any())
def tree(rng, npairs, c, K, pairs=True):
    # residues modulo 3^K, all = c modulo 3: random base-3 digits with a bias to few different values
    out = []
    k = npairs if pairs else 2 * npairs
    pal = [sum(rng.choice([0, 0, 1, 2]) * 3 ** i for i in range(K - 1)) for _ in range(rng.randint(2, 5))]
    for _ in range(k):
        t = rng.choice(pal) if rng.random() < 0.8 else rng.randrange(3 ** (K - 1))
        out.append(c + 3 * t)
    return [v for v in out for _ in (0, 1)] if pairs else out
if mode == "e3":
    n = 31185
    X = [0, 0, 29106, 29106, 27027, 27027, 7623, 7623, 9009, 9009]; Y = [1540, 12475, 6160, 17095, 30625, 1870]
    a, p = proof_set(X, Y, n); pc = pairs_count(X, Y, n)
    print("Remark E3's pair on Z_31185: the set of Lemma A's proof:", a, "; the set P+ :", p, "; signings of X u Y in III, sum not 0, bad at no e > 1 prime to 3:", pc[0], "(all of III, sum not 0:", pc[1], ")")
    for z in (2, 5, 77 * 3 + 2, 31184):
        B = X + Y + [z] * 4
        t0 = time.time(); r = iiio(B, n)
        print("  with Z = four times", z, ": |III°| =", r[0], "3-split", r[1], "seconds %.0f" % (time.time() - t0)); sys.stdout.flush()
    print("splits: X", split_of(X)[:2], "Y", split_of(Y)[:2], "; classes of X modulo 5:", sorted(x % 5 for x in X))
else:
    secs = float(sys.argv[2]); rng = random.Random(int(sys.argv[3])); t0 = time.time()
    fails = []; count = 0; best = {}; n824 = 0; kinds = {}
    while time.time() - t0 < secs:
        if mode == "e1": K = rng.choice([2, 3, 3, 3])
        elif mode == "e824": K = rng.choice([4, 4, 5])
        else: K = rng.choice([3, 4, 4, 5])
        m = rng.choice([1, 1, 1, 5, 5, 7, 35])
        X3 = tree(rng, 5, 0, K, pairs=rng.random() < 0.85); Y3 = tree(rng, 3, 1, K, pairs=rng.random() < 0.8)
        if rng.random() < 0.3:
            # the shapes that carry the large numbers: X = ((2,2,2),2,2), Y = (2,2,2), at random levels
            lv = [rng.randrange(1, K) for _ in range(3)]
            a6, aX, aY = 3 ** lv[0], 3 ** lv[1], 3 ** lv[2]
            base = 3 * rng.randrange(3 ** (K - 1))
            X3 = [(base + t * a6) % 3 ** K for t in (0, 1, 2) for _ in (0, 1)] + [(base + t * aX) % 3 ** K for t in (1, 2) for _ in (0, 1)]
            Y3 = [(1 + t * aY) % 3 ** K for t in (0, 1, 2) for _ in (0, 1)]
        if m == 1: X, Y = X3, Y3
        else:
            k = rng.random()
            if k < 0.4 and m % 5 == 0:
                rx = [crt([(t, 5), (0, m // 5)]) if m > 5 else t for t in (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)]
                if len(set(X3)) > 5 or rng.random() < 0.5: rng.shuffle(rx)
                else:
                    # equal elements keep equal residues
                    vals = sorted(set(X3)); rng.shuffle(vals); mp = {}
                    for i, v in enumerate(X3): mp.setdefault(v, []).append(i)
                    rr = [None] * 10; pool = [0, 1, 2, 3, 4]; rng.shuffle(pool)
                    slot = 0
                    for v, idx in mp.items():
                        for q in range(0, len(idx), 2):
                            for i in idx[q:q + 2]: rr[i] = pool[slot % 5]
                            slot += 1
                    rx = [crt([(t, 5), (0, m // 5)]) if m > 5 else t for t in rr]
            else: rx = [rng.randrange(2) * rng.randrange(m) for _ in range(10)]
            ry = [rng.choice([0, rng.randrange(m)]) for _ in range(6)]
            if rng.random() < 0.6: ry = [v for v in ry[:3] for _ in (0, 1)]
            X = [crt([(a, 3 ** K), (b, m)]) for a, b in zip(X3, rx)]; Y = [crt([(a, 3 ** K), (b, m)]) for a, b in zip(Y3, ry)]
        n = 3 ** K * m
        if mode == "e4":
            z = crt([(2 + 3 * rng.randrange(3 ** (K - 1)), 3 ** K), (rng.randrange(m), m)]) if m > 1 else 2 + 3 * rng.randrange(3 ** (K - 1))
            z2 = z if rng.random() < 0.7 else (crt([(2 + 3 * rng.randrange(3 ** (K - 1)), 3 ** K), (rng.randrange(m), m)]) if m > 1 else 2 + 3 * rng.randrange(3 ** (K - 1)))
            B = X + Y + [z, z2]
            r, sp = iiio(B, n)
            if sp != (10, 6, 2): continue
            count += 1
            if r > 1656: fails.append(("E4: more than 1656", B, n, r))
            if r > 1648: fails.append(("E4: more than 1648 (Lemma A+)", B, n, r))
            if z == z2:
                pc = pairs_count(X, Y, n)
                if r != 2 * pc[0]: fails.append(("E4: not twice the pairs", B, n, r, pc))
            if r > best.get("III° (eighteen)", (0,))[0]: best["III° (eighteen)"] = (r, n, B)
            continue
        pc, allIII, j0 = pairs_count(X, Y, n)
        count += 1
        a, p = proof_set(X, Y, n)
        if pc > p or p > a: fails.append(("order of the three sets", X, Y, n, pc, p, a))
        if a > 828: fails.append(("Lemma A: more than 828 in the proof's set", X, Y, n, a))
        if p > 824: fails.append(("Lemma A+: more than 824 in P+", X, Y, n, p))
        K3 = rc.v3(n)
        if K3 < j0 + 3:
            if a > 784: fails.append(("E1 (1): more than 784 pairs (the proof's set) though 3^(j_0+3) does not divide n", X, Y, n, a))
            if pc > 784: fails.append(("E1 (1): III° more than 6*784", X, Y, n, pc))
            for key, v in (("the proof's set, 3^(j_0+3) not dividing n", a), ("P+, 3^(j_0+3) not dividing n", p), ("III°/6, 3^(j_0+3) not dividing n", pc)):
                if v > best.get(key, (0,))[0]: best[key] = (v, n, X, Y)
        for key, v in (("the proof's set", a), ("P+", p), ("III°/6", pc)):
            if v > best.get(key, (0,))[0]: best[key] = (v, n, X, Y)
        if p == 824 or pc == 824:
            n824 += 1
            jX, sX, clX = split_of(X); jY, sY, clY = split_of(Y)
            ok = False; which = None
            if sX == (6, 2, 2):
                X6 = [X[i] for i in clX[0]]; j6, s6, _ = split_of(X6)
                j6v = j6 if j6 is not None else 10 ** 9
                if sY == (2, 2, 2) and has_O(X6, n) and jX < jY < j6v: ok = True; which = "(a)"
                if s6 == (2, 2, 2) and has_O(Y, n) and jY is not None and jX < j6v < jY: ok = True; which = "(b)"
            kinds[which] = kinds.get(which, 0) + 1
            if not ok: fails.append(("E1 (2): 824 pairs without (a) or (b)", X, Y, n, sX, sY))
    print("mode", mode, "checked:", count, "seconds %.0f" % (time.time() - t0))
    for k, v in sorted(best.items()): print("  largest", k, ":", v)
    if mode != "e4": print("  pairs with 824:", n824, "by condition:", kinds)
    print("FAILS:", len(fails))
    for f in fails[:15]: print("  FAIL", f)
