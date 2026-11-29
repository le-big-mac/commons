"""Tests for the thirteen-element text.  usage: test13.py MODE SEED SECONDS
Every multiset is taken through all signings with first sign + (4096; every event tested is closed under negation), and
"bad at d" is decided from the definition for every divisor d of the modulus (lib13.badvecs).  Counts below are HALF counts
(signings with first sign +), i.e. units of 1/4096."""
import sys, time, random, json
import numpy as np
from lib13 import *
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); m = 13
E7FINE = True      # added for the later runs (seeds 31 and above): the finer statements of (E7)
D2CHECK = len(sys.argv) > 4     # a fourth argument (runs with seeds 51, 52): (D2) asserted as an equivalence
H5 = ((9, 1, 1, 1, 1), 0); H7 = ((7, 1, 1, 1, 1, 1, 1), 0); H11 = ((3,) + (1,) * 10, 0); H13 = ((1,) * 13, 0)
stats = dict(multisets=0, by_split={}, eq=0, eq_cond=0, split11=0, heavy5=0, heavy7=0, two_live5=0, second5_nonempty=0, three_live5=0,
             Ynonempty=0, Y5max=0, Y7max=0, maxN=0, max_total=0, max_noneq11=0, nos={}, levels5=0, levels7=0, levels11=0, levels13=0,
             N5max_nonheavy=0, N7max_nonheavy=0, maxtotal_other=0, III_checked=0, low_checked=0, struct_max={})
def OR(vs, H=4096):
    out = np.zeros(H, bool)
    for v in vs: out |= v
    return out
def analyse(B, n):
    bv = badvecs(B, n); divs = list(bv); fac = {d: factor(d) for d in divs}
    assert not bv[1].any()
    bad = OR(bv.values()); total = int(bad.sum())
    j0, sp, parts = split3(B, n); a3 = vp(n, 3)
    X = OR(bv[3 ** i] for i in range(1, a3 + 1))
    primes = [q for q in factor(n) if q >= 5]
    lv = {q: live(B, n, q) for q in primes}
    # Lemma P (third text): Bad = X u L_(q,i), i live
    L = {}
    for d in divs:
        ps = [p for p in fac[d] if p >= 5]
        if ps:
            q = max(fac[d]); i = fac[d][q]
            if i in lv[q]: L[(q, i)] = L.get((q, i), np.zeros(4096, bool)) | bv[d]
    assert (bad == (X | OR(L.values()))).all(), ('Lemma P', B, n)
    # Lemma 1
    t3 = term3(sp) * 4096
    assert X.sum() <= t3, ('Lemma 1', B, n, sp)
    if sp == (11, 1, 1): assert X.sum() == 462, ('Lemma 1 equality', B, n)
    # the levels of q >= 5, by structure
    for q in primes:
        levs = sorted(lv[q])
        for k, i in enumerate(levs):
            h = int(L.get((q, i), np.zeros(1)).sum())
            bound = min(lam(s, R) for s, R, _ in lv[q][i]) * 4096
            stats['levels%d' % q] += 1
            key = '%d:%s' % (q, min((lam(s, R), s, R) for s, R, _ in lv[q][i])[1:])
            if k == 0:
                sm = stats['struct_max'].get(key, [0, 0, str(bound)]); sm[0] += 1; sm[1] = max(sm[1], h); stats['struct_max'][key] = sm
            if q == 5:
                if k == 0: assert h <= bound, ('level', q, i, B, n, h, bound)
                elif k == 1:
                    stats['two_live5'] += 1
                    first = [(s, R) for s, R, _ in lv[5][levs[0]]]
                    if h:
                        stats['second5_nonempty'] += 1
                        assert first == [((5, 2, 2, 2, 2), 0)] and h <= 16, ('second level of 5', B, n, h)
                else:
                    stats['three_live5'] += 1; assert h == 0, ('third level of 5', B, n)
            elif q == 7:
                if k == 0: assert h <= bound, ('level', q, i, B, n, h, bound)
                else: assert h == 0, ('second level of 7', B, n)
            else: assert h <= bound, ('level', q, i, B, n, h, bound)
    # divisors prime to 3
    def alllive(e, lvd):
        return all(a in lvd[p] for p, a in factor(e).items())
    N = OR(bv[e] for e in divs if e % 3)
    Nq = {q: np.zeros(4096, bool) for q in (5, 7, 11, 13)}
    for e in divs:
        if e % 3 and e > 1 and alllive(e, lv): Nq[max(fac[e])] |= bv[e]
    assert (N == OR(Nq.values())).all(), ('N = union of N_q', B, n)
    def has(q, S): return q in lv and any((s, R) == S for i in lv[q] for s, R, _ in lv[q][i])
    heavy5, heavy7, h11, h13 = has(5, H5), has(7, H7), has(11, H11), has(13, H13)
    N5, N7, N11, N13 = (int(Nq[q].sum()) for q in (5, 7, 11, 13))
    assert N5 <= 126 and (N5 == 126) == heavy5 and (heavy5 or N5 <= 105), ('N_5', B, n, N5)
    assert N7 <= 35 and (N7 == 35) == heavy7 and (heavy7 or N7 <= 32), ('N_7', B, n, N7)
    assert N11 <= 3 and (N11 == 3) == h11 and N13 <= 1 and (N13 == 1) == h13, ('N_11, N_13', B, n)
    assert N.sum() <= 165, ('N', B, n)
    stats['maxN'] = max(stats['maxN'], int(N.sum()))
    if not heavy5: stats['N5max_nonheavy'] = max(stats['N5max_nonheavy'], N5)
    if not heavy7: stats['N7max_nonheavy'] = max(stats['N7max_nonheavy'], N7)
    stats['heavy5'] += heavy5; stats['heavy7'] += heavy7
    assert total <= 630, ('ABOVE 1260', B, n, total)
    stats['max_total'] = max(stats['max_total'], total)
    rec = stats['by_split'].setdefault(str(sp), [0, 0]); rec[0] += 1; rec[1] = max(rec[1], total)
    if sp != (11, 1, 1):
        assert total <= 613, ('Case A', B, n, total)
        stats['maxtotal_other'] = max(stats['maxtotal_other'], total)
        return total
    stats['split11'] += 1
    C, U1, U2 = parts; u1, u2 = U1[0], U2[0]
    for d in divs:
        j = vp(d, 3)
        if j > j0: stats['III_checked'] += 1; assert not bv[d].any(), ('j > j0', B, n, d)
        if 1 <= j < j0: stats['low_checked'] += 1; assert not (bv[d] & ~bv[d // 3 ** j]).any(), ('j < j0', B, n, d)
    II = OR(bv[d] for d in divs if vp(d, 3) == j0)
    assert (X == bv[3 ** j0]).all()
    assert (bad == (X | N | II)).all(), ('cover of case B', B, n)
    Y = II & ~X
    Bd = [B[i] for i in range(m) if i != u2]
    lvD = {q: live(Bd, n, q) for q in primes}
    if D2CHECK:
        # (D2) as an equivalence, for every divisor e prime to 3: eps bad at 3^j0 e  iff  eps(u1) = eps(u2), e | u1 - u2, eta(eps) bad at e for D
        A13 = signs(13); idxD = [i for i in range(m) if i != u2]
        bvD = badvecs(Bd, n, [e for e in divs if e % 3])
        eta = A13[:, idxD].copy(); eta[:, idxD.index(u1)] *= -1
        eta = eta * eta[:, :1]                      # a signing and its negative are bad together: first sign +
        row = (((1 - eta[:, 1:]) / 2) * (1 << np.arange(11))).sum(1).astype(np.int64)
        same = A13[:, u1] == A13[:, u2]
        for e in divs:
            if e % 3:
                want = (same & bvD[e][row]) if (B[u1] - B[u2]) % e == 0 else np.zeros(4096, bool)
                assert (bv[3 ** j0 * e] == want).all(), ('(D2)', B, n, e)
                stats['d2_pairs'] = stats.get('d2_pairs', 0) + 1; stats['d2_nonempty'] = stats.get('d2_nonempty', 0) + bool(want.any())
        stats['d2_multisets'] = stats.get('d2_multisets', 0) + 1
    Yq = {q: np.zeros(4096, bool) for q in (5, 7, 11, 13)}
    for d in divs:
        if vp(d, 3) == j0:
            e = d // 3 ** j0
            if e > 1 and alllive(e, lvD): Yq[max(fac[e])] |= bv[d] & ~X
    assert (Y == OR(Yq.values())).all(), ('Y = union of Y_q', B, n)
    Y5, Y7 = int(Yq[5].sum()), int(Yq[7].sum())
    assert not Yq[11].any() and not Yq[13].any(), ('Y_11', B, n)
    assert Y5 <= 4 and Y7 <= 3, ('Y_5, Y_7', B, n, Y5, Y7)
    assert N5 + Y5 <= 126 and (not heavy5 or Y5 == 0), ('N_5 + Y_5', B, n, N5, Y5)
    assert N7 + Y7 <= 38 and (heavy7 or N7 + Y7 <= 35), ('N_7 + Y_7', B, n, N7, Y7)
    stats['Ynonempty'] += bool(Y.any()); stats['Y5max'] = max(stats['Y5max'], Y5); stats['Y7max'] = max(stats['Y7max'], Y7)
    if heavy7 and E7FINE:
        # the finer statements of (E7): Y_7 empty unless u1, u2 in T_7; six signings iff the four conditions; otherwise at most four
        T7, S7s = [(ps[0], [c[0] for c in ps[1:]]) for i in lv[7] for s, R, ps in lv[7][i] if (s, R) == H7][0]
        both = u1 in T7 and u2 in T7
        cond = False
        if both:
            Ap = [B[i] for i in T7 if i != u2] + [B[S7s[0]]]
            lvA = live(Ap, n, 5)
            for k in lvA:
                if any((s, R) == ((3, 1, 1, 1, 1), 0) for s, R, _ in lvA[k]):
                    if len(set(B[i] % 5 ** k for i in S7s)) == 1 and (B[u1] - B[u2]) % 5 ** k == 0: cond = True
        assert both or Y7 == 0, ('(E7): Y_7 without u1, u2 in T_7', B, n)
        assert (Y7 == 3) == cond and (cond or Y7 <= 2), ('(E7): six signings', B, n, Y7, cond)
        stats['e7_checked'] = stats.get('e7_checked', 0) + 1; stats['e7_cond'] = stats.get('e7_cond', 0) + cond
        stats['e7_y4'] = stats.get('e7_y4', 0) + (Y7 == 2)
    eq = False
    if heavy5 and heavy7 and h11 and h13:
        S5 = [set(c[0] for c in ps[1:]) for i in lv[5] for s, R, ps in lv[5][i] if (s, R) == H5][0]
        S7 = [set(c[0] for c in ps[1:]) for i in lv[7] for s, R, ps in lv[7][i] if (s, R) == H7][0]
        eq = not (S5 & S7) and not ({u1, u2} & (S5 | S7))
    stats['eq_cond'] += eq; stats['eq'] += (total == 630)
    assert (total == 630) == eq, ('equality theorem', B, n, total, eq)
    if not eq:
        assert total <= 629; stats['max_noneq11'] = max(stats['max_noneq11'], total)
    return total

def digits_forced(parts, p, a, lev, deep=0.3):
    res = {}; digs = rng.sample(range(p), len(parts))
    for part, dg in zip(parts, digs):
        sub = tree_digits(rng, part, p, a, lev + 1, 0.4) if (lev + 1 < a and len(part) > 1 and rng.random() < deep) else {i: 0 for i in part}
        for i in part: res[i] = dg * p ** lev + sub[i]
    return res
def heavy_parts(p, singles=None):
    idx = list(range(m))
    if singles is None: singles = rng.sample(idx, p - 1)
    return [[i for i in idx if i not in singles]] + [[i] for i in singles]
def gen(n):
    f = factor(n)
    if mode == 'tree': return random_tree_multiset(rng, m, n)
    if mode == 'unif': return [rng.randrange(n) for _ in range(m)]
    cols = {}
    def tree(p): return tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    if mode in ('b', 'eq'):
        idx = list(range(m)); rng.shuffle(idx)
        u = idx[:2]
        if 3 in f: cols[3] = digits_forced(heavy_parts(3, u), 3, f[3], rng.randint(0, f[3] - 1))
        if mode == 'b':
            for p in f:
                if p != 3: cols[p] = tree(p)
        else:
            apart = rng.random() < 0.5
            s5 = idx[2:6] if apart else rng.sample(range(m), 4)
            s7 = idx[6:12] if apart else rng.sample(range(m), 6)
            if apart and rng.random() < 0.3:      # near miss: one single moved
                if rng.random() < 0.5: s5 = s5[:3] + [rng.choice(u + s7)]
                else: s7 = s7[:5] + [rng.choice(u + s5)]
            for p in f:
                if p == 3: continue
                r = rng.random()
                if p == 5: cols[p] = digits_forced(heavy_parts(5, s5), 5, f[5], rng.randint(0, f[5] - 1)) if r < 0.9 else tree(p)
                elif p == 7: cols[p] = digits_forced(heavy_parts(7, s7), 7, f[7], rng.randint(0, f[7] - 1)) if r < 0.9 else tree(p)
                elif p == 11: cols[p] = digits_forced(heavy_parts(11), 11, f[11], 0) if r < 0.85 else tree(p)
                elif p == 13: cols[p] = digits_forced(heavy_parts(13), 13, f[13], 0) if r < 0.9 else tree(p)
    if mode == 'y4':
        # built for the case |Y_7| = 4 of (E7): heavy at 7 with u1, u2 in T_7, and A' = (T_7 \ {u2}) + b0 laid as a full group
        # (1,1,1,1,1) of 5 at level 2 with its two other elements congruent in another group; near misses in one of four
        if f.get(5, 0) < 2 or 7 not in f or 3 not in f: return None
        idx = list(range(m)); rng.shuffle(idx)
        u1, u2 = idx[0], idx[1]; ts = idx[2:7]; S7 = idx[7:13]; b0 = S7[0]
        cols[3] = digits_forced([[i for i in idx if i not in (u1, u2)], [u1], [u2]], 3, f[3], rng.randint(0, f[3] - 1))
        cols[7] = digits_forced([[u1, u2] + ts] + [[s] for s in S7], 7, f[7], rng.randint(0, f[7] - 1))
        Ap = [u1] + ts + [b0]; rng.shuffle(Ap); five, pair = Ap[:5], Ap[5:]
        c0, c1 = rng.sample(range(5), 2); dg = rng.sample(range(5), 5); g = rng.randrange(5); r5 = {}
        for t, i in enumerate(five): r5[i] = c0 + 5 * dg[t]
        for i in pair: r5[i] = c1 + 5 * g
        r5[u2] = r5[u1]
        for s in S7: r5[s] = r5[b0]
        if rng.random() < 0.25: r5[rng.randrange(m)] = rng.randrange(25)
        cols[5] = r5
        for p in f:
            if p not in (3, 5, 7): cols[p] = tree(p)
    if mode == 'nos':
        # a structure of 5 without single element at the first level of 5; the rest tree-shaped
        s, R = rng.choice([((5, 2, 2, 2, 2), 0), ((5, 2, 2, 2, 2), 0), ((4, 3, 2, 2, 2), 0), ((3, 3, 3, 2, 2), 0), ((3, 2, 2, 2, 2), 2), ((2, 2, 2, 2, 2), 3)])
        idx = list(range(m)); rng.shuffle(idx); parts = []; pos = 0
        for r in s: parts.append(idx[pos:pos + r]); pos += r
        out = idx[pos:]; a = f[5]
        if R == 0:
            if s == (5, 2, 2, 2, 2) and a >= 2 and rng.random() < 0.8:
                digs = rng.sample(range(5), 5); res = {}
                d2 = rng.sample(range(5), 5)
                for t, part in enumerate(parts):
                    for k, i in enumerate(part):
                        res[i] = digs[t] + 5 * (d2[k] if t == 0 else (0 if rng.random() < 0.9 else rng.randrange(5)))
                        if a > 2: res[i] += 25 * (0 if rng.random() < 0.8 else rng.randrange(5))
                cols[5] = res
            else: cols[5] = digits_forced(parts, 5, a, 0)
        else:
            if a < 2: return None
            # level 2 of 5: the full group in one class modulo 5, the R others in another class modulo 5
            g = digits_forced(parts, 5, a, 1); c0, c1 = rng.sample(range(5), 2)
            o = tree_digits(rng, out, 5, a, 1, 0.3) if rng.random() < 0.5 else {i: 0 for i in out}
            cols[5] = {**{i: c0 + g[i] for i in g}, **{i: c1 + o[i] for i in out}}
        for p in f:
            if p != 5: cols[p] = tree(p)
    ps = list(f); mods = [p ** f[p] for p in ps]
    B = [crt([cols[p][i] for p in ps], mods) for i in range(m)]
    sh = rng.randrange(n)
    return [(b + sh) % n for b in B]

MODULI = {'tree': [15, 45, 75, 105, 105, 315, 525, 735, 1155, 1575, 2205, 3465, 5775, 15015, 135, 225, 35, 385, 5005],
          'unif': [15, 21, 35, 45, 75, 105],
          'b': [105, 105, 315, 315, 525, 735, 1155, 1575, 3465, 15015, 945, 2205],
          'eq': [15015, 15015, 15015, 45045, 75075, 105105, 1155, 105, 315],
          'y4': [525, 525, 1575, 5775, 75075, 3675],
          'nos': [15, 45, 75, 75, 225, 225, 105, 525, 525, 1575, 375]}[mode]
t0 = time.time(); bymod = {}
while time.time() - t0 < secs:
    n = rng.choice(MODULI); B = gen(n)
    if B is None: continue
    analyse(B, n); stats['multisets'] += 1; bymod[n] = bymod.get(n, 0) + 1
stats['by_modulus'] = bymod; stats['mode'] = mode; stats['seed'] = seed; stats['seconds'] = round(time.time() - t0, 1); stats['failures'] = 0
sm = stats.pop("struct_max"); print(json.dumps(stats, sort_keys=True))
print("first live level by structure: structure, multisets, largest half count met, bound")
for k in sorted(sm): print("  ", k, sm[k][0], sm[k][1], sm[k][2])
