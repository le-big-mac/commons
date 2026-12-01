# Referee b, second look: Remark Z0, Remark Z572 (1), (2) and Remark C4 of the revised text, against exact counts
# from the definition (cnt_b.py).  Part A: fourteen elements alone.  Part B: the row with constant classes of four.
import sys, random, time
import numpy as np
from cnt_b import *

T14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]          # on Z_945
PLAN = [15, 15, 873, 873, 2967, 2967, 3873, 3873, 5701, 5701, 5701, 5701, 6279, 6279, 6549, 6549, 7512, 7512, 8291, 8291, 8291, 8291]
T580 = [1, 1, 1, 1, 2, 2, 2, 2, 291, 291, 381, 381, 894, 894, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610]
fails = []
def check(cond, msg, B, n):
    if not cond:
        fails.append((msg, list(B), n))
        print("FAIL", msg, B, n, flush=True)

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3; k += 1
    return k

def split_level(X, n):
    a3 = dict(factorize(n)).get(3, 0)
    for j in range(1, a3 + 1):
        cl = classes(X, range(len(X)), 3 ** j)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None, None

def sets14(X, n):
    # for a multiset X (any size up to eighteen) by itself: F0, N, Bad, II, III, and the function Zj
    m = len(X)
    bad = {d: bad_at(X, d) for d in divisors(n)}
    F0 = bad[1]
    zero = np.zeros(1 << m, dtype=bool)
    N = zero.copy(); Bad = zero.copy()
    for d, b in bad.items():
        Bad |= b
        if d % 3:
            N |= b
    j1, parts = split_level(X, n)
    II = zero.copy(); III = zero.copy()
    if j1 is not None:
        for d, b in bad.items():
            if v3(d) == j1:
                II |= b
            elif v3(d) > j1:
                III |= b
    BE = {}
    for e in divisors(n):
        if e % 3:
            x = zero.copy()
            for g in divisors(e):
                x |= bad[g]
            BE[e] = x
    def Z(j):
        out = zero.copy()
        for d, b in bad.items():
            v = v3(d)
            if v > j:
                out |= b & ~BE[d // 3 ** v]
        return out & ~F0
    return F0, N, Bad, II, III, Z, j1, parts

def any_live5(X, n):
    a5 = dict(factorize(n)).get(5, 0)
    return any(live(X, 5, i) for i in range(1, a5 + 1))

def check14(X, n, stats, tag):
    F0, N, Bad, II, III, Z, j1, parts = sets14(X, n)
    Z0 = Z(0)
    # (1) Z_j = Z_0 for every j such that X lies in one class modulo 3^j
    a3 = dict(factorize(n)).get(3, 0)
    for j in range(1, a3 + 1):
        if len(classes(X, range(len(X)), 3 ** j)) == 1:
            check((Z(j) == Z0).all(), "Z0 (1): Z_%d differs from Z_0" % j, X, n)
            stats["Z_j = Z_0 held with j > 0"] = stats.get("Z_j = Z_0 held with j > 0", 0) + 1
    # (2) the sandwich
    low = Bad & ~F0 & ~N
    check(not (low & ~Z0).any(), "Z0 (2): first inclusion", X, n)
    check(not (Z0 & ~((II | III) & ~F0)).any(), "Z0 (2): second inclusion", X, n)
    nz, nl = int(Z0.sum()), int(low.sum())
    stats["strict first inclusion"] = stats.get("strict first inclusion", 0) + (1 if nl < nz else 0)
    sp = tuple(len(p) for p in parts) if parts else (len(X),)
    # Z572 (1)
    if len(X) == 14:
        check(nz <= 580, "Z14: 580", X, n)
        if nz > 572:
            ok = sp == (10, 2, 2)
            if ok:
                for q in (1, 2):
                    tw = [X[k] for k in parts[0] + parts[q]]
                    ok = ok and any_live5(tw, n)
            check(ok, "Z572 (1): |Z| = %d with 3-split %s or a twelve without a live level of 5" % (nz, str(sp)), X, n)
            stats.setdefault("values above 572", set()).add(nz)
            stats["above 572"] = stats.get("above 572", 0) + 1
        if not any_live5(X, n):
            check(nz <= 572, "Z572 (2): no level of 5 live and |Z| = %d" % nz, X, n)
            stats["no level of 5 live"] = stats.get("no level of 5 live", 0) + 1
            stats["largest |Z|, no level of 5 live"] = max(stats.get("largest |Z|, no level of 5 live", 0), nz)
        if sp == (10, 2, 2):
            stats["(10,2,2)"] = stats.get("(10,2,2)", 0) + 1
    stats["count"] = stats.get("count", 0) + 1
    stats["largest |Z|"] = max(stats.get("largest |Z|", 0), nz)
    return nz, nl

def crt(res):
    n = 1
    for q in res:
        n *= q
    out = []
    k = len(next(iter(res.values())))
    for i in range(k):
        x = 0
        for q in res:
            M = n // q
            x += res[q][i] * M * pow(M, -1, q)
        out.append(x % n)
    return out, n

def partA(rng, budget, stats):
    t0 = time.time()
    r27 = [x % 27 for x in T14]; r5 = [x % 5 for x in T14]; r7 = [x % 7 for x in T14]
    check14(T14, 945, stats, "T14")
    X3, n3 = crt({81: [3 * r + 1 for r in r27], 5: r5, 7: r7})      # T14's multiset in one class modulo 3
    nz, nl = check14(X3, n3, stats, "T14 tripled")
    print("T14's multiset on Z_945 tripled into one class modulo 3 (Z_2835): |Z_0| =", nz, "; bad outside F_0 and N':", nl)
    while time.time() - t0 < budget:
        a5 = r5[:]; a7 = r7[:]
        mode = rng.random()
        units = [[2 * j, 2 * j + 1] for j in range(7)]
        if mode < 0.45:
            # change the residues modulo 5 and 7 of one or two pairs
            for u in rng.sample(units, rng.choice([1, 1, 2])):
                if rng.random() < 0.7:
                    d = rng.randrange(5)
                    for k in u:
                        a5[k] = d
                else:
                    d = rng.randrange(7)
                    for k in u:
                        a7[k] = d
        elif mode < 0.8:
            # new residues modulo 5 for all pairs, from a structure with few classes
            pool = rng.sample(range(5), rng.choice([2, 3, 4, 5]))
            for u in units:
                d = rng.choice(pool)
                for k in u:
                    a5[k] = d
            if rng.random() < 0.5:
                pool = rng.sample(range(7), rng.choice([1, 2, 3, 7]))
                for u in units:
                    d = rng.choice(pool)
                    for k in u:
                        a7[k] = d
        else:
            # single elements moved
            for _ in range(rng.choice([1, 2])):
                k = rng.randrange(14)
                if rng.random() < 0.5:
                    a5[k] = rng.randrange(5)
                else:
                    a7[k] = rng.randrange(7)
        if rng.random() < 0.3:
            X, n = crt({81: [3 * r + 1 for r in r27], 5: a5, 7: a7})
        else:
            X, n = crt({27: r27, 5: a5, 7: a7})
        check14(X, n, stats, "near T14")

def analyse_row(B, n, stats):
    m = 22
    a3 = dict(factorize(n)).get(3, 0)
    j0, parts = split_level(B, n)
    if j0 is None or tuple(len(p) for p in parts) != (14, 4, 4):
        return None
    C, Y, Z = parts
    F0 = None
    Nall = np.zeros(1 << m, dtype=bool); II = Nall.copy(); III = Nall.copy(); low = Nall.copy()
    for d in divisors(n):
        b = bad_at(B, d)
        if d == 1:
            F0 = b
        v = v3(d)
        if v == 0:
            Nall |= b
        elif v < j0:
            low |= b
        elif v == j0:
            II |= b
        else:
            III |= b
    Np = Nall & ~F0
    total = int(((Nall | II | III | low) & ~F0).sum())
    sC, sY, sZ = ssum(m, C), ssum(m, Y), ssum(m, Z)
    eq3 = (sC == sY) & (sY == sZ)
    Sp = II & ~F0 & ~eq3
    col = int((III & ~F0 & ~Np).sum())
    Cl = [B[k] for k in C]
    F0c, Nc, Badc, IIc, IIIc, Zf, j1, cparts = sets14(Cl, n)
    Z0 = Zf(0)
    check((Zf(j0) == Z0).all(), "Z0 (1) for the class C", B, n)
    lowc = Badc & ~F0c & ~Nc
    nlow, nz = int(lowc.sum()), int(Z0.sum())
    check(not (lowc & ~Z0).any() and not (Z0 & ~((IIc | IIIc) & ~F0c)).any(), "Z0 (2) for the class C", B, n)
    check(col <= 36 * nz, "Lemma III14: column above 36 |Z|", B, n)
    constY = len(set(B[k] for k in Y)) == 1
    constZ = len(set(B[k] for k in Z)) == 1
    if constY and constZ:
        check(col == 36 * nlow, "Z0 (3): column %d is not 36 times %d" % (col, nlow), B, n)
        stats["two constant classes"] = stats.get("two constant classes", 0) + 1
        stats.setdefault("columns met with two constant classes", set()).add(col)
    live5C = any_live5(Cl, n)
    if not live5C:
        check(nz <= 572 and col <= 20592, "Z572 (2): |Z| = %d, column %d" % (nz, col), B, n)
        stats["no level of 5 live for C"] = stats.get("no level of 5 live for C", 0) + 1
        stats["largest column, no level of 5 live for C"] = max(stats.get("largest column, no level of 5 live for C", 0), col)
    if nz > 572:
        stats["|Z(C)| above 572"] = stats.get("|Z(C)| above 572", 0) + 1
        sp = tuple(len(p) for p in cparts) if cparts else (14,)
        ok = sp == (10, 2, 2)
        if ok:
            for q in (1, 2):
                ok = ok and any_live5([Cl[k] for k in cparts[0] + cparts[q]], n)
        check(ok, "Z572 (1) for the class C", B, n)
    out = Sp & ~Np
    nout = int(out.sum())
    for const, U in ((constY, Y), (constZ, Z)):
        if not const:
            continue
        check(not (out & ~((sY == sZ) & (sY != 0))).any(), "C4: a signing of S' outside N'(B) with sums 0 on Y and Z", B, n)
        idx = list(C) + list(U)
        A = [B[k] for k in idx]
        NA = np.zeros(1 << 18, dtype=bool); FA = None
        for d in divisors(n):
            if d % 3:
                b = bad_at(A, d)
                if d == 1:
                    FA = b
                NA |= b
        nA = int((NA & ~FA).sum())
        check(nout <= 4 * nA and nA <= 544 and nout <= 2176, "C4: |S' minus N'(B)| = %d, |N'(C+Y)| = %d" % (nout, nA), B, n)
        if nout == 4 * nA and nA > 0:
            stats["C4: equality 4 |N'(C+Y)| met"] = stats.get("C4: equality 4 |N'(C+Y)| met", 0) + 1
    if constY or constZ:
        stats["a constant class"] = stats.get("a constant class", 0) + 1
        stats["largest |S' minus N'(B)| with a constant class"] = max(stats.get("largest |S' minus N'(B)| with a constant class", 0), nout)
        check(total <= 131362, "C4: row %d above 131362" % total, B, n)
        stats["largest row with a constant class"] = max(stats.get("largest row with a constant class", 0), total)
        i5, s5 = one_full_group(B, n, 5)
        if s5 == (8, 4, 4, 4, 2) and not live5C:
            check(total <= 130550, "C4: row %d above 130550 under the planner's structure" % total, B, n)
            stats["planner's structure"] = stats.get("planner's structure", 0) + 1
            stats["largest row under the planner's structure"] = max(stats.get("largest row under the planner's structure", 0), total)
        if constY != constZ:
            stats["exactly one constant class"] = stats.get("exactly one constant class", 0) + 1
    stats["count"] = stats.get("count", 0) + 1
    stats["largest row"] = max(stats.get("largest row", 0), total)
    return total, nout, col

def partB(rng, budget, stats):
    t0 = time.time()
    for B, n in ((PLAN, 8505), (T580, 2835)):
        r = analyse_row(B, n, stats)
        print("named", n, ": row, |S' minus N'(B)|, column:", r, flush=True)
    while time.time() - t0 < budget:
        base, n3 = rng.choice([(PLAN, 243), (PLAN, 243), (T580, 81)])
        r3 = [x % n3 for x in base]; r5 = [x % 5 for x in base]; r7 = [x % 7 for x in base]
        idxC = [k for k in range(22) if base.count(base[k]) == 2]
        four = sorted(set(x for x in base if base.count(x) == 4))
        Yi = [k for k in range(22) if base[k] == four[0]]
        Zi = [k for k in range(22) if base[k] == four[1]]
        units = {}
        for k in idxC:
            units.setdefault(base[k], []).append(k)
        units = list(units.values())
        # the class C: keep, or change some pairs, or new residues modulo 5 (and 7)
        mode = rng.random()
        if mode < 0.35:
            pass
        elif mode < 0.7:
            for u in rng.sample(units, rng.choice([1, 2])):
                if rng.random() < 0.6:
                    d = rng.randrange(5)
                    for k in u:
                        r5[k] = d
                else:
                    d = rng.randrange(7)
                    for k in u:
                        r7[k] = d
        else:
            pool = rng.sample(range(5), rng.choice([3, 4, 5]))
            for u in units:
                d = rng.choice(pool)
                for k in u:
                    r5[k] = d
        # the classes of four: constant or not, anywhere modulo 5 and 7
        for cls in (Yi, Zi):
            kind = rng.choice(["keep", "const", "const", "pairs", "singles"])
            if kind == "const":
                d5, d7 = rng.randrange(5), rng.randrange(7)
                for k in cls:
                    r5[k] = d5; r7[k] = d7
            elif kind == "pairs":
                for pr in (cls[:2], cls[2:]):
                    d5 = rng.randrange(5); d7 = rng.choice([r7[cls[0]], rng.randrange(7)])
                    for k in pr:
                        r5[k] = d5; r7[k] = d7
            elif kind == "singles":
                for k in cls:
                    r5[k] = rng.randrange(5)
        B, n = crt({n3: r3, 5: r5, 7: r7})
        analyse_row(B, n, stats)

if __name__ == "__main__":
    seed = int(sys.argv[1]); bA = float(sys.argv[2]); bB = float(sys.argv[3])
    rng = random.Random(seed)
    sA, sB = {}, {}
    partA(rng, bA, sA)
    print("PART A (fourteen elements alone), seed", seed)
    for k, v in sorted(sA.items()):
        print("   ", k, ":", v)
    partB(rng, bB, sB)
    print("PART B (the row), seed", seed)
    for k, v in sorted(sB.items()):
        print("   ", k, ":", v)
    print("FAILURES:", len(fails))
    for x in fails[:20]:
        print("  ", x)
