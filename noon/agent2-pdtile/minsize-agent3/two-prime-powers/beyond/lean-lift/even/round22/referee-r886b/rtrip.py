# Referee (second look): Remark R of the revised text, from the definitions.
# Triples (eta, eta', eta'') of bad signings of C, C' (eight elements each) and K (six), all three bad at one common
# divisor and not all three of sum 0: counted exactly (rlib: every divisor, exact).  Asserted for every triple:
#   the count is 16192 or at most 16096;
#   (R1) more than 16096 only if C, C' have 3-split (4,2,2) at different split levels a < a', O(K) is not empty
#        and its level b is above a';
#   (R2) in that situation: z_X(d) in {24, 16, 0} by the residues modulo d (a); the count EQUALS
#        11200 + 160 z_C(3^a') + 2 z_C(d*) z_C'(d*) if K lies in one class modulo 3^a', and is at most 12352
#        otherwise (b); 16192 exactly if z_C(d*) = z_C'(d*) = 24 (and K in one class), otherwise at most 15808 (c).
# usage: rtrip.py SECONDS SEED
import sys, time, random
import numpy as np
import rlib
from runion import crt_value

def profile(A, divs):
    masks = np.zeros(1 << len(A), dtype=np.int64)
    for k, d in enumerate(divs):
        idx = rlib.bad_at(A, d)
        masks[idx] |= (1 << k)
    return masks

def groups(p, s):
    g = {}
    for mk, z in zip(p.tolist(), (s == 0).tolist()):
        if mk:
            g[(mk, z)] = g.get((mk, z), 0) + 1
    return g

def count_triples(pc, pcp, pk):
    s8, s6 = rlib.sum_of(8), rlib.sum_of(6)
    g1, g2, g3 = groups(pc, s8), groups(pcp, s8), groups(pk, s6)
    tot = 0
    for (m1, z1), c1 in g1.items():
        for (m2, z2), c2 in g2.items():
            m12 = m1 & m2
            if not m12:
                continue
            for (m3, z3), c3 in g3.items():
                if (m12 & m3) and not (z1 and z2 and z3):
                    tot += c1 * c2 * c3
    return tot

def split(A, L):
    for j in range(1, L + 1):
        c = {}
        for x in A:
            c.setdefault(x % 3 ** j, []).append(x)
        if len(c) > 1:
            return j, sorted(len(v) for v in c.values()), c
    return None, [len(A)], None

def O_levels(p, s, divs):
    """the signings outside sum 0 that are bad, and the set of v_3(d) over the divisors at which they are bad"""
    lev = set()
    cnt = 0
    for mk, sm in zip(p.tolist(), s.tolist()):
        if mk and sm != 0:
            cnt += 1
            for k, d in enumerate(divs):
                if (mk >> k) & 1:
                    lev.add(rlib.v_p(d, 3))
    return cnt, lev

def z_of(p, s, divs, d):
    k = divs.index(d)
    return int((((p >> k) & 1) == 1)[s == 0].sum())

def z_by_residues(X, jX, d):
    """(a) of Remark R: 24 / 16 / 0 by the residues modulo d of the class of four and of the two pairs"""
    c = {}
    for x in X:
        c.setdefault(x % 3 ** jX, []).append(x % d)
    four = [v for v in c.values() if len(v) == 4][0]
    pairs = [v for v in c.values() if len(v) == 2]
    if any(v[0] != v[1] for v in pairs):
        return 0
    mult = sorted(four.count(r) for r in set(four))
    if mult == [4]:
        return 24
    if mult == [2, 2]:
        return 16
    return 0

stats = {}
def bump(k, v=1):
    stats[k] = stats.get(k, 0) + v

def check(C, Cp, K, n):
    L = rlib.v_p(n, 3)
    divs = rlib.divisors(n)
    pc, pcp, pk = profile(C, divs), profile(Cp, divs), profile(K, divs)
    s8, s6 = rlib.sum_of(8), rlib.sum_of(6)
    cnt = count_triples(pc, pcp, pk)
    assert cnt == 16192 or cnt <= 16096, ("BETWEEN 16096 AND 16192", cnt, C, Cp, K, n)
    jC, sC, _ = split(C, L)
    jCp, sCp, _ = split(Cp, L)
    jK, sK, cK = split(K, L)
    oC, lC = O_levels(pc, s8, divs)
    oCp, lCp = O_levels(pcp, s8, divs)
    oK, lK = O_levels(pk, s6, divs)
    for o, lv, sp, j in ((oC, lC, sC, jC), (oCp, lCp, sCp, jCp)):
        assert o <= 8
        if sp == [2, 2, 4]:
            assert o == 8 and lv == {j}, ("(4,2,2): O is not 8 signings at the split level", o, lv, j)
    assert oK in (0, 2) and len(lK) <= 1
    situation = (sC == [2, 2, 4] and sCp == [2, 2, 4] and jC != jCp and oK == 2 and min(lK) > max(jC, jCp))
    if not situation:
        assert cnt <= 16096, ("(R1) FAILS", cnt, C, Cp, K, n)
        bump("outside the situation of (R2)")
        if cnt == 16096:
            bump("outside the situation: count 16096")
        stats["largest count outside the situation"] = max(stats.get("largest count outside the situation", 0), cnt)
        return cnt
    if jC > jCp:
        C, Cp, pc, pcp, jC, jCp = Cp, C, pcp, pc, jCp, jC
    a, a2, b = jC, jCp, min(lK)
    if sK == [2, 2, 2] or sK == [3, 3]:
        dstar = 3 ** b
    else:
        assert sK == [1, 1, 4], sK
        Q = [v for v in cK.values() if len(v) == 4][0]
        singles = [v[0] for v in cK.values() if len(v) == 1]
        i = None
        for t in range(1, rlib.v_p(n, 5) + 1):
            five = Q + [singles[0]]
            if len(set(x % 5 ** t for x in five)) == 5 and len(set(x % 5 ** (t - 1) for x in five)) == 1:
                i = t
        assert i is not None, ("(4,1,1) with O not empty but no level of 5 with five classes", K, n)
        assert singles[0] % 5 ** i == singles[1] % 5 ** i
        assert b == jK
        dstar = 3 ** b * 5 ** i
    one_class = len(set(x % 3 ** a2 for x in K)) == 1
    if sK != [3, 3]:
        assert one_class
    zC_a2 = z_of(pc, s8, divs, 3 ** a2)
    zC_d = z_of(pc, s8, divs, dstar)
    zCp_d = z_of(pcp, s8, divs, dstar)
    assert zC_a2 == z_by_residues(C, a, 3 ** a2), "(a) fails for C at 3^a'"
    assert zC_d == z_by_residues(C, a, dstar), "(a) fails for C at d*"
    assert zCp_d == z_by_residues(Cp, a2, dstar), "(a) fails for C' at d*"
    assert zC_d <= zC_a2
    if one_class:
        formula = 11200 + 160 * zC_a2 + 2 * zC_d * zCp_d
        assert cnt == formula, ("THE FORMULA OF (R2) (b) FAILS", cnt, formula, C, Cp, K, n)
        bump("in the situation, K in one class modulo 3^a': formula equal, K of 3-split " + str(sK))
        bump("   count %d" % cnt)
    else:
        assert cnt <= 12352, ("(b), second clause fails", cnt, C, Cp, K, n)
        bump("in the situation, K (3,3) not in one class modulo 3^a' (at most 12352)")
        stats["largest count there"] = max(stats.get("largest count there", 0), cnt)
    if one_class and zC_d == 24 and zCp_d == 24:
        assert cnt == 16192
    else:
        assert cnt <= 15808, ("(c) fails", cnt)
    return cnt

# ---------- generators ----------
def tails(rng, L, lev, k, style):
    """digits above level lev (levels lev+1..L) for k elements: style 'same', 'pairs' (k = 4), 'rand', 'late'"""
    out = []
    base = [rng.randrange(3) for _ in range(L - lev)]
    for t in range(k):
        d = base[:]
        if style == "rand":
            d = [rng.randrange(3) for _ in range(L - lev)]
        elif style == "pairs" and t >= k // 2 and L > lev:
            pos = stylepos[0]
            d[pos] = (d[pos] + 1) % 3
        elif style == "one" and t == 0 and L > lev:
            pos = stylepos[0]
            d[pos] = (d[pos] + 1) % 3
        out.append(d)
    return out

stylepos = [0]

def lay3(rng, L, lev, sizes, styles=None):
    """residues modulo 3^L: a common prefix below level lev, the classes of 'sizes' at level lev, tails by style"""
    prefix = [rng.randrange(3) for _ in range(lev - 1)]
    digs = [0, 1, 2]
    rng.shuffle(digs)
    out = []
    for s, dg in zip(sizes, digs):
        st = rng.choice(["same", "same", "same", "pairs", "rand", "one"]) if styles is None else styles
        if L > lev:
            stylepos[0] = rng.randrange(L - lev)
        for tl in tails(rng, L, lev, s, st if s >= 2 else "same"):
            ds = prefix + [dg] + tl
            out.append(sum(ds[k] * 3 ** k for k in range(L)))
    return out

def other(rng, k, q, style):
    if q == 1:
        return [0] * k
    if style == "same":
        r = rng.randrange(q)
        return [r] * k
    if style == "few":
        vals = [rng.randrange(q) for _ in range(2)]
        return [rng.choice(vals) for _ in range(k)]
    return [rng.randrange(q) for _ in range(k)]

def gen_eight(rng, L, m5, m7, kind):
    if kind == "422":
        lev = rng.randrange(1, L)
        r3 = lay3(rng, L, lev, [4, 2, 2])
    else:
        sizes = rng.choice([[6, 2], [5, 3], [4, 3, 1], [3, 3, 2], [6, 1, 1], [4, 4], [5, 2, 1], [4, 2, 2], [8], [7, 1]])
        lev = rng.randrange(1, L + 1)
        r3 = lay3(rng, L, lev, sizes)
    st = rng.choice(["same", "same", "few", "rand"])
    r5 = other(rng, 8, m5, st)
    r7 = other(rng, 8, m7, rng.choice(["same", "same", "few"]))
    return r3, r5, r7

def gen_six(rng, L, m5, m7, kind, minlev):
    r5 = other(rng, 6, m5, rng.choice(["same", "same", "few", "rand"]))
    r7 = other(rng, 6, m7, rng.choice(["same", "same", "few"]))
    if kind == "222":
        lev = rng.randrange(max(1, minlev), L + 1)
        r3 = lay3(rng, L, lev, [2, 2, 2])
    elif kind == "33":
        # two classes at level jK, each (1,1,1) at a common level b > jK (sometimes at different levels)
        jK = rng.randrange(1, L)
        b = rng.randrange(jK + 1, L + 1)
        b2 = b if rng.random() < 0.85 else rng.randrange(jK + 1, L + 1)
        prefix = [rng.randrange(3) for _ in range(jK - 1)]
        dg = rng.sample([0, 1, 2], 2)
        r3 = []
        for cls, bb in ((0, b), (1, b2)):
            mid = [rng.randrange(3) for _ in range(bb - jK - 1)]
            for t in range(3):
                ds = prefix + [dg[cls]] + mid + [t] + [rng.randrange(3) for _ in range(L - bb)]
                r3.append(sum(ds[k] * 3 ** k for k in range(L)))
    elif kind == "411":
        lev = rng.randrange(max(1, minlev), L + 1)
        r3 = lay3(rng, L, lev, [4, 1, 1], styles=rng.choice(["same", "rand", "pairs"]))
        if m5 > 1:
            # Q and p: five classes at a level of 5; p' congruent to p (mostly)
            cl = list(range(5)); rng.shuffle(cl)
            if m5 == 5:
                r5 = cl[:4] + [cl[4], cl[4] if rng.random() < 0.85 else cl[0]]
            else:
                base = rng.randrange(5)
                if rng.random() < 0.5:      # level 1
                    hi = [rng.randrange(5) for _ in range(5)]
                    r5 = [cl[t] + 5 * hi[t] for t in range(5)]
                    r5.append(r5[4] if rng.random() < 0.7 else cl[4] + 5 * ((hi[4] + 1) % 5))
                else:                        # level 2
                    r5 = [base + 5 * cl[t] for t in range(5)]
                    r5.append(r5[4] if rng.random() < 0.85 else base + 5 * cl[0])
    else:
        sizes = rng.choice([[4, 2], [6], [5, 1], [3, 2, 1], [3, 3], [2, 2, 2], [4, 1, 1]])
        lev = rng.randrange(1, L + 1)
        r3 = lay3(rng, L, lev, sizes)
    return r3, r5, r7

def build(r, mods):
    r3, r5, r7 = r
    return [crt_value([r3[t], r5[t], r7[t]][:len(mods)] if len(mods) == 3 else ([r3[t], r5[t]] if len(mods) == 2 else [r3[t]]), mods) for t in range(len(r3))]

if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    n_tr = 0
    while time.time() - t0 < seconds:
        L = rng.choice([3, 3, 4, 4, 5])
        m5 = rng.choice([1, 1, 5, 5, 25])
        m7 = rng.choice([1, 1, 1, 7]) if m5 != 25 else 1
        mods = [3 ** L] + ([m5] if m5 > 1 or m7 > 1 else []) + ([m7] if m7 > 1 else [])
        if m7 > 1 and m5 == 1:
            mods = [3 ** L, 1, 7]
        n = 3 ** L * m5 * m7
        fam = rng.random()
        if fam < 0.7:
            # aimed at the situation: two (4,2,2) and a class of six with O at a high level
            rC = gen_eight(rng, L, m5, m7, "422")
            rCp = gen_eight(rng, L, m5, m7, "422")
            kind = rng.choice(["222", "222", "33", "411", "411"])
            rK = gen_six(rng, L, m5, m7, kind, rng.choice([1, 2, 3]))
        else:
            rC = gen_eight(rng, L, m5, m7, rng.choice(["422", "any"]))
            rCp = gen_eight(rng, L, m5, m7, "any")
            rK = gen_six(rng, L, m5, m7, rng.choice(["222", "33", "411", "any"]), 1)
        def val(r):
            out = []
            for t in range(len(r[0])):
                res, md = [r[0][t]], [3 ** L]
                if m5 > 1:
                    res.append(r[1][t]); md.append(m5)
                if m7 > 1:
                    res.append(r[2][t]); md.append(m7)
                out.append(crt_value(res, md))
            return out
        C, Cp, K = val(rC), val(rCp), val(rK)
        check(C, Cp, K, n)
        n_tr += 1
        bump("triples on Z_%d" % n)
    print("triples:", n_tr, "seconds %.0f" % (time.time() - t0))
    for k in sorted(stats):
        print("  ", k, stats[k])
