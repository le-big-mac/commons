# Referee b: twenty-two elements with first split (14,4,4): S' counted exactly from the definition and held against
# W(C+Y), W(C+Z), Lemma S64, the numbers of Theorem R1444, with cnt_b.py (all 2^22 signings, every divisor).
import sys, random, time, itertools
import numpy as np
from cnt_b import *

N22B = {(6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234,
        (8, 8, 2, 2, 2): 6786, (10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}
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

def nprime_sub(B, idx, n):
    # N'(A) for the sub-multiset A = [B[k] for k in idx], from the definition (divisors prime to 3)
    A = [B[k] for k in idx]
    m = len(A)
    Nall = np.zeros(1 << m, dtype=bool)
    F0 = None
    P5 = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        if d % 3 == 0:
            continue
        b = bad_at(A, d)
        if d == 1:
            F0 = b
        Nall |= b
        if d > 1 and factorize(d)[-1][0] == 5:
            P5 |= b
    return Nall & ~F0, P5 & ~F0

def analyse(B, n, stats):
    m = 22
    # the 3-split
    a3 = dict(factorize(n)).get(3, 0)
    j0 = None
    for j in range(1, a3 + 1):
        cl = classes(B, range(m), 3 ** j)
        if len(cl) > 1:
            j0 = j
            break
    if j0 is None:
        return None
    parts = sorted(cl.values(), key=len, reverse=True)
    if tuple(len(p) for p in parts) != (14, 4, 4):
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
    check(not (low & ~Nall).any(), "Lemma T: bad below the split level but not at a divisor prime to 3", B, n)
    Np = Nall & ~F0
    total = int(((Nall | II | III | low) & ~F0).sum())
    sC, sY, sZ = ssum(m, C), ssum(m, Y), ssum(m, Z)
    eq3 = (sC == sY) & (sY == sZ)
    E = eq3 & (sC != 0)
    check(int(E.sum()) == 100100, "|E|", B, n)
    check(not (E & ~II).any(), "E not inside II", B, n)
    Sp = II & ~F0 & ~eq3
    nS = int(Sp.sum()); nN = int(Np.sum())
    IIIout = III & ~F0 & ~Np
    n3 = int(IIIout.sum())
    check(n3 <= 20880, "III outside F_0 and N' above 20880", B, n)
    check(total <= 100100 + nS + n3 + nN, "cover", B, n)
    check(not (((II | III | Nall | low) & ~F0) & ~(E | Sp | IIIout | Np)).any(), "cover as sets", B, n)
    # Lemma W18 (1)
    check(not (Sp & ~((sY == sZ) & (sC != sY))).any(), "W18 (1): sums on S'", B, n)
    sidx = np.nonzero(Sp)[0].astype(np.int64)
    res = {}
    for name, U, V in (("A", Y, Z), ("A'", Z, Y)):
        idx = list(C) + list(U)
        NpA, P5A = nprime_sub(B, idx, n)
        # eta = (eps|C, -eps|U) as an index of the eighteen
        eta = np.zeros(len(sidx), dtype=np.int64)
        for j, k in enumerate(idx):
            bit = (sidx >> k) & 1
            if j >= 14:
                bit = 1 - bit
            eta |= bit << j
        check(bool(NpA[eta].all()) if len(eta) else True, "W18 (1): eta not in N'(%s)" % name, B, n)
        aidx = np.nonzero(NpA)[0].astype(np.int64)
        tau = np.zeros(len(aidx), dtype=np.int64)
        for j in range(14, 18):
            tau -= 1 - 2 * ((aidx >> j) & 1)
        Wv = int(WTAB[tau + 4].sum())
        check(nS <= Wv, "|S'| %d > W(%s) %d" % (nS, name, Wv), B, n)
        check(Wv <= 2400, "W(%s) %d > 2400" % (name, Wv), B, n)
        check(Wv <= 2346, "REFEREE'S E2 (not the text's): W(%s) %d > 2346" % (name, Wv), B, n)
        res[name] = (Wv, int(NpA.sum()), int(P5A.sum()))
    # the structure of 5
    i5, s5 = one_full_group(B, n, 5)
    heavy = s5 in N22B
    key = str(s5) if heavy else "not heavy"
    if heavy:
        check(nN <= N22B[s5], "N22 (b): |N'(B)| %d > %d" % (nN, N22B[s5]), B, n)
        bound = (1728 + 8206) if s5 == (6, 4, 4, 4, 4) else 2400 + N22B[s5]
    else:
        check(nN <= 7998, "N22 (c)", B, n)
        bound = 2400 + 7998
    check(nS + nN <= bound, "|S'| + |N'(B)| = %d > %d (%s)" % (nS + nN, bound, key), B, n)
    check(total <= 100100 + 20880 + bound, "row above the bound of its structure", B, n)
    check(total <= 131378, "row above 131378", B, n)
    check(total <= 131324, "REFEREE'S E2 (not the text's): row above 131324", B, n)
    if total > 131450:
        print("ABOVE 131450:", total, B, n, flush=True)
    if s5 == (6, 4, 4, 4, 4):
        cl5 = sorted(classes(B, range(m), 5 ** i5).values(), key=len, reverse=True)
        yv = tuple(len(set(c) & set(Y)) for c in cl5)
        zv = tuple(len(set(c) & set(Z)) for c in cl5)
        def kind(v):
            return all(r - t > 0 and (r - t) % 2 == 0 for r, t in zip((6, 4, 4, 4, 4), v))
        check(nS <= 1728, "S64: |S'| %d > 1728" % nS, B, n)
        ky, kz = kind(yv), kind(zv)
        # the levels of 5 of A = B - Z and A' = B - Y
        for name, kk in (("A", kz), ("A'", ky)):
            p5 = res[name][2]
            check((p5 in (512, 480)) if kk else (p5 == 0), "S64: signings of %s at powers of 5 outside F_0: %d (kind %s)" % (name, p5, kk), B, n)
        if ky and kz:
            check(nS <= 1408, "S64: |S'| %d > 1408 with both of the three kinds" % nS, B, n)
            check(nS <= 1216, "REFEREE'S E1 (not the text's): |S'| %d > 1216 with both of the three kinds" % nS, B, n)
            st = stats.setdefault("S64 both kinds", [0, 0, {}]); st[0] += 1; st[1] = max(st[1], nS)
            kk2 = (tuple(sorted(yv[1:], reverse=True)) + (yv[0],), tuple(sorted(zv[1:], reverse=True)) + (zv[0],))
            st[2][str((yv, zv))] = max(st[2].get(str((yv, zv)), 0), nS)
        else:
            st = stats.setdefault("S64 not both", [0, 0]); st[0] += 1; st[1] = max(st[1], nS)
    st = stats.setdefault(key, [0, 0, 0, 0, 0])
    st[0] += 1; st[1] = max(st[1], total); st[2] = max(st[2], nS); st[3] = max(st[3], nN); st[4] = max(st[4], nS + nN)
    stats["count"] = stats.get("count", 0) + 1
    for k2, v2 in (("max row", total), ("max S'", nS), ("max N'", nN), ("max S'+N'", nS + nN), ("max III out", n3),
                   ("max W", max(res["A"][0], res["A'"][0]))):
        if v2 > stats.get(k2, (0,))[0]:
            stats[k2] = (v2, list(B), n, total, nS, n3, nN, res["A"][0], res["A'"][0], key)
    if nS == min(res["A"][0], res["A'"][0]) and nS > 0:
        stats["|S'| = min W met"] = stats.get("|S'| = min W met", 0) + 1
    return total, nS, n3, nN

# ---------------- builders ----------------
PLAN = [15, 15, 873, 873, 2967, 2967, 3873, 3873, 5701, 5701, 5701, 5701, 6279, 6279, 6549, 6549, 7512, 7512, 8291, 8291, 8291, 8291]
T580 = [1, 1, 1, 1, 2, 2, 2, 2, 291, 291, 381, 381, 894, 894, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610]

def fill(rng, units, usize, cells, force=None):
    # assign units (sizes usize) to cells [(residue, capacity)] at random; force: dict unit -> cell index
    for attempt in range(200):
        cap = [c for _, c in cells]
        out = {}
        ok = True
        order = list(range(len(units)))
        rng.shuffle(order)
        order.sort(key=lambda u: -usize[u])
        if force:
            for u, ci in force.items():
                if cap[ci] < usize[u]:
                    ok = False
                    break
                cap[ci] -= usize[u]; out[u] = ci
        if not ok:
            return None
        for u in order:
            if u in out:
                continue
            cand = [ci for ci in range(len(cells)) if cap[ci] >= usize[u]]
            if not cand:
                ok = False
                break
            ci = rng.choice(cand)
            cap[ci] -= usize[u]; out[u] = ci
        if ok:
            return out
    return None

L7 = [(4, 4, 4, 4, 2, 2, 2), (4, 4, 4, 4, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2),
      (8, 8, 2, 2, 2), (12, 4, 2, 2, 2), (6, 6, 6, 4), (4, 4, 4, 4, 4, 2), (16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1), (22,), (8, 6, 2, 2, 2, 2)]
NONHEAVY25 = [[(4, 4, 4, 4, 4), (2,)], [(4, 4, 4, 4, 2), (4,)], [(4, 4, 4, 4, 2), (2,), (2,)], [(6, 4, 4, 4, 2), (2,)], [(6, 4, 4, 2, 2), (4,)],
              [(4, 4, 4, 2, 2), (6,)], [(2, 2, 2, 2, 2), (12,)], [(10, 2, 2, 2, 2), (4,)], [(12, 2, 2, 2, 2), (2,)], [(4, 4, 4, 4, 2), (2, 2)]]

def gen(rng, fam):
    # returns B, n
    if fam in ("S", "H", "N"):
        three = rng.choice([3, 3, 3, 9])
        gran = rng.choice(["pairs", "pairs", "quads", "mixed"])
        # units: lists of element indices; elements 0..13 = C, 14..17 = Y, 18..21 = Z
        if gran == "pairs":
            units = [[2 * j, 2 * j + 1] for j in range(11)]
        elif gran == "quads":
            units = [[2 * j, 2 * j + 1] for j in range(7)] + [[14, 15, 16, 17], [18, 19, 20, 21]]
        else:
            units = [[2 * j, 2 * j + 1] for j in range(5)] + [[k] for k in range(10, 14)] + [[14, 15], [16], [17], [18, 19], [20], [21]]
        usize = [len(u) for u in units]
        r3 = [0] * 14 + [1] * 4 + [2] * 4
        if three == 9:
            c = rng.randrange(3); r3 = [c + 3 * x for x in r3]
        if fam == "S":
            m5 = rng.choice([5, 5, 5, 25]); lst = (6, 4, 4, 4, 4)
        elif fam == "H":
            m5 = rng.choice([5, 5, 5, 25]); lst = rng.choice(list(N22B)[1:] + [(8, 4, 4, 4, 2), (10, 4, 4, 2, 2), (6, 6, 4, 4, 2)])
        else:
            m5 = 25; lst = None
        if lst is not None:
            digs = rng.sample(range(5), 5)
            if m5 == 25:
                c = rng.randrange(5); cells5 = [(c + 5 * d, s) for d, s in zip(digs, lst)]
            else:
                cells5 = [(d, s) for d, s in zip(digs, lst)]
        else:
            spec = rng.choice(NONHEAVY25)
            cls = rng.sample(range(5), len(spec))
            cells5 = []
            for sizes, c in zip(spec, cls):
                dd = rng.sample(range(5), len(sizes))
                cells5 += [(c + 5 * d, s) for d, s in zip(dd, sizes)]
        force = None
        yu = [i for i, u in enumerate(units) if u[0] in range(14, 18)]
        zu = [i for i, u in enumerate(units) if u[0] in range(18, 22)]
        r = rng.random()
        if r < 0.75:
            # Y in one cell or split over two, Z likewise (cells chosen at random among those large enough)
            force = {}
            cap = [s for _, s in cells5]
            for us in (yu, zu):
                mode = rng.choice(["one", "one", "two"])
                if mode == "one":
                    cand = [ci for ci in range(len(cells5)) if cap[ci] >= 4]
                    if cand:
                        ci = rng.choice(cand)
                        for u in us:
                            force[u] = ci
                        cap[ci] -= 4
                else:
                    half = sum(usize[u] for u in us[: max(1, len(us) // 2)])
                    cand = [ci for ci in range(len(cells5)) if cap[ci] >= 2]
                    if len(cand) >= 2 and half == 2:
                        c1, c2 = rng.sample(cand, 2)
                        for u in us[: max(1, len(us) // 2)]:
                            force[u] = c1
                        for u in us[max(1, len(us) // 2):]:
                            force[u] = c2
                        cap[c1] -= 2; cap[c2] -= 2
        a5 = fill(rng, units, usize, cells5, force)
        if a5 is None:
            a5 = fill(rng, units, usize, cells5, None)
        if a5 is None:
            return None
        seven = rng.choice([7, 7, 7, 7, 49, 1])
        res = {three: r3}
        r5 = [0] * 22; r7 = [0] * 22
        for ui, u in enumerate(units):
            for k in u:
                r5[k] = cells5[a5[ui]][0]
        res[m5] = r5
        if seven > 1:
            l7 = rng.choice(L7)
            digs = rng.sample(range(7), len(l7))
            cells7 = [(d, s) for d, s in zip(digs, l7)]
            a7 = fill(rng, units, usize, cells7, None)
            if a7 is None:
                pool = rng.sample(range(7), 2)
                for ui, u in enumerate(units):
                    d = rng.choice(pool)
                    for k in u:
                        r7[k] = d
            else:
                for ui, u in enumerate(units):
                    for k in u:
                        r7[k] = cells7[a7[ui]][0]
            if seven == 49:
                c = rng.randrange(7); r7 = [c + 7 * x for x in r7]
            res[seven] = r7
        if rng.random() < 0.3 and three == 3 and m5 == 5 and seven == 7:
            q = rng.choice([11, 13])
            l = rng.choice([(12,) + (1,) * 10, (10, 3) + (1,) * 9, (22,), (20, 2), (11, 11)]) if q == 11 else rng.choice([(10,) + (1,) * 12, (22,), (20, 2)])
            digs = rng.sample(range(q), len(l))
            aq = fill(rng, units, usize, [(d, s) for d, s in zip(digs, l)], None)
            if aq is not None:
                rq = [0] * 22
                for ui, u in enumerate(units):
                    for k in u:
                        rq[k] = digs[aq[ui]]
                res[q] = rq
        n = 1
        for q in res:
            n *= q
        B = []
        for k in range(22):
            x = 0
            for q in res:
                M = n // q
                x += res[q][k] * M * pow(M, -1, q)
            B.append(x % n)
        return B, n
    if fam == "T":
        # the 3-tree of a named multiset (deep), with new structures at 5 and 7
        base, n3 = rng.choice([(PLAN, 243), (T580, 81)])
        vals = sorted(set(base))
        units = [[k for k in range(22) if base[k] == v] for v in vals]
        usize = [len(u) for u in units]
        lst = rng.choice(list(N22B) + [(8, 4, 4, 4, 2), (6, 4, 4, 4, 4)])
        digs = rng.sample(range(5), 5)
        cells5 = [(d, s) for d, s in zip(digs, lst)]
        if rng.random() < 0.5:
            # keep the 5-structure of the named multiset
            a5 = None
        else:
            a5 = fill(rng, units, usize, cells5, None)
        l7 = rng.choice(L7[:10])
        digs7 = rng.sample(range(7), len(l7))
        a7 = fill(rng, units, usize, [(d, s) for d, s in zip(digs7, l7)], None) if rng.random() < 0.7 else None
        n = n3 * 35
        B = []
        for k in range(22):
            ui = next(i for i, u in enumerate(units) if k in u)
            r5 = cells5[a5[ui]][0] if a5 is not None else base[k] % 5
            r7 = digs7[a7[ui]] if a7 is not None else base[k] % 7
            x = 0
            for q, r in ((n3, base[k] % n3), (5, r5), (7, r7)):
                M = n // q
                x += r * M * pow(M, -1, q)
            B.append(x % n)
        return B, n

if __name__ == "__main__":
    seed = int(sys.argv[1]); budget = float(sys.argv[2]); fams = sys.argv[3].split(",")
    rng = random.Random(seed)
    stats = {f: {} for f in fams}
    t0 = time.time()
    if "named" in fams:
        st = stats["named"]
        for B, n in ((PLAN, 8505), (T580, 2835)):
            r = analyse(B, n, st)
            print("named", B, n, "row, S', III out, N':", r, flush=True)
        fams = [f for f in fams if f != "named"]
    cnt = 0; skipped = 0
    while fams and time.time() - t0 < budget:
        f = fams[cnt % len(fams)]
        cnt += 1
        g = gen(rng, f)
        if g is None:
            skipped += 1
            continue
        B, n = g
        r = analyse(B, n, stats[f])
        if r is None:
            skipped += 1
    print("seed", seed, "families", fams, "drawn", cnt, "skipped", skipped, "seconds", round(time.time() - t0, 1))
    for f in stats:
        print("family", f)
        for k, v in sorted(stats[f].items(), key=lambda t: str(t[0])):
            print("   ", k, ":", v)
    print("FAILURES:", len(fails))
    for x in fails[:40]:
        print("  ", x)
