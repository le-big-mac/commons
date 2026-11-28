# Referee: the steps of Theorems C, E, F and Proposition D, divisor by divisor, on any odd modulus.
# For a decoration D (with a heavy 0 beside it: B = D + {0}) and every d > 1 dividing L:
#   cells, p-full cells, fully live, live levels, ranks, pattern d*, N(d*) = G + P - 1   (first text, section 1 and 4)
#   M'_d = "v_d exists and for every prime p of d the value at d/p is not v_d"
# Tested:
#   (desc)  d not fully live  =>  M'_d is empty
#   (T5)    fully live => number of cells >= G(d*);  (T6) fully live divisors have different patterns
#   (pp-s)  d = p^i fully live, same parity:  P(v_d exists, != v_1) <= e(p,j)   (17/128 for the pattern 3)
#   (pp-o)  d = p^i fully live, other parity: P(v_d exists) <= f(p,j)
#   (comp)  two primes or more: P(v_d exists) <= 2^-(N(d*)-2)
#   (half)  two primes or more, all ranks 1:  P(M'_d) <= 2^-(P-1)                 (Theorem F; Theorem E case 3)
#   totals: K_same < 1.47092; < 1.32892 if 9 does not divide L; < 1.19611 if moreover not (n_1, n_2 even and positive);
#           < 1.06282 if 3 does not divide L
# usage: pat_test.py exh L rmin rmax | pat_test.py rand seed count L1,L2,...
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
from kcore import Mod, primes_of, vp, multisets


def rad(d):
    out = 1
    for p in primes_of(d):
        out *= p
    return out


def structure(L, D):
    B = list(D) + [0]
    res = {}
    live = {}
    for p in primes_of(L):
        live[p] = []
        for i in range(1, vp(L, p) + 1):
            sub = {}
            for b in B:
                sub.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
            live[p].append(any(len(s) == p for s in sub.values()))
    for d in range(2, L + 1):
        if L % d:
            continue
        d0 = d // rad(d)
        cells = {}
        for b in B:
            cells.setdefault(b % d0, []).append(b)
        full = True
        for p in primes_of(d):
            okp = False
            for c, els in cells.items():
                if len({((b - c) // d0) % p for b in els}) == p:
                    okp = True
                    break
            if not okp:
                full = False
                break
        pat = None; N = None; G = None
        if full:
            pat = []
            for p in primes_of(d):
                i = vp(d, p)
                assert live[p][i - 1], ("level of a fully live d not live", L, D, d, p)
                pat.append((p, sum(live[p][:i])))
            pat = tuple(pat)
            G = max(1 + (j - 1) * (p - 1) for p, j in pat)
            N = G + max(p for p, j in pat) - 1
        res[d] = dict(k=len(cells), full=full, pat=pat, N=N, G=G)
    return res


eC = lambda p, j: Fr(17, 128) if (p, j) == (3, 1) else Fr(1, 2 ** ((j + 1) * (p - 1) - 2))
fC = lambda p, j: Fr(1, 2 ** (j * (p - 1) - 1))

stat = dict(dec=0, pairs=0, notlive=0, live=0, pps=0, pps_pos=0, pps_eq=0, ppo=0, ppo_pos=0, ppo_eq=0, comp=0, comp_pos=0, comp_eq=0,
            half=0, half_pos=0, half_eq=0, half_k1=0, half_kmore=0)
maxr = dict(pps=Fr(0), ppo=Fr(0), comp=Fr(0), half=Fr(0))
maxr_rank = {}
fails = []
maxK = {}


def test(mod, D):
    L = mod.L
    r = len(D); n = 1 << r
    ex, val = mod.values(D)
    st = structure(L, D)
    stat["dec"] += 1
    pats = {}
    for d in mod.divs[1:]:
        s = st[d]
        stat["pairs"] += 1
        Mp = ex[d].copy()
        for p in primes_of(d):
            Mp &= ~(ex[d // p] & (val[d // p] == val[d]))
        cM = int(np.count_nonzero(Mp))
        cE = int(np.count_nonzero(ex[d]))
        if not s["full"]:
            stat["notlive"] += 1
            if cM:
                fails.append(("descent", L, D, d, Fr(cM, n)))
            continue
        stat["live"] += 1
        if s["pat"] in pats:
            fails.append(("T6", L, D, d, pats[s["pat"]]))
        pats[s["pat"]] = d
        if s["k"] < s["G"]:
            fails.append(("T5", L, D, d))
        same = None
        if cE:
            par = (np.round(val[d][ex[d]]).astype(np.int64) - r) % 2
            same = (par[0] == 0)
        pat = s["pat"]
        if len(pat) == 1:
            p, j = pat[0]
            if same is None:
                continue
            if same:
                c = int(np.count_nonzero(ex[d] & (val[d] != val[1])))
                sh = Fr(c, n); b = eC(p, j)
                stat["pps"] += 1
                if c:
                    stat["pps_pos"] += 1
                if sh == b:
                    stat["pps_eq"] += 1
                if sh > b:
                    fails.append(("pp-same", L, D, d, pat, sh, b))
                maxr["pps"] = max(maxr["pps"], sh / b)
                key = ("s", p, j)
                maxr_rank[key] = max(maxr_rank.get(key, Fr(0)), sh)
            else:
                sh = Fr(cE, n); b = fC(p, j)
                stat["ppo"] += 1
                stat["ppo_pos"] += 1
                if sh == b:
                    stat["ppo_eq"] += 1
                if sh > b:
                    fails.append(("pp-other", L, D, d, pat, sh, b))
                maxr["ppo"] = max(maxr["ppo"], sh / b)
                key = ("o", p, j)
                maxr_rank[key] = max(maxr_rank.get(key, Fr(0)), sh)
        else:
            sh = Fr(cE, n); b = Fr(1, 2 ** (s["N"] - 2))
            stat["comp"] += 1
            if cE:
                stat["comp_pos"] += 1
            if sh == b:
                stat["comp_eq"] += 1
            if sh > b:
                fails.append(("comp", L, D, d, pat, sh, b))
            maxr["comp"] = max(maxr["comp"], sh / b)
            if all(j == 1 for p, j in pat):
                Pm = max(p for p, j in pat)
                sh2 = Fr(cM, n); b2 = Fr(1, 2 ** (Pm - 1))
                stat["half"] += 1
                if s["k"] == 1:
                    stat["half_k1"] += 1
                else:
                    stat["half_kmore"] += 1
                if cM:
                    stat["half_pos"] += 1
                if sh2 == b2:
                    stat["half_eq"] += 1
                if sh2 > b2:
                    fails.append(("half", L, D, d, pat, sh2, b2, "cells", s["k"]))
                maxr["half"] = max(maxr["half"], sh2 / b2)
                key = ("half", d, pat)
                maxr_rank[key] = max(maxr_rank.get(key, Fr(0)), sh2)
    ks, ko, per = mod.K(D, ex, val)
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    if L % 3:
        cls, bound = "3 not | L", Fr(106282, 100000)
    elif L % 9:
        if n1 % 2 == 0 and n2 % 2 == 0 and n1 > 0 and n2 > 0:
            cls, bound = "9 not | L, EE positive", Fr(132892, 100000)
        else:
            cls, bound = "9 not | L, not EE positive", Fr(119611, 100000)
    else:
        cls, bound = "9 | L", Fr(147092, 100000)
    if ks >= bound:
        fails.append(("total", L, D, ks, cls))
    cur = maxK.get(cls, (Fr(0), None, None))
    if ks / bound > cur[0]:
        maxK[cls] = (ks / bound, ks, (L, D))


def report():
    print("counts", stat)
    print("failures", len(fails))
    for x in fails[:15]:
        print("  FAIL", x)
    print("largest share/bound: prime power same", float(maxr["pps"]), " prime power other", float(maxr["ppo"]),
          " two primes or more (first text's term)", float(maxr["comp"]), " halved term (all ranks 1)", float(maxr["half"]))
    for key in sorted(maxr_rank, key=str):
        print("   ", key, "largest share", maxr_rank[key])
    for cls in maxK:
        print("K_same, class [%s]: largest value/bound %.4f, value %s = %.6f at %s" % (cls, float(maxK[cls][0]), maxK[cls][1], float(maxK[cls][1]), maxK[cls][2]))


if sys.argv[1] == "exh":
    L, rmin, rmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    mod = Mod(L)
    for r in range(rmin, rmax + 1):
        for D in multisets(range(1, L), r):
            test(mod, D)
    print("exhaustive: L", L, "all multisets without zeros of", rmin, "to", rmax, "elements")
    report()
else:
    seed, count = int(sys.argv[2]), int(sys.argv[3])
    Ls = [int(x) for x in sys.argv[4].split(",")]
    rng = random.Random(seed)
    mods = {L: Mod(L) for L in Ls}
    kinds = {}

    def cross(Lp, q, r):
        # decoration on Z_Lp shaped so that the event of Lemma C2 at (q, r) is possible
        out = []
        s0 = rng.choice([0, 0, rng.randrange(q)]); t0 = rng.choice([0, 0, rng.randrange(r)])
        ma = rng.choice([1, 1, 2]); mb = rng.choice([1, 1, 2])
        mc = rng.choice([0, ma + mb, abs(ma - mb)])
        others = [p for p in primes_of(Lp) if p not in (q, r)]
        def el(s, t):
            b = 0
            for p in primes_of(Lp):
                pa = p ** vp(Lp, p)
                res = s if p == q else (t if p == r else 0)
                if pa > p and p in (q, r):
                    res += p * rng.randrange(pa // p) if rng.random() < 0.3 else 0
                m = Lp // pa
                b += res * m * pow(m, -1, pa)
            return b % Lp
        for t in range(r):
            if t != t0:
                out += [el(s0, t)] * ma
        for s in range(q):
            if s != s0:
                out += [el(s, t0)] * mb
        if (s0, t0) != (0, 0):
            out += [el(s0, t0)] * mc
        return out

    for it in range(count):
        L = rng.choice(Ls)
        P = primes_of(L)
        kind = rng.choice(["gcross", "gcross", "gcross+", "gcross+", "random", "chain", "pairs"])
        D = []
        if kind.startswith("gcross") and len(P) >= 2:
            # g * (a cross on Z_(L/g)) with g making d = g*q*r have exponents above one; plus, for "+", extra elements
            q, r = rng.sample(P, 2)
            gs = [g for g in mods[L].divs if (L // g) % (q * r) == 0 and all(p in P for p in primes_of(g))]
            g = rng.choice(gs)
            D = [(g * b) % L for b in cross(L // g, q, r)]
            if kind == "gcross+":
                # extra elements off the heavy class modulo g, often as a pair (so that their cell can vanish)
                for _ in range(rng.randint(1, 2)):
                    b = rng.randrange(1, L)
                    D += [b, b] if rng.random() < 0.7 else [b]
        elif kind == "chain":
            p = rng.choice(P); a = vp(L, p); m = L // p ** a
            mult = rng.choice([1, 2, 2])
            for j in range(1, a + 1):
                if rng.random() < 0.85:
                    for t in range(1, p):
                        D += [(t * p ** (j - 1) * m) % L] * mult
            if len(P) >= 2 and rng.random() < 0.6:
                q = rng.choice([x for x in P if x != p]); mq = L // q ** vp(L, q)
                for t in range(1, q):
                    D += [(t * mq) % L] * rng.choice([1, 2])
        elif kind == "pairs":
            for _ in range(rng.randint(2, 6)):
                b = rng.randrange(1, L); D += [b, b]
        else:
            D = [rng.randrange(1, L) for _ in range(rng.randint(3, 11))]
        D = sorted(b for b in D if b % L)[:13]
        if not D:
            continue
        kinds[kind] = kinds.get(kind, 0) + 1
        test(mods[L], D)
    print("random/shaped: seed", seed, "moduli", Ls, "kinds", kinds)
    report()
