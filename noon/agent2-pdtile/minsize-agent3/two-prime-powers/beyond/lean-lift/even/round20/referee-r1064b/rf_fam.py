# Referee's families at level 1 (Z_{3m}): exact counts and the clauses of Lemmas B, C, C' and of the two theorems.
import sys, time, random, itertools
import numpy as np
import rfcount as rc, rfan
mode = sys.argv[1]; secs = float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = random.Random(seed)
t0 = time.time(); fails = []; best = {}; ncheck = 0; kinds = {}
def crt(pairs):
    # pairs: list of (residue, modulus), pairwise coprime moduli
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
def comps(total, parts):
    if parts == 1: yield (total,); return
    for a in range(total + 1):
        for rest in comps(total - a, parts - 1): yield (a,) + rest
def note(r, B, n, extra=""):
    global ncheck
    ncheck += 1
    key0 = str(r.get("heavy"))
    kinds[key0] = kinds.get(key0, 0) + 1
    for q in ("S", "a", "b1", "b2", "W", "Wp", "NA", "NA2", "Np", "SuN", "out", "total", "IIIo", "IIIo_X"):
        if q in r:
            for key in ((q, "all"), (q, key0)):
                if key not in best or r[q] > best[key][0]: best[key] = (r[q], n, B, extra)
    if "N5A" in r and r["N5A"] == 0:
        for q in ("NA", "Wp", "S"):
            if q in r:
                key = (q, "N_5(A) empty")
                if key not in best or r[q] > best[key][0]: best[key] = (r[q], n, B, extra)
    if "S" in r and "Np" in r:
        key = ("S+N", key0); v = r["S"] + r["Np"]
        if key not in best or v > best[key][0]: best[key] = (v, n, B, extra)
        key = ("S+N", "all")
        if key not in best or v > best[key][0]: best[key] = (v, n, B, extra)
def report():
    print("mode", mode, "multisets checked:", ncheck, "seconds %.0f" % (time.time() - t0))
    print("by structure of 5:", dict(sorted(kinds.items())))
    for key in sorted(best): print(" ", key, best[key][0], "n =", best[key][1], best[key][2], best[key][3])
    print("FAILS:", len(fails))
    for f in fails[:40]: print("  FAIL", f)
    sys.stdout.flush()
def build(cells, m):
    # cells: list of (res3, residue mod m) per element
    return [crt([(c, 3), (r, m)]) for c, r in cells]

if mode in ("z15", "z15odd", "z15_1244"):
    want = (12, 4, 4) if mode == "z15_1244" else (10, 6, 4)
    seen = set(); types = []
    if mode == "z15":
        gen = ((tuple(2 * a for a in x), tuple(2 * a for a in y), tuple(2 * a for a in z)) for x in comps(5, 5) for y in comps(3, 5) for z in comps(2, 5))
    elif mode == "z15_1244":
        gen = ((tuple(2 * a for a in x), tuple(2 * a for a in y), tuple(2 * a for a in z)) for x in comps(6, 5) for y in comps(2, 5) for z in comps(2, 5))
    else:
        allx = list(comps(10, 5)); ally = list(comps(6, 5)); allz = list(comps(4, 5))
        def g():
            while True: yield (rng.choice(allx), rng.choice(ally), rng.choice(allz))
        gen = g()
    for kx, ky, kz in gen:
        if time.time() - t0 > secs: break
        cols = sorted(zip(kx, ky, kz))
        if want == (12, 4, 4): cols = min(cols, sorted((a, c, b) for a, b, c in cols))
        key = tuple(cols)
        if key in seen: continue
        seen.add(key)
        cells = []
        for t, (a, b, c) in enumerate(cols):
            cells += [(0, t)] * a + [(1, t)] * b + [(2, t)] * c
        B = build(cells, 5)
        r = rfan.analyse(B, 15, want, fails, mode)
        if r["split"] != want: continue
        if want == (10, 6, 4) and r["E"] != 26640: fails.append((mode, "|E|", B, 15))
        note(r, B, 15, "cols " + str(key))
    print("types seen:", len(seen), "exhausted:", time.time() - t0 <= secs)
elif mode == "h4":
    cols15 = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
    types = [c for c in itertools.combinations_with_replacement(cols15, 5) if sum(x[0] for x in c) == 10 and sum(x[1] for x in c) == 6]
    print("types under (4,4,4,4,4):", len(types)); sys.stdout.flush()
    pat7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    rounds = 0
    while time.time() - t0 < secs:
        for key in types:
            if time.time() - t0 > secs: break
            cells = []
            for t, (a, b, c) in enumerate(key):
                cells += [(0, t)] * a + [(1, t)] * b + [(2, t)] * c
            if rounds == 0:
                B = build(cells, 5); n = 15
            else:
                k = rounds % 3
                if k == 1: r7 = pat7[:]; rng.shuffle(r7)
                elif k == 2: r7 = [rng.randrange(7) for _ in range(20)]
                else:
                    r7 = [rng.randrange(3) for _ in range(20)]
                B = build([(c, crt([(t, 5), (r7[i], 7)])) for i, (c, t) in enumerate(cells)], 35); n = 105
            r = rfan.analyse(B, n, (10, 6, 4), fails, mode)
            assert r["heavy"] == (4, 4, 4, 4, 4)
            note(r, B, n, "type " + str(key))
        rounds += 1
    print("rounds over all types:", rounds)
elif mode == "n7":
    # T14's multiset on Z_385 with |N'| = 22 and N_5 empty (Remark N14'), and others of its kind: A = X u Z, every choice of Z
    A0 = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]
    NA, bsA, sA = rc.nprime(A0, 385)
    tA = np.nonzero(NA)[0]
    print("T14's multiset on Z_385: |N'(A)| =", len(tA), "first live level of 5:", rfan.live5(A0, 1), "bad at 5 outside F_0:", int((bsA[5] & (sA != 0)).sum()))
    from math import comb
    bestW = []
    for Zs in itertools.combinations(range(14), 4):
        tau = -sum(1 - 2 * ((tA >> k) & 1) for k in Zs)
        Wp = int(sum(comb(6, (6 + int(x)) // 2) + 1 for x in tau))
        bestW.append((Wp, Zs))
    bestW.sort(reverse=True)
    print("largest W+(A) over the 1001 choices of Z:", bestW[:5], "smallest:", bestW[-1]); sys.stdout.flush()
    if bestW[0][0] > 602: fails.append(("n7", "W+ > 602", A0, bestW[0]))
    # whole multisets: Z the best choices, Y six elements: copies of elements of A0 or random, on Z_1155
    trial = 0
    while time.time() - t0 < secs:
        Wp, Zs = bestW[trial % 30] if trial % 2 == 0 else rng.choice(bestW)
        Xs = [i for i in range(14) if i not in Zs]
        k = trial % 4
        if k == 0: Yv = [A0[i] for i in rng.sample(range(14), 6)]
        elif k == 1: Yv = [A0[i] for i in rng.sample(range(14), 3)] * 2
        elif k == 2: Yv = [A0[rng.randrange(14)] for _ in range(6)]
        else: Yv = [rng.randrange(385) for _ in range(6)]
        B = [crt([(0, 3), (A0[i], 385)]) for i in Xs] + [crt([(1, 3), (y, 385)]) for y in Yv] + [crt([(2, 3), (A0[i], 385)]) for i in Zs]
        r = rfan.analyse(B, 1155, (10, 6, 4), fails, mode)
        note(r, B, 1155, "Z " + str(Zs))
        trial += 1
elif mode == "rand105":
    # ten pairs on Z_105 / Z_525 / Z_735: heavy lists of 5 with random spread, residues modulo 7 from structures
    lists = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]
    pats7 = [[0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5, 6, 0, 1, 2], [0] * 10, [0, 0, 0, 1, 1, 2, 3, 4, 5, 6]]
    while time.time() - t0 < secs:
        s = rng.choice(lists)
        r5 = [t for t, k in enumerate(s) for _ in range(k // 2)]; rng.shuffle(r5)
        r3 = [0] * 5 + [1] * 3 + [2] * 2
        k = rng.randrange(4)
        if k == 0: r7 = rng.choice(pats7)[:]; rng.shuffle(r7)
        elif k == 1: r7 = [rng.randrange(7) for _ in range(10)]
        elif k == 2: r7 = [rng.randrange(2) for _ in range(10)]
        else: r7 = [0] * 10
        lev2 = rng.random() < 0.25
        if lev2:
            r25 = [3 + 5 * t for t in r5]; m = 175
            P = [crt([(r3[i], 3), (r25[i], 25), (r7[i], 7)]) for i in range(10)]
        else:
            m = 35; P = [crt([(r3[i], 3), (r5[i], 5), (r7[i], 7)]) for i in range(10)]
        B = [b for b in P for _ in (0, 1)]
        r = rfan.analyse(B, 3 * m, (10, 6, 4), fails, mode)
        note(r, B, 3 * m)
report()
