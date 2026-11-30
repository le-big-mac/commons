"""R884: tests of Fact S8+ and Lemma P88+ by exact counts over all 256 x 256 pairs of signings of two classes of eight.
usage: test_p88.py SEED SECONDS
For a class C of eight elements on Z_n: bad[d] = the set of its signings bad at d (integer vectors, lib20.elem_vecs; exact).
pairs(C, K) = the number of pairs (eta, eta') with eta bad at d and eta' bad at d for one common divisor d, not both of sum 0.
ASSERTED for every class: |O| <= 8; every signing of O is bad only at d with 3^j | d (j the split level; O empty if it never splits);
  for the 3-split (4,2,2): no signing of O is bad at a d with v_3(d) > j (Fact S8+), and M <= 24;
  the numbers (|O|, M) of T16's Lemma S8 by 3-split.
ASSERTED for every class, added after the report (Remark P88++, the referee's E1): M <= 40 for every 3-split; M <= 36 for (4,4); for
  (7,1) and (5,2,1) no signing at all is bad at a d with 3^j | d.  The case bounds are then: 0 if a class (7,1) or (5,2,1) is at the
  lower or at the same level; 288 for a lower class (4,4); 320 if the lower class has O empty, and at equal levels with an O empty;
  576 at equal levels with both O non-empty and a class (4,2,2), 704 without one; 752, 672, 632, 624, 500, 468 otherwise.
ASSERTED for every pair: pairs <= 752; and the case bound of the proof of Lemma P88+ (by the order of the split levels and the
  3-split of the class with the lower level)."""
import sys, time, random
import numpy as np
import lib20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
M8 = 8
SG = np.array([[1 - 2 * ((i >> k) & 1) for k in range(M8)] for i in range(1 << M8)], dtype=np.int64)
SUM = SG.sum(axis=1)
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def bad_by_div(C, n):
    out = {}
    for d in lib20.divisors(n):
        if d == 1: out[d] = (SUM == 0)
        else:
            V = lib20.elem_vecs(C, d); out[d] = ~np.any(SG @ V != 0, axis=1)
    return out
def split(C, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in C: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return j, tuple(sorted(cl.values(), reverse=True))
        j += 1
    return None, (8,)
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}
def facts(C, n):
    j, s = split(C, n); bd = bad_by_div(C, n)
    anybad = np.any([bd[d] for d in bd], axis=0); O = anybad & (SUM != 0)
    assert O.sum() <= 8, (C, n)
    if j is None: assert not O.any(), (C, n); return j, s, bd, 0, 0, 0
    low = np.any([bd[d] for d in bd if v3(d) < j], axis=0)
    assert not (O & low).any(), ('O bad below the split level', C, n)
    ge = np.any([bd[d] for d in bd if v3(d) >= j], axis=0); gt = np.any([bd[d] for d in bd if v3(d) > j] + [np.zeros(256, dtype=bool)], axis=0)
    M = int((ge & (SUM == 0)).sum()); o = int(O.sum()); ogt = int((O & gt).sum()); mgt = int((gt & (SUM == 0)).sum())
    if s in ((7, 1), (4, 4), (5, 2, 1)): assert o == 0, (C, n, s)
    if s in S8: assert o <= S8[s][0] and M <= S8[s][1], (C, n, s, o, M)
    if s == (6, 1, 1): assert o + M <= 8, (C, n, s, o, M)
    if s == (4, 2, 2): assert ogt == 0, ('S8+', C, n)
    if o: assert M <= 40
    # added after the report (the referee's E1)
    assert M <= 40, ('M <= 40 for every 3-split', C, n, s, M)
    if s in ((7, 1), (5, 2, 1)): assert not ge.any(), ('no signing at a d with 3^j | d', C, n, s)
    if s == (4, 4): assert M <= 36, (C, n, M)
    return j, s, bd, o, M, (ogt, mgt)
def pairs(bc, bk):
    P = np.zeros((256, 256), dtype=bool)
    for d in bc: P |= np.outer(bc[d], bk[d])
    return int(P.sum()) - int(bc[1].sum()) * int(bk[1].sum())
LOW = {(4, 2, 2): 752, (5, 3): 672, (6, 2): 632, (6, 1, 1): 624, (3, 3, 2): 500, (4, 3, 1): 468}
NONE = ((7, 1), (5, 2, 1))
def casebound(jc, sc, oc, jk, sk, ok):
    """the bound of the proofs for the pair (Lemma P88+ and, added after the report, Remark P88++, the referee's E1); the class with the
    lower split level first (None = never splits = infinity)"""
    INF = 10 ** 6; a = INF if jc is None else jc; b = INF if jk is None else jk
    if a == INF and b == INF: return 0, 'both never split'
    if a == b:
        if sc in NONE or sk in NONE: return 0, 'equal levels, a class (7,1) or (5,2,1)'
        if oc and ok: return 448, 'equal levels, both O nonempty (448: the largest value of the sum over the list of Lemma S8; sixth run)'
        return 320, 'equal levels, an O empty'
    if a > b: sc, sk, oc, ok = sk, sc, ok, oc
    if sc in NONE: return 0, 'lower level %s' % (sc,)
    if sc == (4, 4): return 288, 'lower level (4, 4)'
    if oc == 0: return 320, 'lower level %s with O empty' % (sc,)
    return LOW[sc], 'lower level %s' % (sc,)
def tree(k, a, lvl=1):
    """k residues modulo 3^a from a random 3-tree: at each level keep together or split; with BLOCKS a part may stay k equal elements"""
    if lvl > a or k == 0: return [0] * k
    if BLOCKS and lvl > 1 and rng.random() < 0.35: return [0] * k
    if k == 3 and rng.random() < 0.5: return [0, 1, 2]   # a coset of three: the 3-split (1,1,1), equal above
    if k == 1 or rng.random() < 0.45: parts = [k]
    else:
        x = rng.randint(0, k); y = rng.randint(0, k - x) if rng.random() < 0.6 else 0
        if rng.random() < (0.2 if BLOCKS else 0.6): x -= x % 2; y -= y % 2
        parts = [p for p in (x, y, k - x - y) if p > 0]
    digs = rng.sample(range(3), len(parts)); out = []
    for dg, p in zip(digs, parts): out += [dg + 3 * t for t in tree(p, a, lvl + 1)]
    return out
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
BLOCKS = False
def gen(n):
    global BLOCKS
    BLOCKS = rng.random() < 0.5
    pp = lib20.ppfac(n); q3 = pp[0][1]; a = v3(n); rest = [q for p, q in pp if p != 3]
    r3 = tree(8, a)
    if rng.random() < 0.3:   # shaped: (4,2,2) at a chosen level
        j = rng.randint(1, a); base = rng.randrange(3 ** (j - 1)); digs = rng.sample(range(3), 3); r3 = []
        for dg, p in zip(digs, (4, 2, 2)):
            sub = tree(p, a - j) if rng.random() < 0.5 else [rng.randrange(3 ** (a - j))] * p
            r3 += [base + 3 ** (j - 1) * (dg + 3 * t) for t in sub]
    pal = {q: rng.sample(range(q), rng.randint(1, 3)) for q in rest}
    C = []
    for i in range(8):
        C.append(crt([(q3, r3[i] % q3)] + [(q, rng.choice(pal[q])) for q in rest]))
    if rng.random() < 0.5 and rest:   # equal 3-residue => equal element (pairs stay pairs)
        seen = {}
        C = [seen.setdefault(r3[i] % q3, C[i]) for i in range(8)]
    return C
MODS = [27, 81, 243, 729, 45, 135, 405, 63, 189, 567, 315, 945]
best = {}; ncase = {}; t0 = time.time(); npairs = 0; nclass = 0
named = [(27, [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 3, 3, 6, 6]),
         (2835, [82, 82, 769, 769, 1093, 1093, 2131, 2131], [219, 219, 1083, 1083, 1830, 1830, 2307, 2307])]
# two named pairs for the cases with a lower class of 3-split (6,1,1) and (4,3,1) (added after the second run, which met no pair there)
named.append((189, [crt([(27, 0), (7, r)]) for r in range(6)] + [crt([(27, 1), (7, 6)]), crt([(27, 2), (7, 6)])], [crt([(27, t), (7, 0)]) for t in (0, 0, 0, 0, 3, 3, 6, 6)]))
named.append((135, [crt([(27, 0), (5, r)]) for r in (1, 2, 3, 4)] + [crt([(27, 1), (5, 0)])] + [crt([(27, 2), (5, 0)])] * 3, [crt([(27, t), (5, 0)]) for t in (0, 0, 0, 0, 3, 3, 6, 6)]))
# two more named pairs, added after the report: equal levels with an O empty (320), and a lower class (4,4) (288)
named.append((27, [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1]))
named.append((27, [0, 0, 0, 0, 1, 1, 1, 1], [0, 0, 0, 0, 3, 3, 6, 6]))
def one(n, C, K, tag=''):
    global npairs, nclass
    jc, sc, bc, oc, Mc, gc = facts(C, n); jk, sk, bk, ok, Mk, gk = facts(K, n); nclass += 2
    p = pairs(bc, bk); npairs += 1
    cb, name = casebound(jc, sc, oc, jk, sk, ok)
    assert p <= 752 and p <= cb, (n, C, K, p, cb, name)
    ncase[name] = ncase.get(name, 0) + 1
    if p > best.get(name, (-1,))[0]: best[name] = (p, cb, n, sorted(C), sorted(K))
    if tag: print('%s: Z_%d %s (3-split %s at level %s) and %s (3-split %s at level %s): pairs %d' % (tag, n, sorted(C), sc, jc, sorted(K), sk, jk, p), flush=True)
    return p
for n, C, K in named: one(n, C, K, 'named')
def mv(C, n):
    C = list(C); t = rng.randrange(8); q3 = lib20.ppfac(n)[0][1]; j = rng.randrange(v3(n))
    grp = [u for u in range(8) if C[u] == C[t]] if rng.random() < 0.6 else [t]
    for u in grp: C[u] = (C[u] + rng.choice((1, 2)) * 3 ** j * (n // q3) * pow(n // q3, -1, q3)) % n if n // q3 > 1 else (C[u] + rng.choice((1, 2)) * 3 ** j) % n
    return C
while time.time() - t0 < secs:
    n = rng.choice(MODS); C = gen(n); K = gen(n)
    p = one(n, C, K)
    if rng.random() < 0.15:   # a climb for the number of pairs
        for _ in range(30):
            C2, K2 = (mv(C, n), K) if rng.random() < 0.5 else (C, mv(K, n)); p2 = one(n, C2, K2)
            if p2 >= p: C, K, p = C2, K2, p2
print('seed %d: %d pairs of classes of eight (%d classes) in %d seconds on the moduli %s; no assertion failed' % (seed, npairs, nclass, int(time.time() - t0), MODS))
print('the largest number of pairs met by case (met, the case bound, modulus, C, K):')
for k in sorted(best, key=lambda k: -best[k][0]): print('   %s: %d pairs of classes; largest %d of %d at Z_%d %s %s' % ((k, ncase[k]) + best[k]))
