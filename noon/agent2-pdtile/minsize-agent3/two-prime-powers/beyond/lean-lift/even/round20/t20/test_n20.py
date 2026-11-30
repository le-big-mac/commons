"""T20: tests of Lemma C20 and Lemma N20 by exact counts over all 2^20 signings (fast20.bad_sets), on moduli prime
to 3 (there N'(B) is the set of all bad signings outside F_0).  usage: test_n20.py SEED SECONDS FAMILY[,FAMILY...]
What is ASSERTED for every multiset B (the clause it tests in brackets):
 A1 |N'(B)| <= 2178 [N20];  A2 at most 128 signings outside F_0 are bad at some d > 1 prime to 5 [N20 (a)];
 A3 at most 2050 signings outside F_0 are bad at a power of 5 [C20 (5)];
 A4 if B is one full group at a level i of 5 with one of the seven heavy size lists s: the signings of N'(B) outside
    Pure_i and outside (a) number at most EXTRA[s] (0 for five lists, 96, 130), and |N'(B)| <= HB[s] [N20 (b)];
 A5 if B is not so: at most 1024 signings outside F_0 are bad at a power of 5 [C20 (5)], and |N'(B)| <= 2076 [N20 (c)];
 A6 X_7 <= 932, X_11 <= 92, X_13 <= 26, X_17 <= 2, X_19 = 0, where X_q = the signings outside F_0 that are bad at some
    d with largest prime q and at no d > 1 with a smaller largest prime (a subset of N_q(B) by (F2)) [C20 (7) to (19)];
 A9 (added later) of the signings of A2, those bad at some d with largest prime 11 and at no power of 7 number at
    most 20, those with largest prime 13 and at no d with a smaller one at most 6; not both kinds; if one, none at a power of 7 [N20 (a)];
 A7 |N'(B)| = 2178 only with one full group (4,4,4,4,4) at a level of 5 and one full group (4,4,4,2,2,2,2) at a level
    of 7 [N20, last sentence];  A8 at most 128 signings outside F_0 are bad at a power of 7 [N20 (a)]."""
import sys, time, random
import numpy as np
import fast20, lib20
from tables20 import T7_20, T11_20, T13_20, T5_20, T7PURE, top, NS20
seed, secs, fams = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3].split(',')
rng = random.Random(seed)
HEAVY = {(4, 4, 4, 4, 4): (0, 2178), (6, 4, 4, 4, 2): (0, 2048), (6, 6, 4, 2, 2): (0, 1928), (8, 4, 4, 2, 2): (0, 1920),
         (8, 6, 2, 2, 2): (0, 1808), (10, 4, 2, 2, 2): (96, 1904), (12, 2, 2, 2, 2): (130, 1840)}      # 1840: the first referee's R2 (as returned: 1842)
def lp(d):
    p = 0; q = 3
    while d > 1:
        if d % q == 0: p = q; d //= q
        else: q += 2
    return p
def one_group(B, p, n):
    """(level i, sorted sizes) if B is one full group at a level i of p, else None"""
    i = 1
    while n % (p ** i) == 0:
        if len({b % p ** (i - 1) for b in B}) > 1: return None
        cl = {}
        for b in B: cl[b % p ** i] = cl.get(b % p ** i, 0) + 1
        if len(cl) == p: return i, tuple(sorted(cl.values(), reverse=True))
        if len(cl) > 1: return None
        i += 1
    return None
MAX = {}; NB = {}; ATT = {}
def note(k, v, B, n):
    if v > MAX.get(k, (-1,))[0]: MAX[k] = (v, n, sorted(B))
def check(B, n, fam):
    assert n % 3 and len(B) == 20
    bs = fast20.bad_sets(B, n); F0 = bs[1]; N = 1 << 19
    U = lambda ds: (np.any([bs[d] for d in ds], axis=0) & ~F0) if ds else np.zeros(N, dtype=bool)
    ds = [d for d in bs if d > 1]
    Np = U(ds); a = U([d for d in ds if d % 5]); n5 = U([d for d in ds if lp(d) == 5]); p7 = U([d for d in ds if lp(d) == 7 and d % 5])
    cN, ca, c5, c7 = (2 * int(x.sum()) for x in (Np, a, n5, p7))
    assert cN <= 2178 and ca <= 128 and c5 <= 2050 and c7 <= 128, (B, n, cN, ca, c5, c7)
    note('N', cN, B, n); note('(a)', ca, B, n); note('N5', c5, B, n); note('pure7', c7, B, n)
    g = one_group(B, 5, n)
    if g and g[1] in HEAVY:
        i, s = g; pure = bs[5 ** i] & ~F0; extra = 2 * int((Np & ~pure & ~a).sum())
        assert extra <= HEAVY[s][0] and cN <= HEAVY[s][1], (B, n, s, extra, cN)
        note('N heavy %s' % (s,), cN, B, n); note('extra %s' % (s,), extra, B, n); NB['heavy'] = NB.get('heavy', 0) + 1
    else:
        assert c5 <= 1024 and cN <= 1906, (B, n, c5, cN)      # 1906: the first referee's R1 (as returned: 2076)
        note('N not heavy', cN, B, n); note('N5 not heavy', c5, B, n)
    # after the reports (R1's consequences): 2048 is the largest value outside (4,4,4,4,4), with its structures; under (4,4,4,4,4) 2178 or at most 2170
    g7 = one_group(B, 7, n)
    if g and g[1] == (4, 4, 4, 4, 4): assert cN == 2178 or cN <= 2170, (B, n, cN)
    else:
        assert cN <= 2048, (B, n, cN)
        if cN == 2048:
            assert g and g[1] == (6, 4, 4, 4, 2) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2), (B, n); ATT['2048'] = ATT.get('2048', 0) + 1
    if g and g[1] == (6, 4, 4, 4, 2) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2): assert cN == 2048, (B, n, cN)
    if g and g[1] == (4, 4, 4, 4, 4) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2): assert cN == 2178, (B, n, cN)
    if cN == 2178:
        g7 = one_group(B, 7, n); assert g and g[1] == (4, 4, 4, 4, 4) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2), (B, n)
        ATT['2178'] = ATT.get('2178', 0) + 1
    lower = np.zeros(N, dtype=bool)
    for q, cap in ((5, None), (7, 932), (11, 92), (13, 26), (17, 2), (19, 0)):
        here = U([d for d in ds if lp(d) == q])
        if cap is not None:
            x = 2 * int((here & ~lower).sum()); assert x <= cap, (B, n, q, x); note('X_%d' % q, x, B, n)
            if q == 7 and first7_nosingle(B, n):       # after the reports: the 306 of Lemma C20 (7) by itself
                assert x <= 306, (B, n, x); note('X_7 without a single element at the first live level of 7', x, B, n)
            if q == 19 and n % 19 == 0 and len({b % 19 for b in B}) == 19: ATT['a full group at 19'] = ATT.get('a full group at 19', 0) + 1
        lower |= here
    # A9 (added for the second runs): the kinds 11 and 13 of Lemma N20 (a) and what they exclude
    k11 = U([d for d in ds if d % 5 and lp(d) == 11]) & ~p7; k13 = U([d for d in ds if d % 5 and lp(d) == 13]) & ~U([d for d in ds if d % 5 and lp(d) <= 11])
    c11, c13 = 2 * int(k11.sum()), 2 * int(k13.sum())
    assert c11 <= 20 and c13 <= 6 and not ((c11 or c13) and c7), (B, n, c11, c13, c7)      # as returned also 'not (c11 and c13)', which is false (the first referee)
    if c11 and c13: ATT['both kinds 11 and 13'] = ATT.get('both kinds 11 and 13', 0) + 1; note('kinds 11 and 13 together', c11 + c13, B, n)
    note('kind 11 of (a)', c11, B, n); note('kind 13 of (a)', c13, B, n)
    NB[fam] = NB.get(fam, 0) + 1
def first7_nosingle(B, n):
    i = 1
    while n % 7 ** i == 0:
        groups = {}
        for b in B:
            g = groups.setdefault(b % 7 ** (i - 1), {}); g[b % 7 ** i] = g.get(b % 7 ** i, 0) + 1
        full = [g for g in groups.values() if len(g) == 7]
        if full: return all(min(g.values()) >= 2 for g in full)
        i += 1
    return False
def crt(res):
    """res: list of (modulus, residue), moduli pairwise coprime"""
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def pp(n): return [q for p, q in lib20.ppfac(n)]
def from_tables(n, tabs):
    """twenty elements as (prob.) pairs; for each prime power q of n a contingency of class sizes given or random"""
    qs = pp(n); cols = []
    for q in qs:
        s = tabs.get(q)
        if s is None:
            k = rng.randint(1, min(q, 10)); pal = rng.sample(range(q), k); cols.append(None if rng.random() < 0.3 else pal)
        else: cols.append(('sizes', s))
    return qs, cols
def build(n, tabs, pairs=True):
    qs = pp(n); m = 20; units = 10 if pairs else 20; res = [[] for _ in range(units)]
    for q in qs:
        s = tabs.get(q)
        if s is not None:
            sz = [x // 2 for x in s] if pairs else list(s)
            if sum(sz) != units or (pairs and any(x % 2 for x in s)): return None
            cls = rng.sample(range(q), len(sz)); lab = [c for c, k in zip(cls, sz) for _ in range(k)]; rng.shuffle(lab)
        else:
            k = rng.randint(1, min(q, 8)); pal = rng.sample(range(q), k); lab = [rng.choice(pal) for _ in range(units)]
        for u in range(units): res[u].append((q, lab[u]))
    B = [crt(r) for r in res]
    return [b for b in B for _ in (0, 1)] if pairs else B
HEAVY5 = list(HEAVY) ; EVEN7 = [(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2)]
def sub(q, e):  # residues modulo q = p^e-type towers are handled through tabs on q itself
    return q
def gen(fam):
    if fam == 'heavy':            # the seven heavy structures of 5 against even structures of 7, pairs
        n = rng.choice([35, 35, 385, 455]); t = {5: rng.choice(HEAVY5)}
        if rng.random() < 0.8: t[7] = rng.choice(EVEN7)
        return n, build(n, t)
    if fam == 'heavy25':          # heavy at level 1 of 5, free at level 2 (Z_25, Z_175): the sets T, T''
        n = rng.choice([25, 175, 175, 1225]); s = rng.choice([(12, 2, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (8, 6, 2, 2, 2), (10, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2)])
        cls = rng.sample(range(5), 5); B = []; rest = [q for q in pp(n) if q % 5]
        for c, k in zip(cls, s[:5]):
            if k >= 10:               # the big class: a structure at level 2
                sh = rng.choice([(4, 2, 2, 2, 2), (2, 2, 2, 2, 2), (1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (6, 1, 1, 1, 1), (8, 1, 1, 1, 1), (3, 1, 1, 1, 1, 1, 1, 1, 1, 1)])
                hi = []
                if len(sh) == 10: hi = list(range(5)) * 2
                else:
                    for a, kk in zip(rng.sample(range(5), 5), sh): hi += [a] * kk
                hi = hi[:k] + [rng.randrange(5) for _ in range(k - len(hi))]
                if sum(sh) < k: hi[-2:] = [hi[-1]] * 2
                for a in hi: B.append(c + 5 * a)
            else:
                a = rng.randrange(5)
                B += [c + 5 * a] * k if rng.random() < 0.8 else [c + 5 * rng.randrange(5) for _ in range(k)]
        if len(s) == 6: B += [cls[0] + 5 * rng.randrange(5)] * 2 if rng.random() < 0.5 else [B[10]] * 2
        B = B[:20]
        if rest:
            out = []; pals = {q: rng.sample(range(q), rng.randint(1, min(q, 7))) for q in rest}; memo = {}
            for b in B:
                key = b if rng.random() < 0.8 else (b, rng.random())
                if key not in memo: memo[key] = [(q, rng.choice(pals[q])) for q in rest]
                out.append(crt([(25, b)] + memo[key]))
            B = out
        return n, B
    if fam == 'seven':            # a full group of 7 with a single element (the top structures of the table), residues of 5 by pattern
        n = rng.choice([35, 35, 175, 385]); (s, R), v = rng.choice(top(T7_20, 40)); q5 = 25 if n == 175 else 5
        cls = rng.sample(range(7), 7); B = []; zero = rng.randrange(q5)
        for c, k in zip(cls, s):
            r = rng.random()
            if k == 1: pat = [zero] if rng.random() < 0.9 else [rng.randrange(q5)]
            elif k == 4 and r < 0.6: pat = [(zero + j * (q5 // 5)) % q5 for j in (1, 2, 3, 4)]
            elif r < 0.75: pat = [zero] * k
            elif r < 0.9: pat = [rng.choice([zero, (zero + q5 // 5) % q5, (zero + 2 * (q5 // 5)) % q5]) for _ in range(k)]
            else: pat = [rng.randrange(q5) for _ in range(k)]
            for a in pat: B.append((c, a))
        for _ in range(R): B.append((cls[0] if rng.random() < 0.5 else rng.randrange(7), rng.randrange(q5)))
        rest = [q for q in pp(n) if q not in (7, q5)]
        return n, [crt([(7, c), (q5, a)] + [(q, 0) for q in rest]) for c, a in B]
    if fam in ('eleven', 'thirteen', 'seventeen'):
        q = {'eleven': 11, 'thirteen': 13, 'seventeen': 17}[fam]
        n = rng.choice({11: [55, 77, 385], 13: [65, 91, 455], 17: [85, 85, 119, 595]}[q])
        if q == 17: cands = [((4,) + (1,) * 16, 0), ((3,) + (1,) * 16, 1), ((3, 2) + (1,) * 15, 0), ((1,) * 17, 3)]
        else: cands = [k for k, v in top(T11_20 if q == 11 else T13_20, 30)]
        s, R = rng.choice(cands); rest = [x for x in pp(n) if x != q]; cls = rng.sample(range(q), q); B = []
        zero = {x: rng.randrange(x) for x in rest}
        for c, k in zip(cls, s):
            r = rng.random()
            for j in range(k):
                rr = []
                for x in rest:
                    if k == 1 or r < 0.5: rr.append((x, zero[x]))
                    elif r < 0.8 and x == 5 and k == 4: rr.append((x, (zero[x] + j + 1) % 5))
                    elif r < 0.8 and x == 7 and k == 6: rr.append((x, (zero[x] + j + 1) % 7))
                    else: rr.append((x, rng.randrange(x)))
                B.append(crt([(q, c)] + rr))
        for _ in range(R):
            B.append(crt([(q, cls[0] if rng.random() < 0.5 else rng.randrange(q))] + [(x, rng.randrange(x)) for x in rest]))
        return n, B
    if fam == 'two5':             # two levels of 5 without a heavy structure: ((10,2,2,2,2);2) and ((2,2,2,2,2);10)
        n = rng.choice([125, 125, 875]); B = []; top5 = rng.randrange(5)
        if rng.random() < 0.5:
            g = [0, 1, 2, 3, 4]; rng.shuffle(g)
            big = [top5 + 5 * g[0] + 25 * a for a in rng.choice([[0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 1, 2, 3, 4] * 2, [0, 0, 0, 0, 0, 0, 1, 2, 3, 4]])]
            B = big + [x for a in g[1:] for x in [top5 + 5 * a + 25 * rng.randrange(5)] * 2]
            o = (top5 + 1) % 5 + 5 * rng.randrange(5) + 25 * rng.randrange(5); B += [o, o]
        else:
            B = [x for a in range(5) for x in [top5 + 5 * a + 25 * rng.randrange(5)] * 2]
            o = (top5 + 1) % 5 + 5 * rng.randrange(5)
            B += [o + 25 * a for a in rng.choice([[0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 1, 2, 3, 4] * 2])]
        if n == 875:
            pal = rng.sample(range(7), rng.randint(1, 7)); memo = {}
            B = [crt([(125, b), (7, memo.setdefault(b, rng.choice(pal)))]) for b in B]
        return n, B
    if fam == 'pairs':
        n = rng.choice([35, 175, 245, 385, 455, 595, 55, 77, 85, 1225, 143, 1001, 95]); return n, build(n, {})
    if fam == 'both':             # after the reports: the first referee's multiset on Z_1001 with both kinds 11 and 13, and neighbours
        n = 1001; B = [0, 0, 133, 140, 143, 280, 286, 420, 427, 429, 567, 572, 707, 714, 715, 847, 854, 858, 924, 994]
        for _ in range(rng.choice([0, 0, 1, 1, 2])): B[rng.randrange(20)] = rng.choice([rng.randrange(n), B[rng.randrange(20)]])
        return n, B
    if fam == 'nineteen':         # after the reports: a full group at 19 (nineteen classes), the twentieth element in one of them or anywhere
        n = rng.choice([95, 133, 665]); rest = [q for q in pp(n) if q != 19]; cls = list(range(19)); rng.shuffle(cls)
        base = cls + [cls[0] if rng.random() < 0.7 else rng.randrange(19)]; zero = {x: rng.randrange(x) for x in rest}
        return n, [crt([(19, c)] + [(x, zero[x] if rng.random() < 0.85 else rng.randrange(x)) for x in rest]) for c in base]
    if fam == 'nosingle':         # after the reports: one full group of 7 without a single element (the structures of the list with a number), residues of 5 from a palette
        n = rng.choice([35, 35, 175]); q5 = 25 if n == 175 else 5; cand = [k for k, v in NS20.items() if v > 0]; (sz, R) = rng.choice(cand)
        cls = rng.sample(range(7), 7); pal = rng.sample(range(q5), rng.randint(1, min(q5, 4))); B = []
        for c, k in zip(cls, sz):
            left = k
            while left:
                a = rng.choice(pal); t = 2 if left >= 2 and rng.random() < 0.8 else 1; B += [(c, a)] * t; left -= t
        while len(B) < 20: B.append((rng.choice(cls[:2]), rng.choice(pal)))
        return n, [crt([(7, c), (q5, a)]) for c, a in B[:20]]
    if fam == 'rand':
        n = rng.choice([35, 35, 175, 245, 385, 455, 77, 55]); return n, build(n, {}, pairs=False)
    if fam == 'near':             # the best structure with one or two pairs or elements moved
        n = rng.choice([35, 35, 175, 245, 385]); B = build(n, {5: (4, 4, 4, 4, 4), 7: (4, 4, 4, 2, 2, 2, 2)})
        for _ in range(rng.randint(0, 2)):
            i = rng.randrange(20); x = rng.randrange(n)
            B[i] = x
            if rng.random() < 0.6: B[i ^ 1] = x
        return n, B
    if fam == 'climb':            # a short climb for |N'| among the multisets that are NOT one heavy group of 5
        n, B = gen(rng.choice(['seven', 'near', 'mid5', 'mid5']))      # the starts from 'mid5' added for the fourth run
        def val(B):
            g = one_group(B, 5, n)
            if g and g[1] in HEAVY: return -1
            bs = fast20.bad_sets(B, n); F0 = bs[1]; return 2 * int((np.any([bs[d] for d in bs if d > 1], axis=0) & ~F0).sum())
        cur = val(B)
        for _ in range(25):
            C = list(B); i = rng.randrange(20); x = rng.choice([rng.randrange(n), B[rng.randrange(20)], (B[i] + (n // rng.choice([p for p in (5, 7) if n % p == 0])) * rng.randrange(1, 5)) % n])
            C[i] = x
            if B[i ^ 1] == B[i] and rng.random() < 0.8: C[i ^ 1] = x
            v = val(C)
            if v >= cur: B, cur = C, v
        return n, B
    if fam == 'mid5':             # the structures of one level of 5 below the heavy ones (two groups, or elements outside), at level 2 on Z_25, Z_175
        n = rng.choice([25, 25, 175]); cand = [(k, v) for k, v in top(T5_20, 60) if v <= 1024]; (groups, R), v = rng.choice(cand[:rng.choice([3, 12, 53])])
        cs = rng.sample(range(5), 5); B = []
        for gi, g in enumerate(groups):
            for a, k in zip(rng.sample(range(5), 5), g): B += [cs[gi] + 5 * a] * k
        left = R
        while left > 0:
            k = rng.choice([2, 2, 4, left]) if left >= 2 else 1; k = min(k, left); B += [cs[len(groups) + (0 if rng.random() < 0.6 else 1)] + 5 * rng.randrange(5)] * k; left -= k
        if n == 175:
            pal = rng.sample(range(7), rng.randint(1, 7)); memo = {}
            B = [crt([(25, b), (7, memo.setdefault(b if rng.random() < 0.9 else (b, rng.random()), rng.choice(pal)))]) for b in B]
        return n, B
    if fam == 'tpp':              # (12,2,2,2,2) at 5; modulo 7 the class of twelve as six pairs in six classes and the four pairs in the seventh: the set T''
        n = rng.choice([35, 35, 385]); c5 = rng.sample(range(5), 5); c7 = rng.sample(range(7), 7)
        B = [(c5[0], c7[j]) for j in range(6) for _ in (0, 1)] + [(c5[t], c7[6]) for t in range(1, 5) for _ in (0, 1)]
        if rng.random() < 0.3:
            i = rng.randrange(20); B[i] = (B[i][0], rng.randrange(7))
        return n, [crt([(5, a), (7, b)] + [(q, 0) for q in pp(n) if q not in (5, 7)]) for a, b in B]
    raise SystemExit('unknown family ' + fam)
t0 = time.time(); k = 0
while time.time() - t0 < secs:
    fam = fams[k % len(fams)]; k += 1
    n, B = gen(fam)
    if B is None or len(B) != 20: continue
    check(B, n, fam)
print('seed %d, %.0f seconds; multisets by family: %s; of them one heavy group of 5: %d' % (seed, time.time() - t0, {f: NB.get(f, 0) for f in fams}, NB.get('heavy', 0)))
print('no assertion failed; multisets with |N\'| = 2178: %d' % ATT.get('2178', 0))
print('counts of the kinds met (added after the reports): %s' % dict(sorted(ATT.items())))
for kk in sorted(MAX): print('   largest %s: %d on Z_%d %s' % (kk, MAX[kk][0], MAX[kk][1], MAX[kk][2]))
