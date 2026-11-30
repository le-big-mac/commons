"""Referee r10b: the statements of the text (Statement O10+, Lemma III, Lemma W (1), (2), Theorem R with its cover,
and the numbers of T18's Lemma C18 (5), Lemma N18 (b), (c), (d) as used) against exact counts on multisets of eighteen
elements with first split (10,4,4).  Counter: cnt.py (mine).  Every assertion failure is printed and counted, not hidden.
usage: row.py gen SEED SECONDS n1,n2,...      row.py srch SEED SECONDS OBJ n      row.py named"""
import sys, time, random
import numpy as np
from cnt import divisors, bad_tab, signs, v3, split3

ROW10 = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0,
         (6, 3, 1): 24, (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
HEAVY = {(4, 4, 4, 4, 2): (544, 82), (6, 4, 4, 2, 2): (512, 122), (6, 6, 2, 2, 2): (482, 140),
         (8, 4, 2, 2, 2): (480, 130), (10, 2, 2, 2, 2): (484, 140)}
WT = {0: 6, 2: 4, 4: 1}
FAIL = []

def check(cond, what, B, n):
    if not cond:
        FAIL.append((what, n, list(B)))
        print("FAILURE:", what, n, list(B), flush=True)

def member(vec, R):
    R = R * R[:, :1]
    idx = ((R[:, 1:] < 0).astype(np.int64) << np.arange(R.shape[1] - 1)).sum(axis=1)
    return vec[idx]

def orr(t, keys, size):
    acc = np.zeros(size, dtype=bool)
    for d in keys: acc |= t[d]
    return acc

def five(X, n):
    """levels of 5: list over i >= 1 (5^i | n) of the list of groups, each the sorted sizes of its occupied subclasses"""
    out = []; i = 1
    while n % 5 ** i == 0:
        gr = {}
        for b in X: gr.setdefault(b % 5 ** (i - 1), {}).setdefault(b % 5 ** i, 0); gr[b % 5 ** (i - 1)][b % 5 ** i] += 1
        out.append([tuple(sorted(g.values(), reverse=True)) for g in gr.values()])
        i += 1
    return out

def first_live5(X, n):
    for i, groups in enumerate(five(X, n)):
        if any(len(g) == 5 for g in groups): return i + 1, groups
    return None, None

def heavy(B, n):
    for groups in five(B, n):
        if len(groups) == 1 and len(groups[0]) == 1: continue      # B in one class at this level
        if len(groups) == 1 and len(groups[0]) == 5 and groups[0] in HEAVY: return groups[0]
        return None
    return None

def wsum(Ael, n, p3free):
    """N'(A) (half table) and W(A) for the fourteen elements Ael = C then Y"""
    tA = bad_tab(Ael, n, p3free)
    NpA = orr(tA, p3free, 1 << 13) & ~tA[1]
    S14 = signs(14)
    tau = np.abs(S14[:, 10:].sum(axis=1))
    w = np.array([WT[int(x)] for x in tau])
    W = 2 * int(w[NpA].sum())
    eq14 = np.zeros(1 << 13, dtype=bool); eq14[0] = True
    Wo = 2 * int(w[NpA & ~eq14].sum())
    return tA, NpA, W, Wo

def analyse(B, n):
    j0, cls = split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (10, 4, 4): return None
    C, Y, Z = cls
    S = signs(18); size = 1 << 17
    divs = divisors(n); p3free = [d for d in divs if d % 3]
    t = bad_tab(B, n)
    F0 = t[1]; Bad = orr(t, divs, size); N = orr(t, p3free, size); Np = N & ~F0
    II = orr(t, [d for d in divs if v3(d) == j0], size); III = orr(t, [d for d in divs if v3(d) > j0], size)
    sC = S[:, C].sum(axis=1); sY = S[:, Y].sum(axis=1); sZ = S[:, Z].sum(axis=1)
    eq = (sC == sY) & (sY == sZ)
    E = eq & (sC != 0); Sp = II & ~F0 & ~eq; IIIo = III & ~F0 & ~Np
    r = {}
    # Lemma T and the cover of Theorem R
    check(not (Bad & ~F0 & ~(Np | II | III)).any(), "Lemma T cover", B, n)
    check(not (Bad & ~F0 & ~(E | Sp | IIIo | Np)).any(), "Theorem R cover", B, n)
    check(2 * int(E.sum()) == 6960, "|E| = 6960", B, n)
    r["EinII"] = not (E & ~II).any()
    check(r["EinII"], "E inside II (not claimed; used for 'attained')", B, n)
    # Statement O10+ and Lemma III
    Cel = [B[i] for i in C]
    jC, clC = split3(Cel, n)
    tC = bad_tab(Cel, n)
    if jC is None: Ostar = np.zeros(1 << 9, dtype=bool); splitC = (10,)
    else:
        Ostar = orr(tC, [d for d in divs if v3(d) >= jC], 1 << 9) & ~tC[1]; splitC = tuple(len(c) for c in clC)
    r["O"] = 2 * int(Ostar.sum()); r["splitC"] = splitC; r["jC"] = jC; r["j0"] = j0
    check(r["O"] <= ROW10[splitC], "O10+ row number", B, n); check(r["O"] <= 38, "O10+ 38", B, n)
    idx = np.nonzero(IIIo)[0]
    if len(idx):
        check(not (sY[idx] != 0).any() and not (sZ[idx] != 0).any(), "Lemma III: sums of Y, Z are 0", B, n)
        check(member(Ostar, S[idx][:, C]).all(), "Lemma III: part on C in O*(C)", B, n)
    r["IIIo"] = 2 * int(IIIo.sum()); r["III"] = 2 * int((III & ~F0).sum())
    check(r["IIIo"] <= 1368, "Lemma III 1368", B, n)
    check(r["IIIo"] <= 36 * r["O"], "Lemma III 36*|O*(C)|", B, n)
    # Lemma W
    Yel = [B[i] for i in Y]; Zel = [B[i] for i in Z]
    tA, NpA, W1, Wo1 = wsum(Cel + Yel, n, p3free); tA2, NpA2, W2, Wo2 = wsum(Cel + Zel, n, p3free)
    r["S"] = 2 * int(Sp.sum()); r["N"] = 2 * int(Np.sum()); r["W"] = (W1, W2)
    idx = np.nonzero(Sp)[0]
    if len(idx):
        check(not (sY[idx] != sZ[idx]).any(), "Lemma W (1): sum Y = sum Z", B, n)
        check(not (sC[idx] == sY[idx]).any(), "Lemma W (1): sum C differs", B, n)
        check(member(NpA, np.concatenate([S[idx][:, C], -S[idx][:, Y]], axis=1)).all(), "Lemma W (1): eta in N'(A)", B, n)
        check(member(NpA2, np.concatenate([S[idx][:, C], -S[idx][:, Z]], axis=1)).all(), "Lemma W (1): eta' in N'(A')", B, n)
    check(r["S"] <= W1 and r["S"] <= W2, "Lemma W (1): |S'| <= W", B, n)
    for (Ael, tAx, Wx, Wox) in ((Cel + Yel, tA, W1, Wo1), (Cel + Zel, tA2, W2, Wo2)):
        check(Wx <= 170 and Wox <= 168, "Lemma W (2): W <= 170", Ael, n)
        i1, groups = first_live5(Ael, n)
        n5A = 0 if i1 is None else 2 * int((tAx[5 ** i1] & ~tAx[1]).sum())
        if i1 is not None and groups == [(4, 4, 2, 2, 2)]: check(Wx <= 130, "Lemma W (2): 130", Ael, n)
        elif i1 is not None and groups == [(6, 2, 2, 2, 2)]: check(Wx <= 140, "Lemma W (2): 140", Ael, n)
        elif n5A > 0: check(Wx <= 122, "Lemma W (2): 122", Ael, n)
        r.setdefault("Wkind", []).append((n5A, Wx))
    # Theorem R
    n5 = 2 * int((orr(t, [d for d in divs if d > 1 and 5 ** 20 % d == 0], size) & ~F0).sum())
    r["n5"] = n5; hv = heavy(B, n); r["heavy"] = hv
    if n5 <= 256:
        check(hv is None, "heavy but at most 256 at powers of 5", B, n)
        check(r["N"] <= 456, "N18 (c),(d): 456", B, n); check(r["S"] <= 170, "S' <= 170", B, n)
        r["case"] = "other"
    else:
        check(hv is not None, "C18 (5): more than 256 but not heavy", B, n)
        if hv is not None:
            check(r["N"] <= HEAVY[hv][0], "N18 (b)", B, n); check(r["S"] <= HEAVY[hv][1], "Lemma S", B, n)
        r["case"] = str(hv)
    check(r["S"] + r["N"] <= 634, "Theorem R: 634", B, n)
    r["SuN"] = 2 * int((Sp | Np).sum())
    r["out"] = 2 * int((Bad & ~F0).sum()); r["bad"] = 2 * int(Bad.sum())
    check(r["out"] <= 8962, "Theorem R: 8962", B, n)
    # the referee's sharper statements (part E of the report), asserted from the second round of runs on
    SH = {(4, 4, 4, 4, 2): 34, (6, 4, 4, 2, 2): 66, (6, 6, 2, 2, 2): 74, (8, 4, 2, 2, 2): 130, (10, 2, 2, 2, 2): 140}
    if hv is not None:
        check(r["S"] <= SH[hv], "E: sharper |S'| by structure", B, n)
        check(r["SuN"] <= 610, "E: |S' u N'| <= 610 under a heavy structure", B, n)
        if hv == (10, 2, 2, 2, 2): check(r["SuN"] <= 552, "E: 552 under (10,2,2,2,2)", B, n)
    else:
        check(r["N"] <= 428, "E: T18's Remark N18' (ii): 428", B, n)
    check(max(W1, W2) <= 140, "E: W <= 140 (with T14's Remark N14')", B, n)
    check(r["out"] <= 8938, "E: 8938", B, n)
    return r

# ---------- building multisets ----------
def ppowers(n):
    out = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            out.append((p, q))
        p += 2
    return out

def crt(res, n, pps):
    x = 0
    for (p, q) in pps:
        m = n // q; x += res[q] * m * pow(m, -1, q)
    return x % n

def digits_to(dg, p):
    return sum(d * p ** i for i, d in enumerate(dg))

def spread(units, levels, rng, pstay):
    """3-adic digits below the class digit for a list of unit indices: dict unit -> list of digits"""
    out = {u: [] for u in units}
    def rec(us, lv):
        if lv == 0 or not us: return
        if len(us) == 1 or rng.random() < pstay:
            dgt = rng.randrange(3)
            for u in us: out[u].append(dgt)
            rec(us, lv - 1); return
        parts = [[], [], []]
        us2 = us[:]; rng.shuffle(us2)
        pat = rng.choice(["311", "221", "rand", "21", "rand"])
        if pat == "311" and len(us2) >= 3: parts = [us2[:-2], [us2[-2]], [us2[-1]]]
        elif pat == "221" and len(us2) >= 3:
            k = (len(us2) + 1) // 3; parts = [us2[:k], us2[k:2 * k], us2[2 * k:]]
        elif pat == "21": parts = [us2[:-1], [us2[-1]], []]
        else:
            for u in us2: parts[rng.randrange(3)].append(u)
        rng.shuffle(parts)
        for dgt, part in enumerate(parts):
            for u in part: out[u].append(dgt)
            rec(part, lv - 1)
    rec(list(units), levels)
    return out

T5 = [(2, 2, 2, 2, 1), (3, 2, 2, 1, 1), (3, 3, 1, 1, 1), (4, 2, 1, 1, 1), (5, 1, 1, 1, 1)]

def template_digits(nu, p, rng):
    """one digit modulo p for each of nu units"""
    r = rng.random()
    if p == 5 and r < 0.7:
        tpl = rng.choice(T5); lab = [c for c, k in enumerate(tpl) for _ in range(k)]
    elif p == 7 and r < 0.5:
        lab = [0, 0, 1, 1, 2, 3, 4, 5, 6]
    elif r < 0.85:
        k = rng.randrange(2, min(p, 7) + 1); lab = [rng.randrange(k) for _ in range(nu)]
    else:
        lab = [0] * nu
    lab = (lab + [rng.randrange(p) for _ in range(nu)])[:nu]
    rng.shuffle(lab); perm = list(range(p)); rng.shuffle(perm)
    return [perm[x] for x in lab]

def build(n, rng):
    pps = ppowers(n); a = v3(n)
    # units: (class, multiplicity); nine pairs, some broken
    units = [("C", 2)] * 5 + [("Y", 2)] * 2 + [("Z", 2)] * 2
    if rng.random() < 0.3: units = [("C", 1)] * 10 + [("Y", 2)] * 2 + [("Z", 2)] * 2      # odd 3-splits of the class of ten
    cl3 = [0, 1, 2]; rng.shuffle(cl3); cdig = dict(zip("CYZ", cl3))
    j0 = 2 if (a >= 3 and rng.random() < 0.2) else 1
    lev = a - j0
    res = [dict() for _ in units]
    dC = spread([i for i, u in enumerate(units) if u[0] == "C"], lev, rng, rng.choice([0.1, 0.3, 0.6]))
    dd = dict(dC)
    for c in "YZ":
        us = [i for i, u in enumerate(units) if u[0] == c]; r = rng.random()
        dd.update(spread(us, lev, rng, 1.0 if r < 0.55 else (0.7 if r < 0.85 else 0.2)))
    pre = [rng.randrange(3)] * (j0 - 1)
    for i, u in enumerate(units):
        res[i][3 ** a] = digits_to(pre + [cdig[u[0]]] + dd[i], 3)
    for (p, q) in pps:
        if p == 3: continue
        k = 0
        while p ** k < q: k += 1
        cols = []
        for lv in range(k):
            if k == 2 and lv == 0 and rng.random() < 0.4: cols.append([0] * len(units))
            elif lv >= 1 and rng.random() < 0.5: cols.append([0] * len(units))
            else: cols.append(template_digits(len(units), p, rng))
        for i in range(len(units)): res[i][q] = digits_to([cols[lv][i] for lv in range(k)], p)
    elems = []
    for i, u in enumerate(units):
        for _ in range(u[1]): elems.append(dict(res[i]))
    # break some pairs: redraw one component of one element (the class digit of 3 is kept)
    nb = rng.choice([0, 0, 0, 1, 1, 2, 4])
    for _ in range(nb):
        e = rng.choice(elems); (p, q) = rng.choice(pps)
        if p == 3:
            if a > j0:
                low = e[q] % 3 ** j0; e[q] = low + 3 ** j0 * rng.randrange(3 ** (a - j0))
        else:
            e[q] = rng.choice(elems)[q] if rng.random() < 0.5 else rng.randrange(q)
    return sorted(crt(e, n, pps) for e in elems)

def summary(stats):
    for key in sorted(stats):
        s = stats[key]
        print("  %-18s %5d multisets; largest met: S' %d, W %d, N' %d, S'+N' %d, |S' u N'| %d, III outside N' %d, O*(C) %d, Bad outside F_0 %d"
              % (key, s["k"], s["S"], s["W"], s["N"], s["SN"], s["SuN"], s["IIIo"], s["O"], s["out"]), flush=True)

def note(stats, r, extra):
    s = stats.setdefault(r["case"], dict(k=0, S=0, W=0, N=0, SN=0, SuN=0, IIIo=0, O=0, out=0))
    s["k"] += 1
    for a, b in (("S", r["S"]), ("W", max(r["W"])), ("N", r["N"]), ("SN", r["S"] + r["N"]), ("SuN", r["SuN"]),
                 ("IIIo", r["IIIo"]), ("O", r["O"]), ("out", r["out"])):
        if b > s[a]: s[a] = b
    e = extra
    e["splitC"][r["splitC"]] = max(e["splitC"].get(r["splitC"], -1), r["O"])
    e["splitCn"][r["splitC"]] = e["splitCn"].get(r["splitC"], 0) + 1
    key = (r["j0"], r["jC"]); e["lev"][key] = max(e["lev"].get(key, -1), r["IIIo"]); e["levn"][key] = e["levn"].get(key, 0) + 1
    for (n5A, Wx) in r["Wkind"]:
        kk = "N_5(A) empty" if n5A == 0 else "N_5(A) not empty"
        e["W"][kk] = max(e["W"].get(kk, -1), Wx)
    if r["n5"] <= 256: e["N256"] = max(e["N256"], r["N"])
    if not r["EinII"]: e["EnotII"] += 1

def main():
    mode = sys.argv[1]
    stats = {}; extra = dict(splitC={}, splitCn={}, lev={}, levn={}, W={}, N256=0, EnotII=0)
    if mode == "named":
        for name, n, B in (("the third referee's best", 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
                           ("the author's search best", 2835, [245, 252, 252, 326, 730, 730, 894, 894, 1460, 1464, 1539, 1946, 2188, 2188, 2598, 2673, 2691, 2691]),
                           ("the author's tree best", 945, [18, 18, 82, 82, 114, 114, 171, 171, 489, 489, 540, 540, 812, 812, 812, 812, 892, 892])):
            r = analyse(B, n); print(name, n, B); print("  ", r)
        print("failures:", len(FAIL)); return
    seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    if mode == "gen":
        mods = [int(x) for x in sys.argv[4].split(",")]; bymod = {}; skipped = 0; best = None
        while time.time() - t0 < secs:
            n = rng.choice(mods); B = build(n, rng); r = analyse(B, n)
            if r is None: skipped += 1; continue
            bymod[n] = bymod.get(n, 0) + 1; note(stats, r, extra)
            if best is None or r["out"] > best[0]: best = (r["out"], n, B, {k: r[k] for k in ("S", "N", "IIIo", "O", "case", "splitC", "j0", "jC")})
        print("gen: seed %d, %.0f seconds; multisets with first split (10,4,4) counted: %d (skipped, another split: %d); by modulus: %s"
              % (seed, secs, sum(bymod.values()), skipped, sorted(bymod.items())))
        summary(stats); print("  largest Bad outside F_0:", best)
    elif mode == "srch":
        obj = sys.argv[4]; n = int(sys.argv[5]); pps = ppowers(n); a = v3(n)
        def val(r):
            if obj == "bad": return r["out"]
            if obj == "osn": return (r["S"] + r["N"]) if r["case"] == "other" else -1      # the case "at most 256 at powers of 5" alone
            if obj == "sn": return r["S"] + r["N"]
            if obj == "sun": return r["SuN"] + r["IIIo"]
            if obj == "w": return max(r["W"]) * 10 + r["S"]
            if obj == "s": return r["S"] * 10 + max(r["W"])
        counted = 0; starts = 0; best = None
        while time.time() - t0 < secs:
            starts += 1
            if obj == "bad" and n == 2835 and starts % 3 == 1:
                B = [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]
            else: B = build(n, rng)
            r = analyse(B, n)
            if r is None: continue
            counted += 1; note(stats, r, extra); cur = val(r); stale = 0
            if best is None or cur > best[0]: best = (cur, n, B, {k: r[k] for k in ("S", "N", "IIIo", "O", "case", "out", "W")})
            while stale < 60 and time.time() - t0 < secs:
                B2 = list(B); k = rng.randrange(18); (p, q) = rng.choice(pps)
                same = [i for i in range(18) if B[i] == B[k]] if rng.random() < 0.7 else [k]
                if p == 3:
                    if a < 2: continue
                    newr = rng.choice(B) % q if rng.random() < 0.5 else rng.randrange(q)
                    newr = newr - (newr % 3) + (B[k] % 3)
                else:
                    newr = rng.choice(B) % q if rng.random() < 0.5 else rng.randrange(q)
                for i in same:
                    e = {qq: B[i] % qq for (pp, qq) in pps}; e[q] = newr; B2[i] = crt(e, n, pps)
                B2.sort()
                if B2 == B: continue
                r2 = analyse(B2, n)
                if r2 is None: continue
                counted += 1; note(stats, r2, extra); v2 = val(r2)
                if v2 >= cur:
                    stale = 0 if v2 > cur else stale + 1
                    B, cur = B2, v2
                    if cur > best[0]: best = (cur, n, B, {k: r2[k] for k in ("S", "N", "IIIo", "O", "case", "out", "W")})
                else: stale += 1
        print("srch: seed %d, %.0f seconds, objective %s, Z_%d: %d starts, %d exact counts" % (seed, secs, obj, n, starts, counted))
        summary(stats); print("  best:", best)
    print("  O*(C) by the 3-split of C (multisets; largest met; the row): " + ", ".join("%s: %d; %d; %d" % (k, extra["splitCn"][k], extra["splitC"][k], ROW10[k]) for k in sorted(extra["splitC"], reverse=True)))
    print("  by (split level of B, split level of C) (multisets; largest III outside N'): " + ", ".join("%s: %d; %d" % (k, extra["levn"][k], extra["lev"][k]) for k in sorted(extra["lev"], key=str)))
    print("  largest W(A) met:", extra["W"], "; largest N' met with at most 256 at powers of 5:", extra["N256"], "; E not inside II:", extra["EnotII"])
    print("failures:", len(FAIL))
    for f in FAIL[:10]: print("  ", f)

if __name__ == "__main__": main()
