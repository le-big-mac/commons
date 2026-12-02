"""P24: tests of Lemmas P166, P148, P1210 and of the facts about single classes that their proofs use, by exact counts.
usage: pairs24p.py SEED SECONDS WHAT [MOD ...] [seed=N:x1,x2,...]      WHAT: p166 | p148 | p1210
For the two classes C, K (multisets on one odd modulus) the sets of signings bad at each divisor > 1 are formed
exactly (tlibp24.bad_table, which is T22's tlib22.bad_table: all 2^r signings of a class; a random functional first,
then the whole integer vector).  Counted: the pairs (eta, eta') of bad signings, both bad at one common divisor > 1,
not both of sum 0.  ASSERTED for every pair of classes met:
  (1) the count is at most the number of the CASE of the proof in which the pair lies (case_cap: by the split levels,
      the 3-splits and whether O_K is empty, decided from the count), and that number is at most the lemma's number;
  (2) for each class the facts used (class_facts): |O| at most the number of its 3-split in the table read from the
      text (sixteen, fourteen, twelve), N1's Theorem 5 (ten), Lemma S8 (eight), Lemma K6 (six); |N'| at most 136, 34, 8,
      2, 0, 0; a signing of O outside N' is bad only at divisors d with v_3(d) >= the split level; |III| at most
      t (the product of the b's, or 2 o with a class of odd size); the signings of sum 0 bad from the split level on
      number at most the M of Lemma K6, S8, M10 (b), M12.
Starts: classes from random trees of 3-splits or from small palettes (T22's start), then a climb of 40 steps."""
import sys, time, random
import numpy as np
import libp24 as lib, tlibp24 as tl, lists24p as L
import added24p as AD          # ADDED AFTER THE REPORTS: the referees' clauses, asserted with their steps on the pairs of their cases
INF = 10 ** 9
SIZES_ALL = {'p166': (16, 6), 'p148': (14, 8), 'p1210': (12, 10)}
OT = {16: L.o16, 14: L.o14, 12: L.o12, 10: L.o10}
_T = {}
def tab(A, n):
    key = (tuple(A), n)
    if key not in _T:
        if len(_T) > (40 if len(A) >= 16 else 300): _T.clear()
        divs = [d for d in lib.divisors(n) if d > 1]; t = tl.bad_table(A, divs)
        _T[key] = (divs, np.array([t[d] for d in divs]), tl.signs(len(A)).sum(axis=1))
    return _T[key]
def class_facts(A, n):
    """asserts the facts about one class; returns (j, 3-split, |O|, O empty?)"""
    r = len(A); divs, T, s = tab(A, n); j, sp, parts = tl.split3(A, n); jj = INF if j is None else j
    v = np.array([tl.v3(d) for d in divs]); bad = T.any(axis=0); Oset = bad & (s != 0); o = int(Oset.sum())
    prime3 = v == 0
    Np = (T[prime3].any(axis=0) if prime3.any() else np.zeros(len(s), dtype=bool)) & (s != 0); npr = int(Np.sum())
    low = v < jj
    lowbad = (T[low].any(axis=0) if low.any() else np.zeros(len(s), dtype=bool)) & (s != 0) & ~Np
    assert not lowbad.any(), ('a signing of O outside N\' bad below the split level', A, n)
    hi = v > jj; III = int(T[hi].any(axis=0).sum()) if hi.any() else 0
    ge = v >= jj; Zge = int((T[ge].any(axis=0) & (s == 0)).sum()) if ge.any() else 0
    if r in OT:
        assert o <= OT[r][sp], ('O above the table', A, n, sp, o, OT[r][sp])
        assert npr <= L.NP[r], ('N\'', A, n, npr)
        assert III <= L.tIII(sp, OT[r]), ('III', A, n, sp, III, L.tIII(sp, OT[r]))
        if r == 10: assert Zge <= L.M10[sp], ('M10', A, n, sp, Zge)
        if r == 12: assert Zge <= L.M12[sp], ('M12', A, n, sp, Zge)
    elif r == 8:
        assert npr == 0 and o <= 8
        if sp in L.S8:
            if L.S8[sp] is None: assert o + Zge <= 8, ('S8 (6,1,1)', A, n, o, Zge)
            else: assert o <= L.S8[sp][0] and Zge <= L.S8[sp][1], ('S8', A, n, sp, o, Zge)
        else: assert o == 0, ('S8: O not empty', A, n, sp, o)
    elif r == 6:
        assert npr == 0 and o <= L.K6[sp][0] and Zge <= L.K6[sp][1], ('K6', A, n, sp, o, Zge)
    return jj, sp, o, npr, III, Zge
def case_cap(what, cls, n):
    jC, sC, oC_true, _, _, _ = class_facts(cls[0], n); jK, sK, oK_true, _, _, _ = class_facts(cls[1], n)
    b, Z, NP = L.b, L.Z, L.NP
    if what == 'p166':
        o = L.o16[sC]
        if oK_true == 0: return 20 * o, 'O_K empty'
        if jK <= jC: return 2 * (Z(16) + o) + 8 * o + 12 * min(NP[16], o), 'j_K <= j_C'
        return 2 * L.tIII(sC, L.o16) + 20 * o, 'j_K > j_C'
    if what == 'p148':
        o = L.o14[sC]
        if oK_true == 0: return 70 * o, 'O_K empty'
        y = min(NP[14], o)
        if jK <= jC:
            if L.S8[sK] is None: return max(oo * (Z(14) + o) + (o - y) * (8 - oo) + y * 70 for oo in range(1, 9)), 'j_K <= j_C'
            oK, M = L.S8[sK]; return oK * (Z(14) + o) + (o - y) * M + y * 70, 'j_K <= j_C'
        oK = 8 if L.S8[sK] is None else L.S8[sK][0]
        return oK * L.tIII(sC, L.o14) + 70 * o, 'j_K > j_C'
    oC, oK = L.o12[sC], L.o10[sK]; x = min(NP[10], oK); y = min(NP[12], oC)
    if jC < jK:
        t = L.tIII(sC, L.o12); return (oK - x) * t + x * (Z(12) + oC) + Z(10) * oC, 'j_C < j_K'
    ge = (Z(12) + oC) * oK + (oC - y) * L.M10[sK] + y * Z(10)
    if jK < jC or jK == INF:
        if jK < jC and sK == (6, 2, 2): ge = min(ge, L.P1210_top(sC))          # Remark 9
        return ge, 'j_K < j_C'
    eq = oC * oK + (oC - y) * L.M10[sK] + y * Z(10) + (oK - x) * L.M12[sC] + x * Z(12)
    return min(ge, eq), 'equal levels'
def count(cls, n):
    (divs, T0, s0), (_, T1, s1) = tab(cls[0], n), tab(cls[1], n)
    M = (T0.astype(np.int32).T @ T1.astype(np.int32)) > 0
    M &= ~((s0 == 0)[:, None] & (s1 == 0)[None, :])
    return int(M.sum())
if __name__ == '__main__':
    seed, secs, what = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    SEEDC = None; SEEDK = None
    for _x in sys.argv[4:]:
        if _x.startswith("seed="): _a, _b = _x[5:].split(":"); SEEDC = (int(_a), [int(t) for t in _b.split(",")])
        if _x.startswith("seedk="): _a, _b = _x[6:].split(":"); SEEDK = (int(_a), [int(t) for t in _b.split(",")])      # the class K is this multiset (scaled to the modulus) in every start, and stays
    MODS = [int(x) for x in sys.argv[4:] if "=" not in x] or [81, 243, 729, 135, 405, 1215, 189, 567]
    rng = random.Random(seed); SIZES = SIZES_ALL[what]
    CAP = {'p166': L.P166, 'p148': L.P148, 'p1210': L.P1210}[what]()[0]
    def start(n):
        if SEEDK:
            assert n % SEEDK[0] == 0 and len(SEEDK[1]) == SIZES[1]
            return [tl.built_class(rng, n, SIZES[0], lead=[0] * rng.choice([0, 1, 1, 2, 2, 3]), palsize=rng.choice([1, 1, 2, 3]), pairs=rng.choice([0.5, 1.0])), [(x * (n // SEEDK[0])) % n for x in SEEDK[1]]]
        if SEEDC:
            assert n % SEEDC[0] == 0 and len(SEEDC[1]) == SIZES[0]
            return [[(x * (n // SEEDC[0])) % n for x in SEEDC[1]], tl.built_class(rng, n, SIZES[1], lead=[0] * rng.choice([0, 1, 1, 2, 2, 3]), palsize=rng.choice([1, 1, 2, 3]), pairs=rng.choice([0.5, 1.0]))]
        if rng.random() < 0.6:
            cls = []
            for r in SIZES:
                lead = [0] * rng.choice([0, 0, 1, 1, 2]); cls.append(tl.built_class(rng, n, r, lead=lead, palsize=3))
            return cls
        qs = [q for p, q in lib.ppfac(n)]; cls = []
        for r in SIZES:
            pal = {q: rng.sample(range(q), rng.randint(1, min(q, 5))) for q in qs}; A = []
            while len(A) < r:
                v = tl.crt([(q, rng.choice(pal[q])) for q in qs])
                A += [v] * (2 if len(A) + 2 <= r and rng.random() < 0.75 else 1)
            cls.append(A)
        return cls
    t0 = time.time(); best = (0, None); nb = 0; hist = {}; near = (10 ** 9, None); bycase = {}; extra = {}
    def note_extra(cl, n, v):
        lab = AD.extra_checks(what, cl, n, tab, count)
        if lab:
            e = extra.setdefault(lab, [0, 0, None]); e[0] += 1
            if v > e[1]: e[1] = v; e[2] = (n, [sorted(A) for A in cl])
    while time.time() - t0 < secs:
        n = rng.choice(MODS); cls = start(n); cur = count(cls, n); nb += 1
        cc, word = case_cap(what, cls, n); assert cur <= cc <= CAP, (cls, n, cur, cc)
        note_extra(cls, n, cur)
        for _ in range(40):
            if time.time() - t0 > secs: break
            new = [list(A) for A in cls]; t = 1 if SEEDC else (0 if SEEDK else rng.randrange(2)); i = rng.randrange(len(new[t])); old = new[t][i]
            x = rng.choice([rng.randrange(n), new[t][rng.randrange(len(new[t]))], (old + (n // rng.choice([p for p, q in lib.ppfac(n)])) * rng.randrange(1, 3)) % n, (old + 9 * rng.randrange(n // 9)) % n, (old + 3 * rng.randrange(n // 3)) % n])
            for jx in [jj for jj in range(len(new[t])) if new[t][jj] == old][:(2 if rng.random() < 0.8 else 1)]: new[t][jx] = x
            v = count(new, n); nb += 1; cc, word = case_cap(what, new, n); assert v <= cc <= CAP, (new, n, v, cc)
            note_extra(new, n, v)
            if v > bycase.get(word, (0,))[0]: bycase[word] = (v, cc, n, [sorted(A) for A in new])
            if v and cc - v < near[0]: near = (cc - v, (n, [sorted(A) for A in new], v, cc, word))
            if v >= cur: cls, cur = new, v
        if cur > best[0]: best = (cur, (n, [sorted(A) for A in cls], [tl.split3(A, n)[:2] for A in cls]))
        hist[cur] = hist.get(cur, 0) + 1
    print('%s: sizes %s, seed %d%s, moduli %s: %d counts in %.0f seconds, no assertion failed; the lemma\'s number %d; the largest count met %d at %s' % (what, SIZES, seed, (', the class C fixed (scaled from Z_%d): %s' % SEEDC if SEEDC else '') + (', the class K fixed (scaled from Z_%d): %s' % SEEDK if SEEDK else ''), MODS, nb, time.time() - t0, CAP, best[0], best[1]))
    print('   nearest to the number of its own case: %d below, at %s' % near)
    for word, (v, cc, n, cl) in sorted(bycase.items()): print('   case "%s": the largest count met %d (the number of its case: %d) on Z_%d at %s' % (word, v, cc, n, cl))
    for lab, (k, v, where) in sorted(extra.items()): print('   ADDED AFTER THE REPORTS, asserted with its step: "%s" on %d pairs; the largest count there %d at %s' % (lab, k, v, where))
    if not extra: print('   ADDED AFTER THE REPORTS: no pair of an added case was met')
    print('   the best count of each start (the five largest, with the number of starts): %s' % sorted(hist.items(), reverse=True)[:5])
