# Referee, second look: the reduction of the text's section 8(e).
# For a decoration D on Z_L and a signing: the values v = r (mod 2) split into
#   v_1;   A = the values other than v_1 that are the value at some divisor prime to 3;
#   T = the values that occur ONLY at multiples of 3 (not the value at any divisor prime to 3, d = 1 included).
# The text: E#A < 0.06282 for every decoration, so K_same < 1.25282 < sqrt(pi/2) as soon as E#T <= 0.19.
# Here, exactly: K_same, E#A, E#T, and the share credited to multiples of 3 when a value is credited to the smallest divisor
# (in size) at which it is met (the text's 1382/8192 for the decoration on Z_127575).
# Also: the values at the divisors prime to 3 are the values of D modulo L' (L' the part of L prime to 3): K_same(D mod L') = 1 + E#A.
# part 1: decorations of pairs on large moduli (the machinery of kpairs2.py: remainder modulo Phi_d)
# part 2: all signings (kcore.py) on shaped and random decorations on moduli divisible by 3, and exhaustive small cases
import sys, math, random, itertools, time
from fractions import Fraction as Fr
import numpy as np
from kcore import divisors, primes_of, vp, Mod, multisets
import kpairs2 as K2


def pairs_split(L, items):
    res = [b % L for b, m in items]; mult = [m for b, m in items]
    k = len(res); r = sum(mult); divs = divisors(L)
    const = {}; cond = {}
    for d in divs:
        if d == 1:
            const[d] = np.ones(k); cond[d] = np.zeros((k, 0)); continue
        g = K2.rad(d); d0 = d // g; T = K2.Tg(g); ph = T.shape[1]
        blocks = sorted({(b % d) % d0 for b in res}); bi = {s: j for j, s in enumerate(blocks)}
        M = np.zeros((k, len(blocks) * ph), dtype=np.int64)
        for i, b in enumerate(res):
            bd = b % d; s = bd % d0; q = bd // d0
            M[i, bi[s] * ph:(bi[s] + 1) * ph] = T[q]
        if 0 in bi:
            c0 = bi[0] * ph; const[d] = M[:, c0].astype(np.float64); keep = [j for j in range(M.shape[1]) if j != c0]
        else:
            const[d] = np.zeros(k); keep = list(range(M.shape[1]))
        cols = [tuple(int(x) for x in M[:, j]) for j in keep]
        ch = K2.indep_columns(cols)
        cond[d] = np.array([cols[j] for j in ch], dtype=np.float64).T if ch else np.zeros((k, 0))
    # all states at once (3^12 = 531441 for twelve pairs)
    opts = [[(s, math.comb(mult[i], (mult[i] + s) // 2)) for s in range(-mult[i], mult[i] + 1, 2)] for i in range(k)]
    n = math.prod(len(o) for o in opts)
    assert n <= 2_000_000
    S = np.zeros((n, k)); W = np.ones(n, dtype=np.int64); rep = n
    for j, o in enumerate(opts):
        rep //= len(o)
        ix = np.tile(np.repeat(np.arange(len(o)), rep), n // (rep * len(o)))
        S[:, j] = np.array([s for s, w in o], dtype=np.float64)[ix]
        W *= np.array([w for s, w in o], dtype=np.int64)[ix]
    one = np.uint64(1); zero = np.uint64(0)
    m_all = np.zeros(n, dtype=np.uint64); m_p3 = np.zeros(n, dtype=np.uint64)
    cred3 = 0; cred_other = 0; odd = 0
    for d in divs:
        ex = ~np.any((S @ cond[d]) != 0, axis=1) if cond[d].shape[1] else np.ones(n, dtype=bool)
        vi = (-(S @ const[d])).astype(np.int64) + r
        odd += int(np.count_nonzero(ex & ((vi & 1) == 1)))
        bit = np.where(ex, np.left_shift(one, (vi >> 1).astype(np.uint64)), zero)
        newc = int(np.dot(K2.popcount(m_all | bit) - K2.popcount(m_all), W))
        if d % 3 == 0: cred3 += newc
        elif d > 1: cred_other += newc
        m_all |= bit
        if d % 3: m_p3 |= bit
    den = 2 ** r
    assert odd == 0
    ks = Fr(int(np.dot(K2.popcount(m_all), W)), den)
    kp3 = Fr(int(np.dot(K2.popcount(m_p3), W)), den)
    return dict(K_same=ks, A=kp3 - 1, T=ks - kp3, credited_to_multiples_of_3=Fr(cred3, den), credited_to_other_d=Fr(cred_other, den))


def split_all_signings(mod, D):
    r = len(D); n = 1 << r
    ex, val = mod.values(D)
    same_all = np.zeros(n, dtype=np.int64); same_p3 = np.zeros(n, dtype=np.int64)
    seen = []
    for d in mod.divs:
        new = ex[d].copy(); newp3 = ex[d].copy()
        for e in seen:
            hit = ex[e] & (val[e] == val[d])
            new &= ~hit
            if e % 3: newp3 &= ~hit
        seen.append(d)
        same = (np.round(val[d]).astype(np.int64) - r) % 2 == 0
        same_all += (new & same)
        if d % 3: same_p3 += (newp3 & same)
    ks = Fr(int(same_all.sum()), n); kp3 = Fr(int(same_p3.sum()), n)
    return ks, kp3 - 1, ks - kp3


if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "pairs":
        L = int(sys.argv[2]); items = [(int(x.split(":")[0]), int(x.split(":")[1])) for x in sys.argv[3].split(",")]
        out = pairs_split(L, items)
        print("Z_%d, %d elements:" % (L, sum(m for b, m in items)), {k: "%s = %.6f" % (v, float(v)) for k, v in out.items()})
        Lp = L // 3 ** vp(L, 3)
        red = {}
        for b, m in items:
            red[b % Lp] = red.get(b % Lp, 0) + m
        ks2, ko2, per = K2.Kpairs(Lp, sorted(red.items()))
        print("   D modulo %d: K_same = %s, K_other = %s;  K_same - 1 = E#A: %s;  below 0.06282: %s" % (Lp, ks2, ko2, ks2 - 1 == out["A"], ks2 - 1 < Fr("0.06282")))
    else:
        seed, count = int(sys.argv[2]), int(sys.argv[3]); Ls = [int(x) for x in sys.argv[4].split(",")]
        rng = random.Random(seed); mods = {}
        def M(L):
            if L not in mods: mods[L] = Mod(L)
            return mods[L]
        ndec = 0; fails = []; maxA = (Fr(0), None); maxT = (Fr(0), None); kinds = {}
        def one(L, D, kind):
            global ndec, maxA, maxT
            D = sorted(b % L for b in D if b % L)
            if not D or len(D) > 13: return
            ndec += 1; kinds[kind] = kinds.get(kind, 0) + 1
            ks, A, T = split_all_signings(M(L), D)
            Lp = L // 3 ** vp(L, 3)
            ks2 = M(Lp).K([b % Lp for b in D])[0]
            if ks2 - 1 != A: fails.append(("values at divisors prime to 3 are not those of D mod L'", L, D))
            if not A < Fr("0.06282"): fails.append(("E#A >= 0.06282", L, D, A))
            if ks != 1 + A + T: fails.append(("split", L, D))
            if A > maxA[0]: maxA = (A, (L, D))
            if T > maxT[0]: maxT = (T, (L, D, "K_same %s" % ks))
        for it in range(count):
            L = rng.choice(Ls); P = primes_of(L); others = [p for p in P if p != 3]
            kind = rng.choice(["random", "pairs", "chain5", "cross", "overlay", "fours"])
            D = []
            if kind == "random": D = [rng.randrange(1, L) for _ in range(rng.randint(3, 12))]
            elif kind == "pairs":
                for _ in range(rng.randint(2, 6)):
                    b = rng.randrange(1, L); D += [b, b]
            elif kind == "chain5" and others:
                p = rng.choice(others); a = vp(L, p); m = L // p ** a; mult = rng.choice([1, 2])
                for j in range(1, a + 1):
                    for t in range(1, p):
                        x = t * p ** (j - 1) * m + (rng.randrange(L // m) * m * p ** a if False else 0)
                        D += [(x + rng.choice([0, 0, L // 3]) ) % L] * mult
            elif kind == "cross" and len(others) >= 2:
                q, rr = rng.sample(others, 2); mq = L // q ** vp(L, q); mr = L // rr ** vp(L, rr)
                D = [(t * mq) % L for t in range(1, q)] + [(t * mr) % L for t in range(1, rr)]
                D = [(b + rng.choice([0, L // 3, 2 * (L // 3)])) % L if rng.random() < 0.3 else b for b in D]
            elif kind == "overlay":
                base = [b for b in range(1, L) if all(b % p for p in P)]
                D = [rng.choice(base) for _ in range(rng.randint(2, 6))] * 2
            elif kind == "fours" and others:
                p = rng.choice(others); m = L // p ** vp(L, p)
                D = [(t * m) % L for t in range(1, p) for _ in range(2)]
                if 3 in P: D += [L // 3] * 2 + [2 * (L // 3)] * 2
            one(L, D, kind)
        print("seed", seed, "moduli", Ls, "decorations", ndec, kinds)
        print("failures", len(fails), fails[:5])
        print("largest E#A (values other than v_1 at divisors prime to 3):", maxA[0], float(maxA[0]), maxA[1], " bound 0.06282")
        print("largest E#T (values only at multiples of 3):", maxT[0], float(maxT[0]), maxT[1], " threshold 0.19")
    print("time %.0fs" % (time.time() - t0))
