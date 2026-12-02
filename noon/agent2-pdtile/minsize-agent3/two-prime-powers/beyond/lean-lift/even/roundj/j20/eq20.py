# Role J20, part 3 (equality): the necessary conditions of R16a's Remarks R20'' and R20''' looked up on the two
# multisets with 219190 that I counted (the box's and the brief's of round20).  A look at two multisets, no proof.
import json, numpy as np, math
import cnt20

c = json.load(open("count20.json"))
for r in c[:2]:
    B, n = r["list"], r["n"]
    m = len(B)
    split, j0, parts = cnt20.first_split(B, n)
    C, P, P2 = parts
    assert split == (16, 2, 2)
    Cel = [B[t] for t in C]
    # the class of sixteen in its own 3-tree
    spC, jC, _ = cnt20.first_split(Cel, n)
    # the structure of 5 and of 7
    lev5 = cnt20.full_group_levels(B, n, 5)
    lev7 = cnt20.full_group_levels(B, n, 7)
    i5 = [i for i, s in lev5 if s == (4, 4, 4, 4, 4)]
    pp = [B[t] for t in P + P2]
    one5 = [len({x % (5 ** i) for x in pp}) == 1 for i in i5]
    i7 = [i for i, s in lev7 if s == (4, 4, 4, 2, 2, 2, 2)]
    one7 = [len({x % (7 ** i) for x in pp}) == 1 and cnt20.classes_at(B, 7 ** i)[0] == 4 and
            sum(1 for x in B if x % (7 ** i) == pp[0] % (7 ** i)) == 4 for i in i7]
    A = [B[t] for t in C + P]
    A2 = [B[t] for t in C + P2]
    a7 = [cnt20.classes_at(A, 7 ** i) for i in i7]
    a27 = [cnt20.classes_at(A2, 7 ** i) for i in i7]
    # S = S' outside N'(B);  X_W = the number of parts on C of the signings of W = III outside F_0 and N'(B)
    ds, bm = cnt20.bad_masks(B, n)
    f0 = bm[1]
    N = np.zeros(1 << m, dtype=bool); II = N.copy(); III = N.copy()
    for d in ds:
        k = cnt20.v3(d)
        if k == 0: N |= bm[d]
        elif k == j0: II |= bm[d]
        elif k > j0: III |= bm[d]
    Np = N & ~f0
    W = III & ~f0 & ~Np
    idx = np.nonzero(W)[0]
    maskC = sum(1 << t for t in C)
    XW = len(set((idx & maskC).tolist()))
    print("==", r["label"])
    print("   first split %s at level %s; the class of sixteen has 3-split %s at level %s" % (split, j0, spC, jC))
    print("   one full group (4,4,4,4,4) at the levels %s of 5; the two classes of two together lie in one class there: %s" % (i5, one5))
    print("   one full group (4,4,4,2,2,2,2) at the levels %s of 7; the two classes of two together are one of its classes of four: %s" % (i7, one7))
    print("   the sixteen with either class of two, modulo that power of 7: %s and %s" % (a7, a27))
    print("   |N'(B)| = %d; |S| = %d; |W| = %d; X_W = %d; 4*X_W = %d" % (r["Nprime"], r["Sprime_notN"], int(W.sum()), XW, 4 * XW))
    assert spC == (6, 6, 4) and all(one5) and all(one7) and r["Nprime"] == 2178 and r["Sprime_notN"] == 544 and XW == 2208
print("ASSERTED on both: the class of sixteen parts as (6,6,4); the two classes of two together are one class modulo 5 "
      "and one of the classes of four modulo 7; |N'(B)| = 2178, |S| = 544, X_W = 2208")


# ------------------------------------------------------------------ added after the referees' reports
# (referee j20b's line on the modulus) the split levels of the two classes of six of the class of sixteen
print()
print("added after the reports: the levels of 3 of the two multisets with 219190")
for r in c[:2]:
    B, n = r["list"], r["n"]
    split, j0, parts = cnt20.first_split(B, n)
    Cel = [B[t] for t in parts[0]]
    spC, jC, partsC = cnt20.first_split(Cel, n)
    six = [[Cel[t] for t in pc] for pc in partsC if len(pc) == 6]
    lev = []
    for K in six:
        spK, jK, _ = cnt20.first_split(K, n)
        lev.append((spK, jK))
    four = [[Cel[t] for t in pc] for pc in partsC if len(pc) == 4][0]
    spF, jF, _ = cnt20.first_split(four, n)
    levels = sorted({j0, jC} | {j for _, j in lev if j is not None})
    v3n = 0
    while n % 3 ** (v3n + 1) == 0:
        v3n += 1
    print("   %s: first split at level %d; the sixteen part as %s at level %d; the two classes of six part as %s at level %s and "
          "as %s at level %s; the class of four: %s; levels of 3 that carry a split: %s; 3^%d divides the modulus %d = 3^%d * %d"
          % (r["label"][:22], j0, spC, jC, lev[0][0], lev[0][1], lev[1][0], lev[1][1], spF, levels, max(levels), n, v3n, n // 3 ** v3n))
    assert lev[0][1] is not None and lev[1][1] is not None and lev[0][1] != lev[1][1] and len(levels) == 4
print("ASSERTED on both: the two classes of six both part, at different levels, and four levels of 3 carry a split; "
      "81 * 5 * 7 = %d" % (81 * 5 * 7))
