# Referee's tests of Theorem 3 (every line and every step), Lemma 7, Lemma 3; exact, all signings.
import sys, time, random
import numpy as np
from fractions import Fraction as F
from rk import powtable, allsums, divisors, popcount, normal_form, dtype_of
_rng = np.random.default_rng(777)
def ex_const(D, d, coef=None):
    """over the 2^(r-1) signings with first sign +: (exists, constant) for sum coef_b eps_b x^b mod Phi_d;
    exists = all non-constant coordinates vanish (exact)."""
    r = len(D); T = powtable(d); rows = T[[b % d for b in D], :].copy()
    if coef is not None: rows *= np.array(coef, dtype=np.int64)[:, None]
    const = allsums(rows[:, 0].copy())
    if T.shape[1] <= 1: return np.ones(len(const), dtype=bool), const
    w = _rng.integers(1, 1 << 20, size=T.shape[1]-1)
    h = allsums(rows[:, 1:] @ w)
    cand = np.nonzero(h == 0)[0]
    ex = np.zeros(len(const), dtype=bool)
    if len(cand):
        signs = np.ones((len(cand), r), dtype=np.int64)
        for k in range(1, r): signs[:, k] = 1 - 2*((cand >> (k-1)) & 1)
        ok = ~(signs @ rows[:, 1:]).any(axis=1)
        ex[cand[ok]] = True
    return ex, const
SIG0 = F(14671, 10**6); KBAR = F(1248953, 10**6); L5 = F(172351, 10**6); R1 = F(86204, 10**6)
SBAR = F(1, 2) + SIG0; K1 = L5 + SBAR; B7 = F(905, 4096); S1C = F(82285, 10**6)
def case_of(D, L):
    t, Dn, Ln = dtype_of(D, L)
    if t in ("no3", "EE"): return t, Dn, Ln
    n1 = sum(1 for b in Dn if b % 3 == 1); n2 = sum(1 for b in Dn if b % 3 == 2)
    if t == "beta":
        n = n1 + n2
        if n == 1: c = "beta:1"
        elif n == 2: c = "beta:2"
        elif n == 4: c = "beta:4"
        elif n % 2 == 0: c = "beta:even>=6"
        elif n == 3: c = "beta:3"
        elif n == 5: c = "beta:5"
        else: c = "beta:odd>=7"
    elif t == "OO":
        a, b = sorted((n1, n2))
        if a == 1: c = "OO:single"
        elif (a, b) == (3, 3): c = "OO:33"
        elif (a, b) == (3, 5): c = "OO:35"
        elif (a, b) == (5, 5): c = "OO:55"
        elif a in (3, 5): c = "OO:3or5,>=7"
        else: c = "OO:>=7,>=7"
    else:
        o = n1 if n1 % 2 else n2
        c = "mixed:1" if o == 1 else "mixed:3" if o == 3 else "mixed:5" if o == 5 else "mixed:>=7"
    return c, Dn, Ln
# bounds: (K_same - 1 bound of the table with kappa_1, bound for E N2, bound for P(F nonempty))
BOUND = {
 "beta:1": (SIG0, F(0), F(0)),
 "beta:2": (SIG0 + (KBAR-1)/2, (KBAR-1)/2, F(1, 2)),
 "beta:4": (SIG0 + F(3, 8)*(KBAR-1), F(3, 8)*(KBAR-1), F(3, 8)),
 "beta:even>=6": (F(17, 192) + S1C, None, F(3, 8)),
 "beta:3": (SIG0 + SBAR/4, SBAR/4, F(1, 4)),
 "beta:5": (SIG0 + K1/16 + 3*SBAR/16, K1/16 + 3*SBAR/16, F(1, 4)),
 "beta:odd>=7": (SIG0 + B7*K1, B7*K1, B7),
 "OO:single": (SIG0 + R1, F(0), F(0)),
 "OO:33": (SIG0 + R1 + (KBAR - F(1, 2))/16, (KBAR - F(1, 2))/16, F(1, 16)),
 "OO:35": (SIG0 + R1 + 3*KBAR/64, 3*KBAR/64, F(3, 64)),
 "OO:55": (SIG0 + R1 + 13*KBAR/256, 13*KBAR/256, F(13, 256)),
 "OO:3or5,>=7": (SIG0 + R1 + B7*KBAR/4, B7*KBAR/4, B7/4),
 "OO:>=7,>=7": (SIG0 + R1 + B7*B7*KBAR, B7*B7*KBAR, B7*B7),
 "mixed:1": (SIG0 + R1, F(0), F(0)),
 "mixed:3": (SIG0 + R1 + SBAR/8, SBAR/8, F(1, 8)),
 "mixed:5": (SIG0 + R1 + (K1/16 + 3*SBAR/16)/2, (K1/16 + 3*SBAR/16)/2, F(1, 8)),
 "mixed:>=7": (SIG0 + R1 + B7*K1/2, B7*K1/2, B7/2),
}
def bit(v, r): return (np.uint64(1) << (v + r).astype(np.uint64))
def analyse(D, L):
    """D in normal form with 3 | L (or 3 does not divide L). Exact numbers."""
    r = len(D); n = 1 << (r-1)
    same = np.uint64(0); other = np.uint64(0)
    for v in range(-r, r+1):
        if (v - r) % 2 == 0: same |= np.uint64(1) << np.uint64(v + r)
        else: other |= np.uint64(1) << np.uint64(v + r)
    mM = np.zeros(n, dtype=np.uint64); m3 = np.zeros(n, dtype=np.uint64); m9 = np.zeros(n, dtype=np.uint64)
    v1bit = None
    c1 = [1 if b % 3 == 1 else 0 for b in D]; c2 = [1 if b % 3 == 2 else 0 for b in D]
    Fne = np.zeros(n, dtype=bool)
    for d in divisors(L):
        ex, const = ex_const(D, d)
        v = -const
        tgt = mM if d % 3 else (m3 if d % 9 else m9)
        if ex.any(): tgt[ex] |= bit(v[ex], r)
        if d == 1: v1bit = bit(v, r)
        if d % 9 == 0:
            e1 = np.ones(n, dtype=bool) if not any(c1) else (lambda t: t[0] & (t[1] == 0))(ex_const(D, d, c1))
            e2 = np.ones(n, dtype=bool) if not any(c2) else (lambda t: t[0] & (t[1] == 0))(ex_const(D, d, c2))
            Fne |= (e1 & e2)
    tot = mM | m3 | m9
    res = {}
    res["Ksame"] = F(int(popcount(tot & same).sum()), n)
    res["Kother"] = F(int(popcount(tot & other).sum()), n)
    res["KM"] = F(int(popcount(mM & same).sum()), n)
    res["KMother"] = F(int(popcount(mM & other).sum()), n)
    N2 = popcount(m9 & same & ~v1bit); N1 = popcount(m3 & same & ~mM & ~m9)
    res["EN1"] = F(int(N1.sum()), n); res["EN2"] = F(int(N2.sum()), n)
    res["PF"] = F(int(Fne.sum()), n)
    # values at 9|d need F nonempty (Lemma 1): check
    res["lemma1_ok"] = not (m9[~Fne].any())
    # Lemma 7 pieces: values of the other parity of kinds (B),(C) not of kind (A)
    res["X"] = F(int(popcount((m3 | m9) & other & ~mM).sum()), n)
    res["B_other"] = F(int(popcount(m3 & other).sum()), n)
    return res
def check(D, L, log, stats):
    c, Dn, Ln = case_of(D, L)
    a = analyse(Dn, Ln)
    st = stats.setdefault(c, {"n": 0, "maxK": F(0), "argK": None, "maxN2": F(0), "maxPF": F(0), "maxN1": F(0), "maxKM": F(0), "nN2": 0, "nN1": 0, "maxKo": F(0), "argKo": None, "maxX": F(0)})
    st["n"] += 1
    if a["Ksame"] > st["maxK"]: st["maxK"] = a["Ksame"]; st["argK"] = (sorted(Dn), Ln)
    if a["Kother"] > st["maxKo"]: st["maxKo"] = a["Kother"]; st["argKo"] = (sorted(Dn), Ln)
    for k, key in (("maxN2", "EN2"), ("maxPF", "PF"), ("maxN1", "EN1"), ("maxKM", "KM"), ("maxX", "X")):
        if a[key] > st[k]: st[k] = a[key]
    st["nN2"] += a["EN2"] > 0; st["nN1"] += a["EN1"] > 0
    fails = []
    if a["Kother"] > K1: fails.append("Lemma7")
    if a["X"] > SBAR: fails.append("Lemma7-X")
    if not a["lemma1_ok"]: fails.append("Lemma1")
    if c == "no3":
        if a["Ksame"] - 1 >= SIG0: fails.append("shape0")
        if a["Kother"] > L5: fails.append("Lambda5")
    elif c == "EE":
        pass
    else:
        bK, bN2, bPF = BOUND[c]
        if a["Ksame"] - 1 >= bK: fails.append("TABLE")
        if a["Ksame"] >= F(1176773, 10**6): fails.append("COROLLARY4")
        if a["KM"] - 1 >= SIG0: fails.append("A")
        if a["KMother"] > L5: fails.append("Lambda5-M")
        if c.startswith("beta") and a["EN1"] != 0: fails.append("N1(beta)")
        if a["EN1"] > R1: fails.append("R1")
        if bN2 is not None and a["EN2"] > bN2: fails.append("N2")
        if a["PF"] > bPF: fails.append("PF")
        if a["Ksame"] > a["KM"] + a["EN1"] + a["EN2"]: fails.append("accounting")
    if fails:
        print("FAIL", fails, c, sorted(Dn), Ln, {k: str(v) for k, v in a.items()}, file=log, flush=True)
    return c, a
def crt(res, mods):
    Ltot = 1
    for m in mods: Ltot *= m
    for x in range(Ltot):
        if all(x % m == a for a, m in zip(res, mods)): return x
def report(stats, log, title):
    print("==", title, file=log)
    for c in sorted(stats):
        s = stats[c]
        bK = BOUND[c][0] if c in BOUND else None
        print("%-14s n=%6d  maxK=%s=%.6f%s  maxEN2=%.6f%s (EN2>0 in %d) maxPF=%.6f%s maxEN1=%.6f (EN1>0 in %d) maxKM=%.6f maxKother=%.6f maxX=%.6f  arg=%s" % (
            c, s["n"], s["maxK"], float(s["maxK"]), (" (bound %.6f)" % float(1+bK)) if bK is not None else "",
            float(s["maxN2"]), (" (bound %.6f)" % float(BOUND[c][1])) if c in BOUND and BOUND[c][1] is not None else "", s["nN2"],
            float(s["maxPF"]), (" (bound %.6f)" % float(BOUND[c][2])) if c in BOUND else "", float(s["maxN1"]), s["nN1"], float(s["maxKM"]), float(s["maxKo"]), float(s["maxX"]), s["argK"]), file=log)
        print("      argKother=%s" % (s["argKo"],), file=log)
    log.flush()
def mutate(D, L, rng, rmax):
    D = list(D); r = len(D)
    k = rng.random()
    if k < 0.35 and r > 1:
        D[rng.randrange(r)] = rng.randrange(L)
    elif k < 0.55 and r < rmax:
        D.append(rng.randrange(L))
    elif k < 0.70 and r < rmax:
        D.append(rng.choice(D))
    elif k < 0.85 and r > 2:
        D.pop(rng.randrange(r))
    elif r > 1:
        i = rng.randrange(r); g = rng.choice([p for p in (3, 5, 7, 9) if L % p == 0] or [1])
        D[i] = (D[i] + rng.randrange(1, g if g > 1 else 2) * (L // g)) % L
    return D
def climb(seedD, L, target, key, rng, steps, rmax, log, stats, tlimit):
    cur = list(seedD); c, a = check(cur, L, log, stats)
    if c != target: return None
    best = a[key]; t0 = time.time()
    for _ in range(steps):
        if time.time() > tlimit: break
        new = mutate(cur, L, rng, rmax)
        c2, D2, L2 = case_of(new, L)
        if c2 != target or L2 != L: 
            continue
        c2, a2 = check(new, L, log, stats)
        if a2[key] >= best:
            cur, best = new, a2[key]
    return cur, best
if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
    rng = random.Random(seed); log = open("rtest-%s-%d.out" % (mode, seed), "w")
    tlimit = time.time() + budget; stats = {}
    C12 = [crt((1,0,0),(3,5,7)), crt((2,0,0),(3,5,7))] + [crt((0,a,0),(3,5,7)) for a in range(1,5)] + [crt((0,0,a),(3,5,7)) for a in range(1,7)]
    if mode == "random":
        # uniform and layered random decorations, sorted by case
        mods = [9, 27, 45, 63, 81, 135, 189, 315, 405, 945, 15, 21, 105, 225, 675]
        while time.time() < tlimit:
            L = rng.choice(mods); r = rng.randint(2, 13)
            style = rng.random()
            if style < 0.3: D = [rng.randrange(L) for _ in range(r)]
            elif style < 0.6:
                # class 1 (and maybe 2) built from few residues modulo 9/27, inner part multiples of 3
                base = [rng.choice([1, 4, 7, 10, 19]) for _ in range(rng.randint(1, 7))]
                if rng.random() < 0.5: base += [rng.choice([2, 5, 8, 11, 20]) for _ in range(rng.randint(1, 5))]
                D = [(b + 9*rng.randrange(L//9 if L % 9 == 0 else 1)*(rng.random() < 0.3)) % L for b in base] + [3*rng.randrange(L//3) for _ in range(rng.randint(0, 6))]
            else:
                # subgroup-built: elements k*L/p
                D = []
                for _ in range(r):
                    p = rng.choice([q for q in (3, 5, 7, 9, 27) if L % q == 0])
                    D.append((rng.randrange(1, p) * (L // p) + (rng.random() < 0.3) * rng.randrange(L)) % L)
            D = D[:14]
            if D: check(D, L, log, stats)
        report(stats, log, "random, seed %d" % seed)
    elif mode == "climb":
        # hill-climbing inside each case, from the author's best and from structures of my own
        seeds = {
         "beta:1": [([1] + [3,3,6,6,9,9,18,18], 27), ([1, 3, 6, 9, 18], 27), ([35] + [3*x for x in C12], 315)],
         "beta:2": [([1,1] + [3,3,6,6,9,9,18,18], 27), ([1,1] + [3,3,3,3,6,6,6,6], 9), ([1,1,3,3,6,6], 9)],
         "beta:4": [([1,1,1,1] + [3,3,6,6,9,9,18,18], 27), ([1,1,4,4] + [3,3,6,6], 9), ([1,1,10,10,3,3,6,6,9,9,18,18], 27)],
         "beta:even>=6": [([1,1,4,4,7,7] + [3,3,6,6], 9), ([1,1,1,1,1,1,3,3,6,6,9,9,18,18], 27), ([1,1,4,4,7,7,3,3,6,6,9,9,18,18], 27), ([1,1,1,1,4,7,3,3,6,6], 9)],
         "beta:3": [([1,4,7,3,6], 9), ([70,175,280] + [3*x for x in C12], 315), ([1,4,7,3,3,3,6], 9), ([1,10,19,9,18], 27), ([1,4,7,3,6,9,18,9,18], 27)],
         "beta:5": [([1,1,1,4,7,3,6], 9), ([1,4,7,10,10,3,6], 27), ([9,18,27,36,45-9][:0] + [5,14,23,32,41,3,6], 45), ([1,1,1,4,7,3,6,9,18], 27)],
         "beta:odd>=7": [([1,1,1,1,1,4,7,3,6], 9), ([1,1,1,4,4,4,7,3,6], 9), ([1,1,1,1,1,4,7,3,3,3,6], 9), ([1,1,1,1,1,4,7,3,6,9,18], 27)],
         "OO:single": [(C12, 105), ([3*x % 315 for x in C12][:0] + [x for x in C12] + [0], 105), ([1,2,3,3,6,6], 9), ([35,70,21,42,63,84], 105)],
         "OO:33": [([1,4,7,2,5,8], 9), ([1,4,7,2,5,8,3,3,6,6], 9), ([1,4,7,2,5,8,3,3,6,6,9,9,18,18], 27)],
         "OO:35": [([1,4,7,2,2,2,5,8,3,3,6,6], 9), ([1,4,7,2,5,8,2,2], 9)],
         "OO:55": [([1,1,1,4,7,2,2,2,5,8,3,3,6,6], 9), ([1,4,7,1,1,2,5,8,2,2], 9)],
         "OO:3or5,>=7": [([1,4,7,2,2,2,2,2,5,8,3,3,6,6], 9), ([1,4,7,2,5,8,2,2,2,2], 9)],
         "OO:>=7,>=7": [([1,1,1,1,1,4,7,2,2,2,2,2,5,8], 9), ([1,1,1,1,1,4,7,2,2,2,2,2,5,8,3,6], 9)],
         "mixed:1": [([1,2,2,3,3,6,6], 9), ([70, 35, 35] + C12[2:], 105), ([10,25,40,9,18,27,36][:0] + [1,2,2,3,6], 9)],
         "mixed:3": [([1,4,7,2,2,3,6], 9), ([1,4,7,2,2,3,6,9,18], 27), ([10,40,25,20,11,2,38,29][:0] + [1,4,7,2,2,3,3,3,6], 9)],
         "mixed:5": [([1,1,1,4,7,2,2,3,6], 9), ([1,1,1,4,7,2,2,3,6,9,18], 27)],
         "mixed:>=7": [([1,1,1,1,1,4,7,2,2,3,6], 9), ([1,1,1,1,1,4,7,2,2,3,6,9,18], 27), ([1,1,1,4,4,4,7,2,2,3,6], 9), ([1,1,1,1,1,4,7,2,2,2,2,3,6], 9)],
        }
        cases = sorted(seeds)
        per = budget / (len(cases) * 1.0)
        res = {}
        for c in cases:
            tl = min(tlimit, time.time() + per)
            k = 0
            while time.time() < tl:
                D, L = seeds[c][k % len(seeds[c])]; k += 1
                # lift to a larger modulus sometimes (multiply modulus by 5 or 7, elements kept through CRT-free embedding b -> b*f)
                if rng.random() < 0.5:
                    f = rng.choice([5, 7, 3])
                    if L * f <= 945:
                        D = [(b * f) % (L * f) if f != 3 else b for b in D]; L = L * f
                        if f in (5, 7): 
                            # multiplying by f keeps residues modulo 3 up to the unit f: fine, the case is recomputed
                            pass
                c0, _, L0 = case_of(D, L)
                if c0 != c: 
                    D, L = seeds[c][(k-1) % len(seeds[c])]
                    c0, _, L0 = case_of(D, L)
                    if c0 != c: 
                        print("seed not of case", c, c0, D, L, file=log); continue
                key = "Ksame" if rng.random() < 0.7 else ("EN2" if rng.random() < 0.7 else "EN1")
                out = climb(D, L, c, key, rng, 400, 15, log, stats, min(tl, time.time() + per/3))
        report(stats, log, "climb, seed %d" % seed)
    elif mode == "other":
        # Lemma 7: climb K_other (any type), from the twelve elements on Z_105 and other seeds
        seeds = [(C12, 105), ([1, 2], 3), ([3*x for x in C12] + [35, 280], 315), ([3,5,6,9,10,12], 15), ([1,2,3,6], 9), ([5,10,3,6,9,12], 15), (C12 + [35], 105), (C12[:6], 105)]
        best = F(0); arg = None; cnt = 0
        while time.time() < tlimit:
            D, L = rng.choice(seeds); cur = list(D)
            c, a = check(cur, L, log, stats); b = a["Kother"]; cnt += 1
            t1 = min(tlimit, time.time() + budget/40)
            while time.time() < t1:
                new = mutate(cur, L, rng, 15)
                if not new: continue
                c2, a2 = check(new, L, log, stats); cnt += 1
                if a2["Kother"] >= b: cur, b = new, a2["Kother"]
            if b > best: best, arg = b, (sorted(cur), L)
        print("largest K_other met: %s = %.6f at %s ; decorations evaluated %d" % (best, float(best), arg, cnt), file=log)
        report(stats, log, "climb on K_other, seed %d" % seed)
    log.close()
