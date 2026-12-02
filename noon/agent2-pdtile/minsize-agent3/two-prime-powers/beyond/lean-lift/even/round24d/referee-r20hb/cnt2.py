"""Referee r20hb, second look: Statement 10 (a), (b), (c) of the revised text against exact counts, with my own counter
(cntref.py: every divisor, exact, all 16777216 signings), on multisets of the placement "P u P' a class of four"
in which A = B minus P' has a class of ten or more.
For each multiset it checks (a failure is printed as FAIL and counted; nothing is switched off):
 (a)  S_1 (the signings of S whose eta is bad at 5^i) = the signings of S that are bad at 3^(j_0) 5^i;
 (b)  no signing of S is bad at 3^(j_0) e with 3 not dividing e and 5^(i+1) | e;
 (c1) eta and eta' are one-to-one on S;
 (c2) every signing of S outside S_1 has its eta in A(A) or among the signings of A that are bad at some 5^i e''
      (e'' > 1 prime to 15) and not at 5^i (the set of U22's Fact T''); the same with A';
 (c3) |S| <= p(s^(a)) + t'' + |A(A)| and the same with A', so |S| <= p + t'' + 514;
 (T)  U22's Fact T'': the number of signings of A outside F_0 that are bad at some 5^i e'' and not at 5^i is at most
      t'' = 0, 0, 8, 64 for (10,4,4,2,2), (10,6,2,2,2), (12,4,2,2,2), (14,2,2,2,2);
 and the row's pieces as in cntref.count (T = 335920, the cover).
usage: cnt2.py FAMILY SEED SECONDS"""
import sys, time, random
from math import comb, prod, gcd
import numpy as np
import cntref
from cntref import badset, divisors, v3, split, classes5

def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pfive(s): return sum(prod(C(t, w) for t in s) for w in range(-24, 25) if w != 0)
TPP = {(10,4,4,2,2): 0, (10,6,2,2,2): 0, (12,4,2,2,2): 8, (14,2,2,2,2): 64}
LISTB = {(10,4,4,2,2): (10,4,4,4,2), (10,6,2,2,2): (10,6,4,2,2), (12,4,2,2,2): (12,4,4,2,2), (14,2,2,2,2): (14,4,2,2,2)}

def crt(res, mods):
    x, m = 0, 1
    for r, q in zip(res, mods):
        t = ((r - x) * pow(m, -1, q)) % q; x += m * t; m *= q
    return x % m

def sideset(A, n, i):
    """for A of twenty-two elements: Pure_i, A(A), the set of Fact T'' (all as arrays [4096, 1024])"""
    F0 = badset(A, 1, 12); Pure = badset(A, 5 ** i, 12)
    AA = np.zeros_like(F0); T2 = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1 or d % 3 == 0: continue
        if gcd(d, 15) == 1: AA |= badset(A, d, 12)
        elif d % 5 ** i == 0 and (d // 5 ** i) % 5 != 0 and d > 5 ** i: T2 |= badset(A, d, 12)
    return Pure & ~F0, AA & ~F0, T2 & ~Pure & ~F0

def analyse(name, n, Cl, P, P2):
    t0 = time.time(); fails = []
    B = list(Cl) + list(P) + list(P2)
    j0, cl = split(B, n)
    assert [len(c) for c in cl] == [20, 2, 2] and cl[0] == list(range(20)) and sorted(cl[1:]) == [[20, 21], [22, 23]], (name, j0, cl)
    i, lB = classes5(B, n); q = 5 ** i
    A = list(Cl) + list(P); A2 = list(Cl) + list(P2)
    iA, lA = classes5(A, n); iA2, lA2 = classes5(A2, n)
    # the placement: P u P' a class of four of B modulo 5^i
    rp = set(x % q for x in P + P2)
    assert len(rp) == 1 and sum(1 for x in B if x % q in rp) == 4, (name, 'not the placement')
    assert iA == i and iA2 == i and lA == lA2 and lA in TPP and LISTB[lA] == lB, (name, lB, lA, lA2)
    assert len(set(x % (q // 5) for x in B)) == 1
    k = 12
    F0 = badset(B, 1, k); Nall = np.zeros_like(F0); II = np.zeros_like(F0); III = np.zeros_like(F0)
    B5 = np.zeros_like(F0); HI = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        j, e = v3(d)
        bd = badset(B, d, k)
        if j == 0: Nall |= bd
        elif j == j0:
            II |= bd
            if e == q: B5 |= bd
            if e % (5 * q) == 0: HI |= bd
        elif j > j0: III |= bd
        else: assert not (bd & ~(Nall | F0)).any()
    idx = np.arange(1 << 12)
    def part(bits):
        s = np.zeros(1 << 12, dtype=np.int16)
        for jj in bits: s += 1 - 2 * ((idx >> jj) & 1).astype(np.int16)
        return s
    sC = part(range(12))[:, None] + part(range(8))[None, :]; sP = part([8, 9])[None, :]; sP2 = part([10, 11])[None, :]
    eq = (sC == sP) & (sP == sP2)
    Np = Nall & ~F0
    T = II & ~F0 & eq; S = II & ~F0 & ~eq & ~Np; W = III & ~F0 & ~Np
    out = (F0 | Nall | II | III) & ~F0
    if int(T.sum()) != 335920: fails.append('T')
    if (out & ~(T | S | W | Np)).any(): fails.append('cover')
    Is, Js = np.nonzero(S); nS = len(Is)
    tau = sP[0, Js]
    res = {}
    for tag, X, JX in (('A', A, (Js & 1023) ^ 0x300), ('A2', A2, (Js & 255) | ((((Js >> 10) & 3) ^ 3) << 8))):
        Pure, AA, T2 = sideset(X, n, i)
        s1 = Pure[Is, JX]
        # (a)
        if tag == 'A' and not np.array_equal(s1, B5[Is, Js]): fails.append('(a)')
        if tag == 'A2' and not np.array_equal(s1, B5[Is, Js]): fails.append('(a) with A2')
        # (c1)
        key = Is.astype(np.int64) * 1024 + JX
        ndist = len(np.unique(key))
        if ndist != nS: fails.append('(c1) eta not one-to-one (%s): %d values for %d signings' % (tag, ndist, nS))
        # (c2)
        rest = ~s1
        inAA = AA[Is, JX]; inT2 = T2[Is, JX]
        if not (inAA | inT2)[rest].all(): fails.append('(c2) (%s)' % tag)
        nAA = int(AA.sum()); nT2 = int(T2.sum()); nT2out = int((T2 & ~AA).sum())
        p = pfive(lA)
        if nS > p + TPP[lA] + nAA: fails.append('(c3) (%s): %d > %d + %d + %d' % (tag, nS, p, TPP[lA], nAA))
        if nT2 > TPP[lA]: fails.append('(T) Fact T\'\' (%s): %d > %d' % (tag, nT2, TPP[lA]))
        res[tag] = dict(S1=int(s1.sum()), AA=nAA, T2=nT2, T2out=nT2out, viaT2=int((inT2 & ~inAA & rest).sum()), viaAA=int((inAA & rest).sum()),
                        Exc0=int((tau == 0).sum()))
    # (b)
    nb = int((S & HI).sum())
    if nb: fails.append('(b): %d signings of S bad at 3^(j_0) e with 5^(i+1) | e' % nb)
    p = pfive(lA); bound = p + TPP[lA] + 514
    if nS > bound: fails.append('(c3) with 514')
    print('%s | Z_%d | B %s, A %s at level %d | outside sum 0 %d | T %d S %d W %d N\' %d | S_1 %d (p = %d) | A(A) %d, A(A\') %d | Fact T\'\' set of A: %d (outside A(A): %d), of A\': %d | signings of S with eta in that set and outside A(A): %d (A), %d (A\') | tau = 0 on S: %d | |S| - p - |A(A)| = %d | bound p + t\'\' + 514 = %d, room %d | %s | %.1fs | C = %s, P = %s, P\' = %s' % (
        name, n, lB, lA, i, int(out.sum()), int(T.sum()), nS, int(W.sum()), int(Np.sum()), res['A']['S1'], p, res['A']['AA'], res['A2']['AA'],
        res['A']['T2'], res['A']['T2out'], res['A2']['T2'], res['A']['viaT2'], res['A2']['viaT2'], res['A']['Exc0'], nS - p - res['A']['AA'], bound, bound - nS,
        ('FAIL: ' + '; '.join(fails)) if fails else 'all clauses hold', time.time() - t0, list(Cl), list(P), list(P2)), flush=True)
    return nS, bound, fails, res

# ---------------- the families
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846
BL = [(10,4,4,4,2), (12,4,4,2,2), (10,4,6,2,2), (14,4,2,2,2)]      # class 0 the large one, class 1 the class of four (the first version had (10,6,4,2,2) here: the builders stopped at their own assertions)

def fam_record(rng):
    """Z_467775: the record's residues modulo 243, 7, 11; P u P' the class of four (class 1); the big class is class 0;
    lifts modulo 25 by modes"""
    n = 467775; s = rng.choice(BL)
    counts = list(s); counts[1] -= 4
    r5 = [c for c in range(5) for _ in range(counts[c])] + [1, 1, 1, 1]
    order = list(range(10)); rng.shuffle(order)
    lift = [0] * 24
    big = [k for k in range(20) if r5[k] == 0]
    mode = rng.choice(['pairs', 'pairs', 'six', 'rand', 'same', 'pairs4'])
    if mode == 'pairs': ts = [(k // 2) % 5 for k in range(len(big))]
    elif mode == 'pairs4': ts = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0, 0, 1, 1][:len(big) - 10]
    elif mode == 'six': ts = [0] * (len(big) - 4) + [1, 2, 3, 4]
    elif mode == 'rand': ts = [rng.randrange(5) for _ in big]
    else: ts = [0] * len(big)
    for kk, t in zip(big, ts): lift[kk] = t
    for c in (2, 3, 4):
        ix = [k for k in range(20) if r5[k] == c]; m = rng.choice(['same', 'pairs', 'rand'])
        for pos, kk in enumerate(ix): lift[kk] = 0 if m == 'same' else (pos // 2) % 5 if m == 'pairs' else rng.randrange(5)
    pm = rng.choice(['same', 'same', 'PneP2', 'split', 'rand'])
    if pm == 'same': lp = [0, 0, 0, 0]
    elif pm == 'PneP2': lp = [0, 0, 1, 1]
    elif pm == 'split': lp = [0, 1, 0, 1]
    else: lp = [rng.randrange(5) for _ in range(4)]
    lift[20:24] = lp
    base = [CP[order[k // 2]] for k in range(20)] + [PP, PP] + [PP2, PP2]
    B = [crt([b % 243, x + 5 * l, b % 7, b % 11], [243, 25, 7, 11]) for b, x, l in zip(base, r5, lift)]
    return 'record %s big class %s, pairs %s' % (s, mode, pm), n, B[:20], B[20:22], B[22:]

def fam_17(rng):
    """Z_8925 = 3 25 7 17: A with a signing eta0 of U22's kind 17 (one sign on sixteen single elements of 17 that are one class
    modulo 7, the other on six elements of one class of 17 in six classes of 7) that is also bad at 25 (ten equal signs on the
    large class, or its like) or has five equal sums; P a class of two of A; P' congruent to P modulo 5, and modulo 25, 7, 17
    by a variant"""
    n = 8925; s = rng.choice(BL)                      # list of B; class 0 the large one, class 1 = P u P' (four)
    sA = list(s); sA[1] -= 2                           # sizes of A by class index
    kind = rng.choice(['higher', 'higher', 'pure', 'flat'])
    # which elements of A are among "the six" (sign minus), by class
    if kind == 'pure':                                 # five equal sums 2: a class of size t holds (t - 2) / 2 of the six
        six = [(t - 2) // 2 for t in sA]
    else:                                              # sum 10 on the large class (sub-sums 2 at the next level), 0 on the others
        six = [(sA[0] - 10) // 2] + [t // 2 for t in sA[1:]]
    assert sum(six) == 6, (s, kind, six)
    els = []                                           # (class of 5, minus?) for the twenty elements of C then the two of P
    for c in (0, 2, 3, 4):
        els += [(c, True)] * six[c] + [(c, False)] * (sA[c] - six[c])
    pel = [(1, True)] * six[1] + [(1, False)] * (2 - six[1])
    allA = els + pel
    assert len(els) == 20 and len(pel) == 2
    # residues modulo 17 and 7
    r17 = []; r7 = []; a = 1; b = 1
    for (c, minus) in allA:
        if minus: r17.append(0); r7.append(b); b += 1
        else: r17.append(a); r7.append(0); a += 1
    assert a == 17 and b == 7
    # lifts modulo 25
    lift = [0] * 22
    if kind == 'higher':
        big = [k for k in range(22) if allA[k][0] == 0]
        minus = [k for k in big if allA[k][1]]; plus = [k for k in big if not allA[k][1]]
        # sub-sums 2 in each of five lifts: lift 0 takes the minus signs and as many plus signs more by two; the others two plus each
        l0 = minus + plus[:len(minus) + 2]; rest = plus[len(minus) + 2:]
        assert len(rest) == 8
        for pos, kk in enumerate(rest): lift[kk] = 1 + pos // 2
    elif kind == 'flat':
        pass
    else:
        for c in range(5):
            ix = [k for k in range(22) if allA[k][0] == c]; m = rng.choice(['same', 'rand'])
            for kk in ix: lift[kk] = 0 if m == 'same' else rng.randrange(5)
        lift[20] = lift[21] = 0
    A = [crt([0 if k < 20 else 1, allA[k][0] + 5 * lift[k], r7[k], r17[k]], [3, 25, 7, 17]) for k in range(22)]
    var = rng.choice(['straight', 'cross', 'mixed', 'equal', 'rand', 'straight25'])
    lp = [lift[20], lift[21]]
    if var == 'straight' or var == 'straight25': q7 = [r7[20], r7[21]]; q17 = [r17[20], r17[21]]
    elif var == 'cross': q7 = [r7[21], r7[20]]; q17 = [r17[21], r17[20]]
    elif var == 'mixed': q7 = [r7[20], r7[21]]; q17 = [r17[21], r17[20]]
    elif var == 'equal': q7 = [r7[20], r7[20]]; q17 = [r17[20], r17[20]]
    else: q7 = [rng.randrange(7), rng.randrange(7)]; q17 = [rng.randrange(17), rng.randrange(17)]
    if var == 'straight25': lp = [1, 2]
    P2 = [crt([2, 1 + 5 * lp[t], q7[t], q17[t]], [3, 25, 7, 17]) for t in (0, 1)]
    return 'kind 17 %s, eta0 %s, P\' %s' % (s, kind, var), n, A[:20], A[20:], P2

def fam_t(rng):
    """the structure of U22's Fact T'' at 7.  (12,4,4,2,2): the twelve of the large class two and two in six classes modulo 7,
    all other elements of B in the seventh class.  (14,4,2,2,2): the fourteen two and two in the seven classes, each other class
    of 5 inside one class modulo 7.  Moduli 105, 525, 1155 (residues modulo 11 and the lifts modulo 25 at random or equal)."""
    s = rng.choice([(12,4,4,2,2), (12,4,4,2,2), (14,4,2,2,2)])
    n = rng.choice([105, 1155, 525, 5775])
    counts = list(s); counts[1] -= 4
    r5 = [c for c in range(5) for _ in range(counts[c])] + [1, 1, 1, 1]
    r7 = [0] * 24
    big = [k for k in range(20) if r5[k] == 0]
    if s[0] == 12:
        for pos, kk in enumerate(big): r7[kk] = 1 + pos // 2
        v = rng.choice(['plain', 'plain', 'P2 elsewhere', 'two7'])
        if v == 'P2 elsewhere': r7[22] = r7[23] = 1
        if v == 'two7': r7[20] = 0; r7[21] = 0
    else:
        for pos, kk in enumerate(big): r7[kk] = pos // 2
        v = rng.choice(['one class', 'classes'])
        if v == 'classes':
            for c in (2, 3, 4):
                for kk in range(20):
                    if r5[kk] == c: r7[kk] = c
            r7[20] = r7[21] = r7[22] = r7[23] = 1
    m11 = rng.choice(['same', 'rand', 'pairs'])
    r11 = [0] * 24 if m11 == 'same' else [rng.randrange(11) for _ in range(24)] if m11 == 'rand' else [(k // 2) % 11 for k in range(24)]
    l25 = [0] * 24 if rng.random() < 0.5 else [rng.randrange(5) for _ in range(24)]
    if n % 25 == 0: l25[20] = l25[21] = l25[22] = l25[23] = 0
    mods = [3]; res = [[0] * 20 + [1, 1, 2, 2]]
    if n % 25 == 0: mods.append(25); res.append([x + 5 * l for x, l in zip(r5, l25)])
    else: mods.append(5); res.append(r5)
    mods.append(7); res.append(r7)
    if n % 11 == 0: mods.append(11); res.append(r11)
    B = [crt([r[k] for r in res], mods) for k in range(24)]
    return 'T\'\' structure %s %s, 11 %s' % (s, v, m11 if n % 11 == 0 else '-'), n, B[:20], B[20:22], B[22:]

FAMS = {'record': fam_record, 'kind17': fam_17, 'tpp': fam_t}
if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time(); done = 0; nf = 0; met = {}; big = {}; via = 0; taus = 0; seen = set()
    while time.time() - t0 < limit:
        name, n, Cl, P, P2 = FAMS[fam](rng)
        keyB = (n, tuple(Cl), tuple(P), tuple(P2))
        if keyB in seen: continue
        seen.add(keyB)
        nS, bound, fails, res = analyse('%s-%d %s' % (fam, done, name), n, Cl, P, P2)
        done += 1; nf += len(fails) > 0
        lB = classes5(Cl + P + P2, n)[1]
        big[lB] = max(big.get(lB, (0, 0)), (nS, bound))
        via += res['A']['viaT2'] > 0; taus += res['A']['Exc0'] > 0
    print('SUMMARY %s: %d multisets (each over all 16777216 signings); with a failed clause: %d; with a signing of S whose eta is in the set of Fact T\'\' and outside A(A): %d; with a signing of S that has tau = 0: %d; largest |S| by list (with the bound): %s; %d s' % (
        fam, done, nf, via, taus, sorted(big.items()), time.time() - t0))
