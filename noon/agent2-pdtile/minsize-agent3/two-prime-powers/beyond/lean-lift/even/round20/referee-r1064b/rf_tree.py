# Referee's whole multisets with deep 3-trees: the totals of the two rows, exact counts.
import sys, time, random, itertools
import rfcount as rc, rfan
mode = sys.argv[1]; secs = float(sys.argv[2]); rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 5)
fails = []; t0 = time.time(); rows = []
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
def lift(P, n1, trees, pw):
    # P: ten pair values on Z_n1 (n1 = 3m); trees: for each class residue c a list of residues modulo pw (all = c mod 3), one per pair
    m = n1 // 3
    byc = {}
    for b in P: byc.setdefault(b % 3, []).append(b)
    out = []
    for c, bs in byc.items():
        tr = trees[len(bs)]
        for b, t in zip(bs, tr):
            v = crt([((c + 3 * t) % pw, pw), (b % m, m)])
            out += [v, v]
    return out, pw * m
if mode == "tree1064":
    seeds = [
     (525, [10, 20, 55, 249, 252, 365, 366, 400, 423, 474]),
     (15, [10, 10, 10, 5, 5, 6, 12, 3, 9, 9]),
     (15, [0, 6, 12, 3, 9, 4, 4, 4, 14, 14]),
     (15, [10, 5, 1, 1, 11, 12, 3, 3, 9, 9]),
     (15, [0, 5, 6, 11, 12, 7, 3, 13, 9, 4]),
    ]
    extra = [x for x in sys.argv[4:]]
    for x in extra:
        a, b = x.split(":"); seeds.append((int(a), [int(t) for t in b.split(",")]))
    # trees by number of pairs in the class: 5 pairs: ((2,2,2),2,2) at 9 and 27; 3 pairs: (2,2,2) at 81 (or at 9); 2 pairs: together
    variants = [{5: [0, 3, 6, 1, 2], 3: [0, 9, 18], 2: [0, 0]}, {5: [0, 3, 6, 1, 2], 3: [0, 1, 2], 2: [0, 0]}, {5: [0, 9, 18, 1, 2], 3: [0, 3, 6], 2: [0, 0]}]
    for n1, P in seeds:
        byc = {}
        for b in P: byc.setdefault(b % 3, []).append(b)
        big = [c for c in byc if len(byc[c]) == 5]
        if len(big) != 1 or sorted(len(v) for v in byc.values()) != [2, 3, 5]: print("seed not (10,6,4):", n1, P); continue
        X = byc[big[0]]
        for vi, var in enumerate(variants):
            for perm in itertools.combinations(range(5), 2):
                if time.time() - t0 > secs: break
                order = [X[i] for i in range(5) if i not in perm] + [X[i] for i in perm]
                P2 = order + [b for b in P if b % 3 != big[0]]
                B, n = lift(P2, n1, var, 81)
                r = rfan.analyse(B, n, (10, 6, 4), fails, mode)
                rows.append((r["out"], r["total"], r["E"], r["IIIo"], r["S"], r["Np"], r["SuN"], r["heavy"], n, vi, B))
    rows.sort(reverse=True)
    print("multisets:", len(rows), "seconds %.0f" % (time.time() - t0))
    for row in rows[:6]: print("  out, total, E, III°, S', N', S'uN', heavy, n, variant, B:", row)
    print("largest total:", max(r[1] for r in rows), "; largest outside F_0:", max(r[0] for r in rows), "(text: at most 34422)")
elif mode == "tree1244":
    named = [("the brief's (12,4,4)", [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533], 2835)]
    for name, B, n in named:
        r = rfan.analyse(B, n, (12, 4, 4), fails, mode)
        print(name, r); sys.stdout.flush()
        rows.append((r["out"], r["total"], r["IIIo"], r["IIIo_X"], r["S"], r["W"], r["Np"], n, B))
    # T12's class of twelve (two elements at each of 5, 22, 26, 27, 29, 38 on Z_45), three times, on Z_135 and Z_945; Y, Z one element four times
    T12 = [5, 22, 26, 27, 29, 38]
    for y5 in range(5):
        for z5 in range(5):
            X = [(3 * b) % 135 for b in T12 for _ in (0, 1)]
            y = crt([(1, 27), (y5, 5)]); z = crt([(2, 27), (z5, 5)])
            B = X + [y] * 4 + [z] * 4
            r = rfan.analyse(B, 135, (12, 4, 4), fails, mode)
            rows.append((r["out"], r["total"], r["IIIo"], r["IIIo_X"], r["S"], r["W"], r["Np"], 135, B))
    while time.time() - t0 < secs:
        X = [crt([((3 * b) % 135, 135), (rng.randrange(7), 7)]) for b in T12 for _ in (0, 1)]
        if rng.random() < 0.5:
            y = crt([(1 + 3 * rng.randrange(9), 27), (rng.randrange(5), 5), (rng.randrange(7), 7)]); z = crt([(2 + 3 * rng.randrange(9), 27), (rng.randrange(5), 5), (rng.randrange(7), 7)])
            B = X + [y] * 4 + [z] * 4
        else:
            ys = [crt([(1 + 3 * rng.randrange(3), 27), (rng.randrange(5), 5), (rng.randrange(7), 7)]) for _ in (0, 1)]
            zs = [crt([(2 + 3 * rng.randrange(3), 27), (rng.randrange(5), 5), (rng.randrange(7), 7)]) for _ in (0, 1)]
            B = X + ys * 2 + zs * 2
        r = rfan.analyse(B, 945, (12, 4, 4), fails, mode)
        if r["split"] == (12, 4, 4): rows.append((r["out"], r["total"], r["IIIo"], r["IIIo_X"], r["S"], r["W"], r["Np"], 945, B))
    print("multisets:", len(rows), "seconds %.0f" % (time.time() - t0))
    for q, name in ((0, "outside F_0 (text: 34374)"), (2, "III° (text: 5256)"), (3, "parts on X of III° (text: 146)"), (4, "S' (text: 708)"), (5, "W(A) (text: 708)"), (6, "N'(B)")):
        best = max(rows, key=lambda r: r[q]); print("  largest", name, ":", best[q], "; the row:", best)
print("FAILS:", len(fails))
for f in fails[:30]: print("  FAIL", f)
