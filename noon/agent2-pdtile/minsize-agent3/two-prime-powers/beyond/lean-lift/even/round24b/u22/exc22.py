"""U22: tests for twenty-two elements: the minimal divisors (prime to 3) of a signing outside sum 0.
Exact sets of bad signings by cnt22.bad_sets (N22's counter, a byte-identical copy of round22/u20/cnt22.py).
For a multiset A of twenty-two elements on a modulus n prime to 3 and every signing eta of N'(A) (first sign +, so
every count is doubled): D = the divisors d > 1 of n at which eta is bad, mins = its minimal members.
ASSERTED for every signing (names as in the text):
 S2   the members of D prime to 5, if any: one of them, g, divides all the others; its primes and |sum| are one of
      {7}: 14; {11}: 22; {7,11}: 4 or 18; {7,13}: 6 or 20; {11,13}: 2; {7,17}: 10; the exponents of g are live levels,
      for 7 and 11 the first live level;
 S3I  if D holds a power of 5: |sum| is 10 or 20; mins is {5^k} or {5^k, g}; the second exactly if D has a member prime
      to 5; then (primes of g, |sum|) is ({7,17}, 10) or ({7,13}, 20);
 S3II if |mins| >= 2: some member of mins has a prime >= 11, or eta is bad at some d in which the exponent of 7 is a live
      level above the first (N22's L');
 Y    (Y), (Y2) for every pair of divisors p^i t, q^j t (p, q >= 5 primes not dividing t; p = q allowed with i < j):
      bad at both => bad at t;
 S4   heavy lists (one full group at level i of 5, five even sizes):
      six lists without a class of ten: bad at some d with 5^i | d => bad at 5^i; |mins| <= 2; Exc = (bad at 5^i) & (bad at
      some d prime to 5); signings of Exc of |sum| 20 only under (6,4,4,4,4);
      four lists with a class of at least ten: a signing bad at a power of 5 has |sum| 10.
ASSERTED for every multiset: |N'| <= 8206; |Exc| <= 560; not heavy: |N'| <= 4614 and |N'| + |Exc| <= 5174;
 six lists: the number of signings of N' bad at 5^i is N22's number p; |A(A)| <= 514; |N'| + |Exc| = p + |A(A)|;
      |Exc| <= 2 for the five lists with a class of two, <= 10 for (6,4,4,4,4); if Exc is not empty: |A(A)| <= 350; if a
      signing of Exc has |sum| 10: no signing outside sum 0 is bad at a power of 7, and |A(A)| <= 94;
 four lists: |Exc| <= 2, 2, 4, 560 and |N'| + |Exc| <= 7522, 7134, 7242, 7688 for (10,4,4,2,2), (10,6,2,2,2),
      (12,4,2,2,2), (14,2,2,2,2); the signings of Exc bad at a power of 5 are at most 2.
RECORDED (not asserted): the largest |mins|; the kinds of pairs of minimal divisors (their primes and |sum|); the largest |Exc|.
usage: exc22.py SEED SECONDS MODE     MODE = named | p17 | p13 | plan | ten | lp | tpp | nm | p19 | p1117 | two5 | twelve | x14 | climb
(fifth version, AFTER THE REPORTS: |Exc| <= 2 under (12,4,2,2,2); under (14,2,2,2,2) |Exc| <= 8, |N'| + |Exc| <= 7128, the three kinds of pairs,
their numbers 2, 2, 8 and the exclusions, at most two minimal divisors; under the four lists a signing bad at no power of 5 has at most one
minimal divisor divisible by 5, of the form of the text; a signing of kind 17 leaves none at a power of 7 and |A(A)| <= 94 in EVERY multiset;
no signing outside sum 0 is bad at a divisor prime to 5 7 11; under the six lists equal signs of Exc on every class of two, at most 6 (2)
signings of Exc with opposite signs on a pair of elements, |N'| = p + 514 when |A(A)| = 514; with the first kind the sums 7102, 6714, 6822;
the referees' multisets among the named ones; the family x14; the fourth version is exc22.v4.py)
(fourth version: as the third, and: the structures of 17 and 7 asserted where a signing of kind 17 exists; under (12,4,2,2,2): |Exc| <= 4,
|N'| + |Exc| <= 7242, the pair outside P5 as under a class of ten, and the signings of T'' with one minimal divisor; the family twelve;
the third version is exc22.v3.py)
(third version: as the second, and: |Exc| <= 2 under the two lists with a class of ten; Fact T'' asserted for every heavy multiset; more named
multisets and the families nm, p19, p1117; the second version is exc22.v2.py)
(second version: |Exc| <= 10 under (6,4,4,4,4); <= 4 and |N'| + |Exc| <= 7522, 7134 under the two lists with a class of ten, the pair
outside P5 there being {5^k 7^j, 13^c 11^a} with |sum| 2; in every multiset at most 2 signings of kind 17, 8 of kind 13 with |sum| 20,
2 of kind 13 11, and at most 10 signings of Exc bad at a power of 5.  The first version is exc22.v1.py.)
"""
import sys, time
import numpy as np
from collections import Counter
import cnt22
seed, secs, MODE = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = np.random.default_rng(seed)
M = 22
PURE = {(6, 4, 4, 4, 4): 7692, (6, 6, 4, 4, 2): 7200, (8, 4, 4, 4, 2): 7168, (6, 6, 6, 2, 2): 6750, (8, 6, 4, 2, 2): 6720,
        (10, 4, 4, 2, 2): 6720, (12, 4, 2, 2, 2): 6336, (10, 6, 2, 2, 2): 6300, (8, 8, 2, 2, 2): 6272, (14, 2, 2, 2, 2): 6006}
SIX = [s for s in PURE if s[0] <= 8]; FOUR = [s for s in PURE if s[0] >= 10]
EXCB = {(10, 4, 4, 2, 2): 2, (10, 6, 2, 2, 2): 2, (12, 4, 2, 2, 2): 2, (14, 2, 2, 2, 2): 8}
SUMB = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7128}
SUMB17 = {(10, 4, 4, 2, 2): 7102, (10, 6, 2, 2, 2): 6714, (12, 4, 2, 2, 2): 6822}
FORMS15 = {(7,): (14,), (11,): (22,), (7, 11): (4, 18), (7, 13): (6, 20), (11, 13): (2,), (7, 17): (10,)}
def one_full_group5(A, n):
    i = 1
    while n % 5 ** i == 0:
        if len(set(b % 5 ** (i - 1) for b in A)) == 1:
            c = tuple(sorted(Counter(b % 5 ** i for b in A).values(), reverse=True))
            if len(c) == 5: return c, i
            if len(c) > 1: return None, 0
        else: return None, 0
        i += 1
    return None, 0
def primes(d): return tuple(p for p, q in cnt22.ppfac(d))
def expo(d, p):
    a = 0
    while d % p == 0: d //= p; a += 1
    return a
h1 = (M - 1) // 2; h2 = M - 1 - h1
st = Counter(); pairkinds = Counter(); maxmins = [0, None]; maxExc = [0, None]; exckinds_ex = {}
def check(A, n, tag='', verbose=False):
    assert len(A) == M and n % 3 != 0 and n % 2 == 1
    divs = cnt22.divisors(n); bs = cnt22.bad_sets(A, n, divs)
    F0 = bs[1].ravel(); dl = [d for d in divs if d > 1]; k = len(dl)
    X = np.stack([bs[d].ravel() for d in dl], axis=1)
    sel = np.nonzero(X.any(axis=1) & ~F0)[0]; st['multisets'] += 1
    npr = 2 * len(sel)
    (s5, i5) = one_full_group5(A, n)
    heavy = s5 in PURE
    assert npr <= 8206, ('N22', A, n, npr)
    if not heavy: assert npr <= 4614, ('U20 Statement 14', A, n, npr)
    res = {'Nprime': npr, 'Exc': 0, 'list5': s5 if heavy else None}
    if len(sel) == 0: return res
    st['multisets with N\' not empty'] += 1
    Xs = X[sel].astype(np.int64)
    I = sel >> h2; J = sel & ((1 << h2) - 1)
    S = cnt22.sign_rows(M, h1, I, J); sm = np.abs(S.sum(axis=1))
    dv = np.array([[dl[j] % dl[i] == 0 for j in range(k)] for i in range(k)], dtype=np.int64)     # dv[i][j]: d_i | d_j
    pd = dv - np.eye(k, dtype=np.int64)
    hasdiv = Xs @ pd                             # [s, i]: members of D that divide d_i properly
    mins = (Xs == 1) & (hasdiv == 0); nmins = mins.sum(axis=1)
    assert (nmins >= 1).all()
    pr = [primes(d) for d in dl]
    live = {}
    for p_, q_ in cnt22.ppfac(n): live[p_] = sorted(cnt22.live_levels(A, p_, expo(n, p_)))
    c5 = np.array([d % 5 != 0 for d in dl]); pw5 = np.array([pr[i] == (5,) for i in range(k)]); big = np.array([max(pr[i]) >= 11 for i in range(k)])
    # ---- S2
    d15 = [d for d in dl if d % 5]; has15 = np.zeros(len(sel), dtype=bool); gidx = np.full(len(sel), -1)
    if len(d15):
        X15 = Xs[:, c5]; dv15 = dv[np.ix_(c5, c5)]
        l15 = (X15 == 1) & ((X15 @ (1 - dv15).T) == 0)
        has15 = X15.any(axis=1)
        assert (l15.sum(axis=1)[has15] == 1).all(), ('S2: one divisor prime to 15 divides the others', A, n)
        wl = l15.argmax(axis=1); gidx = np.where(has15, wl, -1)
        for w in set(wl[has15].tolist()):
            g = d15[w]; pg = primes(g); rows = has15 & (wl == w)
            assert pg in FORMS15, ('S2: form', A, n, g)
            assert np.isin(sm[rows], FORMS15[pg]).all(), ('S2: sums', A, n, g, sorted(set(sm[rows].tolist())))
            for p_ in pg:
                assert expo(g, p_) in live[p_], ('S2: live', A, n, g)
                if p_ in (7, 11): assert expo(g, p_) == live[p_][0], ('S2: first live level', A, n, g)
            st['S2: signings with g of primes %s' % (pg,)] += 2 * int(rows.sum())
    # ---- S3 (I)
    has5 = Xs[:, pw5].any(axis=1) if pw5.any() else np.zeros(len(sel), dtype=bool)
    assert np.isin(sm[has5], (10, 20)).all(), ('S3I: sums', A, n)
    assert (nmins[has5 & ~has15] == 1).all(), ('S3I: only the power of 5', A, n)
    assert (nmins[has5 & has15] == 2).all(), ('S3I: two', A, n)
    both = np.nonzero(has5 & has15)[0]
    for r in both:
        g = d15[gidx[r]]; pg = primes(g)
        assert (pg, int(sm[r])) in (((7, 17), 10), ((7, 13), 20)), ('S3I: the pair', A, n, g, int(sm[r]))
        assert mins[r, dl.index(g)] and mins[r][pw5].sum() == 1
    st['S3I: signings bad at a power of 5'] += 2 * int(has5.sum())
    st['S3I: of them with a second minimal divisor (kind 17: |sum| 10)'] += 2 * int((has5 & has15 & (sm == 10)).sum())
    st['S3I: of them with a second minimal divisor (kind 13: |sum| 20)'] += 2 * int((has5 & has15 & (sm == 20)).sum())
    # ---- S3 (II)
    inL = np.zeros(len(sel), dtype=bool)
    if 7 in live and len(live[7]) >= 2:
        for i in range(k):
            if expo(dl[i], 7) in live[7][1:]: inL |= (Xs[:, i] == 1)
    two = nmins >= 2
    assert ((mins & big[None, :]).any(axis=1) | inL)[two].all(), ('S3II', A, n)
    st['S3II: signings with at least two minimal divisors'] += 2 * int(two.sum())
    st['signings of L\' (a live level of 7 above the first)'] += 2 * int(inL.sum())
    st['signings of L\' with at least two minimal divisors'] += 2 * int((inL & two).sum())
    # ---- (Y), (Y2)
    idx = {d: i for i, d in enumerate(dl)}
    for i in range(k):
        for j in range(i + 1, k):
            d1, d2 = dl[i], dl[j]; t = np.gcd(d1, d2); a, b = d1 // t, d2 // t
            pa, pb = primes(a), primes(b)
            if len(pa) == 1 and len(pb) == 1 and min(pa[0], pb[0]) >= 5 and t % pa[0] != 0 and t % pb[0] != 0:
                bothbad = (Xs[:, i] == 1) & (Xs[:, j] == 1)
                if t == 1: assert not bothbad.any(), ('(Y) with t = 1', A, n, d1, d2)
                else: assert (Xs[bothbad, idx[t]] == 1).all(), ('(Y)', A, n, d1, d2)
                st['(Y): pairs of divisors tested'] += 1
            if len(pa) == 0 and len(pb) == 1 and pb[0] >= 5 and d1 % pb[0] == 0:
                # d1 = p^i t', d2 = p^j t' with i < j
                p_ = pb[0]; t2 = d1 // p_ ** expo(d1, p_)
                bothbad = (Xs[:, i] == 1) & (Xs[:, j] == 1)
                if t2 == 1: assert not bothbad.any(), ('(Y2) with t = 1', A, n, d1, d2)
                else: assert (Xs[bothbad, idx[t2]] == 1).all(), ('(Y2)', A, n, d1, d2)
                st['(Y2): pairs of divisors tested'] += 1
    # ---- records
    nexc = 2 * int(two.sum()); res['Exc'] = nexc
    mm = int(nmins.max())
    if mm > maxmins[0]: maxmins[0] = mm; maxmins[1] = (list(A), n)
    if nexc > maxExc[0]: maxExc[0] = nexc; maxExc[1] = (list(A), n, npr)
    for r in np.nonzero(two)[0]:
        kind = (tuple(sorted(pr[i] for i in np.nonzero(mins[r])[0])), int(sm[r]))
        pairkinds[kind] += 2
        if kind not in exckinds_ex: exckinds_ex[kind] = (list(A), n, [dl[i] for i in np.nonzero(mins[r])[0]], S[r].tolist())
    assert nexc <= 560, ('|Exc| <= 560', A, n, nexc)
    a15 = 2 * int(has15.sum()); res['a'] = a15
    pure7 = 2 * int(Xs[:, [i for i in range(k) if pr[i] == (7,)]].any(axis=1).sum()) if 7 in live else 0
    n17 = 0
    # the numbers of signings by the form of g (every multiset): kind 17 at most 2, kind 13 with |sum| 20 at most 8, kind 13 11 at most 2
    if len(d15):
        pgs = np.array([str(primes(d15[w])) if h else '' for w, h in zip(gidx, has15)])
        n17 = 2 * int((pgs == '(7, 17)').sum()); n1320 = 2 * int(((pgs == '(7, 13)') & (sm == 20)).sum()); n1311 = 2 * int((pgs == '(11, 13)').sum())
        assert n17 <= 2 and n1320 <= 8 and n1311 <= 2, ('the numbers by form', A, n, n17, n1320, n1311)
        if n17:   # Statement 2 (P), q = 17: the structures ((6,1^16); 0) of 17 and (16,1^6) of 7 (fourth version)
            assert cnt22.structure(A, 17, live[17][0]) == (((6,) + (1,) * 16,), 0), ('kind 17: the structure of 17', A, n)
            assert cnt22.structure(A, 7, live[7][0]) == (((16, 1, 1, 1, 1, 1, 1),), 0), ('kind 17: the structure of 7', A, n)
            st['multisets with signings of kind 17 (structures of 17 and 7 asserted)'] += 1
        st['largest number of signings of kind 13 with |sum| 20 in one multiset'] = max(st['largest number of signings of kind 13 with |sum| 20 in one multiset'], n1320)
    assert 2 * int((two & has5).sum()) <= 10, ('Exc in P5: at most 10', A, n)
    assert a15 <= 514, ('Lemma A22', A, n, a15)
    # fifth version: Statement 6 (b) (a signing bad at a divisor prime to 3 5 7 11 has sum 0) and (d) (a signing of kind 17: none at a power of 7, |A(A)| <= 94)
    cb = [j for j in range(k) if dl[j] % 5 and dl[j] % 7 and dl[j] % 11]
    if cb: assert not (Xs[:, cb] == 1).any(), ('Statement 6 (b)', A, n)
    if len(d15) and n17: assert pure7 == 0 and a15 <= 94, ('Statement 6 (d)', A, n, a15, pure7)
    res['pure5'] = 2 * int(has5.sum()); res['pure7'] = pure7
    # ---- heavy lists
    if not heavy:
        assert npr + nexc <= 5174, ('not heavy', A, n, npr, nexc)
        st['not heavy: multisets'] += 1
        if nexc: st['not heavy: multisets with Exc not empty'] += 1
        return res
    st['heavy %s: multisets' % (s5,)] += 1
    if nexc: st['heavy %s: multisets with Exc not empty' % (s5,)] += 1
    q5 = 5 ** i5; at5i = Xs[:, idx[q5]] == 1
    # Fact T'': the signings bad at some 5^i e'' (e'' > 1 prime to 5) and not at 5^i: none but under (12,4,2,2,2) (at most 8) and (14,2,2,2,2) (at most 64)
    ci = [j for j in range(k) if expo(dl[j], 5) == i5 and dl[j] != q5]
    nT2 = 2 * int(((Xs[:, ci] == 1).any(axis=1) & ~at5i).sum()) if ci else 0
    assert nT2 <= {(12, 4, 2, 2, 2): 8, (14, 2, 2, 2, 2): 64}.get(s5, 0), ('Fact T\'\'', A, n, s5, nT2)
    st['Fact T\'\': largest number of signings bad at 5^i e\'\' and not at 5^i, under %s' % (s5,)] = max(st['Fact T\'\': largest number of signings bad at 5^i e\'\' and not at 5^i, under %s' % (s5,)], nT2)
    if s5 in SIX:
        for i in range(k):
            if dl[i] % q5 == 0: assert at5i[Xs[:, i] == 1].all(), ('six lists: bad at d with 5^i | d => bad at 5^i', A, n, dl[i])
        assert (has5 == at5i).all()
        assert 2 * int(at5i.sum()) == PURE[s5], ('six lists: p', A, n)
        assert (nmins <= 2).all(), ('six lists: at most two', A, n)
        assert (two == (at5i & has15)).all(), ('six lists: Exc = Pure & A', A, n)
        assert npr + nexc == PURE[s5] + a15, ('six lists: |N\'| + |Exc| = p + |A|', A, n, npr, nexc, a15)
        if s5 != (6, 4, 4, 4, 4):
            assert nexc <= 2 and (sm[two] == 10).all(), ('five lists: Exc', A, n, nexc)
        else: assert nexc <= 10, ('(6,4,4,4,4): Exc', A, n, nexc)
        if a15 == 514: assert nexc == 0 and npr == PURE[s5] + 514, ('Statement 6 (e)', A, n)
        if nexc:   # Statement 6 (c): equal signs on every class of two modulo 5^i; (f): at most 6 signings of Exc with opposite signs on a pair of elements
            SE = S[two]
            cl2 = [[e for e in range(M) if A[e] % q5 == c] for c in set(b % q5 for b in A)]
            for c in cl2:
                if len(c) == 2: assert (SE[:, c[0]] == SE[:, c[1]]).all(), ('Statement 6 (c)', A, n)
            mxp = max(2 * int((SE[:, a_] != SE[:, b_]).sum()) for a_ in range(M) for b_ in range(a_ + 1, M))
            assert mxp <= (6 if s5 == (6, 4, 4, 4, 4) else 2), ('Statement 6 (f)', A, n, mxp)
            st['Statement 6 (f): largest number of signings of Exc with opposite signs on one pair of elements, under %s' % (s5,)] = max(st['Statement 6 (f): largest number of signings of Exc with opposite signs on one pair of elements, under %s' % (s5,)], mxp)
            assert a15 <= 350, ('Exc not empty: |A(A)| <= 350', A, n, a15)
            if (sm[two] == 10).any(): assert pure7 == 0 and a15 <= 94, ('kind 17: no power of 7, |A(A)| <= 94', A, n, a15, pure7)
    else:
        assert (sm[has5] == 10).all(), ('four lists: |sum| 10 at a power of 5', A, n)
        assert 2 * int((two & has5).sum()) <= 2, ('four lists: Exc in P5', A, n)
        if s5[0] in (10, 12):
            for r in np.nonzero(two & ~has5)[0]:
                kind = (tuple(sorted(pr[i] for i in np.nonzero(mins[r])[0])), int(sm[r]))
                assert kind == (((5, 7), (11, 13)), 2), ('lists with a class of ten: the pair outside P5', A, n, kind)
            st['lists with a class of ten or twelve: signings of Exc outside P5'] += 2 * int((two & ~has5).sum())
        if s5[0] == 12:   # Statement 3 (V) (b): a signing bad at some 5^i e'' and not at 5^i has one minimal divisor, of primes 5 and 7, and |sum| 4
            for r in np.nonzero((Xs[:, ci] == 1).any(axis=1) & ~at5i)[0]:
                assert nmins[r] == 1 and int(sm[r]) == 4 and pr[int(np.nonzero(mins[r])[0][0])] == (5, 7), ('(12,4,2,2,2): the signings of T\'\'', A, n)
        # Statement 3 (IV) (b), (V) (b): a signing bad at some d with a higher power of 5 than 5^i and at no power of 5 has |sum| 2 (class of ten), 2 or 12 (twelve)
        cj = [j for j in range(k) if expo(dl[j], 5) > i5]
        hi = ((Xs[:, cj] == 1).any(axis=1) & ~has5) if cj else np.zeros(len(sel), dtype=bool)
        if s5[0] == 10: assert (sm[hi] == 2).all(), ('class of ten: |sum| above level i', A, n)
        if s5[0] == 12: assert np.isin(sm[hi], (2, 12)).all(), ('class of twelve: |sum| above level i', A, n)
        if s5[0] in (10, 12): st['lists with a class of ten or twelve: signings bad above level i and at no power of 5 (|sum| asserted)'] += 2 * int(hi.sum())
        # fifth version: a signing bad at no power of 5 has at most one minimal divisor divisible by 5, of the form of the text
        c5d = np.array([d % 5 == 0 for d in dl]); m5 = mins & c5d[None, :]
        assert (m5.sum(axis=1)[~has5] <= 1).all(), ('four lists: one minimal divisor divisible by 5', A, n)
        for r in np.nonzero(~has5 & (m5.sum(axis=1) == 1))[0]:
            j_ = int(np.nonzero(m5[r])[0][0]); f_ = pr[j_]; k5 = expo(dl[j_], 5); a_ = int(sm[r])
            if s5[0] == 10: assert f_ == (5, 7) and k5 > i5 and a_ == 2, ('(IV) (b): the form', A, n, dl[j_], a_)
            elif s5[0] == 12: assert f_ == (5, 7) and ((k5 == i5 and a_ == 4 and nmins[r] == 1) or (k5 > i5 and a_ in (2, 12))), ('(V) (b): the form', A, n, dl[j_], a_)
            else:
                ok_ = (f_ == (5, 7) and ((k5 == i5 and a_ in (14, 4) and nmins[r] == 1) or (k5 > i5 and a_ in (2, 12)))) or (f_ == (5, 7, 11) and k5 == i5 and a_ in (4, 14, 6) and nmins[r] == 1) or (f_ == (5, 11) and k5 > i5 and a_ == 6)
                assert ok_, ('Statement 7 (b): the form', A, n, dl[j_], a_, int(nmins[r]))
                st['(14,2,2,2,2): signings bad at no power of 5 with a minimal divisor of primes %s' % (f_,)] += 2
        if s5[0] == 14:   # Statement 7 (referee u22b's): the three kinds, their numbers, the exclusions
            assert (nmins <= 2).all(), ('Statement 7: at most two minimal divisors', A, n)
            K17, K1311, KX = (((5,), (7, 17)), 10), (((5, 7), (11, 13)), 2), (((5, 11), (7, 13)), 6)
            cnt = Counter()
            for r in np.nonzero(two)[0]:
                kind = (tuple(sorted(pr[i] for i in np.nonzero(mins[r])[0])), int(sm[r]))
                assert kind in (K17, K1311, KX), ('Statement 7: the kinds', A, n, kind)
                cnt[kind] += 2
            assert cnt[K17] <= 2 and cnt[K1311] <= 2 and cnt[KX] <= 8, ('Statement 7: the numbers', A, n, dict(cnt))
            if cnt[KX]: assert cnt[K17] == 0 and cnt[K1311] == 0, ('Statement 7: the exclusions', A, n, dict(cnt))
            assert (has15[two]).all(), ('Statement 7: Exc inside A(A)', A, n)
            for kk in (K17, K1311, KX):
                if cnt[kk]: st['(14,2,2,2,2): multisets with the kind %s' % (kk,)] += 1
            if cnt[K17] and cnt[K1311]: st['(14,2,2,2,2): multisets with the kinds 17 and 13 11 together'] += 1
            assert np.isin(sm[hi], (2, 6, 12)).all(), ('class of fourteen: |sum| above level i', A, n)
        if s5 in SUMB17 and (two & has5).any(): assert a15 <= 94 and npr + nexc <= SUMB17[s5], ('the first kind: the sums', A, n, npr, nexc, a15)
        assert nexc <= EXCB[s5], ('four lists: |Exc|', A, n, nexc)
        assert npr + nexc <= SUMB[s5], ('four lists: |N\'| + |Exc|', A, n, npr, nexc)
        st['four lists: largest |Exc| met under %s' % (s5,)] = max(st['four lists: largest |Exc| met under %s' % (s5,)], nexc)
        st['four lists: largest |N\'| + |Exc| met under %s' % (s5,)] = max(st['four lists: largest |N\'| + |Exc| met under %s' % (s5,)], npr + nexc)
    return res
# ---------------------------------------------------------------- builders
def crt(res, mods):
    """the element of Z_(prod mods) with the given residues"""
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m_ = n // q; x += r * m_ * pow(m_, -1, q)
    return x % n
def build(cols, mods):
    """cols[j][e] = the residue of element e modulo mods[j]"""
    return [crt([cols[j][e] for j in range(len(mods))], mods) for e in range(M)]
def col17(): return [0] * 6 + list(range(1, 17))                       # T = elements 0..5, singles 6..21
def col7_for17(): return list(range(1, 7)) + [0] * 16
def col5_list(sizes, tcount, order=None):
    """classes modulo 5 with the given sizes; class t gets tcount[t] of the elements 0..5 and the rest from 6..21 (in order)"""
    col = [None] * M; T = list(range(6)); Sg = list(range(6, 22)) if order is None else list(order)
    for t, (s, c) in enumerate(zip(sizes, tcount)):
        for _ in range(c): col[T.pop(0)] = t
        for _ in range(s - c): col[Sg.pop(0)] = t
    assert not T and not Sg
    return col
def named():
    out = []
    # (1) every heavy list at 5 with the structure (6,1^16) of 17 and (16,1^6) of 7 and five equal sums 2v for the signing of kind 17
    for s in PURE:
        tc = [(x - 2) // 2 for x in s]
        A = build([col5_list(s, tc), col7_for17(), col17()], [5, 7, 17]); out.append(('kind 17 beside five equal sums, list %s, Z_595' % (s,), A, 595))
    # (2) (6,6,4,4,2) with the six elements of T placed otherwise (no five equal sums for the signing of kind 17)
    A = build([col5_list((6, 6, 4, 4, 2), [3, 3, 0, 0, 0]), col7_for17(), col17()], [5, 7, 17]); out.append(('kind 17, (6,6,4,4,2), T in the two classes of six, Z_595', A, 595))
    # (3) (6,4,4,4,4) with the kinds 13 and 17 together: modulo 13 the class 0 holds T and the elements 6..9
    c13 = [0] * 10 + list(range(1, 13))
    A = build([col5_list((6, 4, 4, 4, 4), [2, 1, 1, 1, 1]), col7_for17(), c13, col17()], [5, 7, 13, 17]); out.append(('kinds 13 and 17, (6,4,4,4,4), Z_7735', A, 7735))
    A = build([col5_list((6, 4, 4, 4, 4), [2, 1, 1, 1, 1]), col7_for17(), c13], [5, 7, 13]); out.append(('kind 13, (6,4,4,4,4), Z_455', A, 455))
    # (4) the structures of N22's 7714 and 8206: (4,4,4,4,2,2,2) at 7, (2^11) at 11, a heavy list at 5
    c7 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2
    c11 = [e % 11 for e in range(M)]
    for s in ((6, 6, 4, 4, 2), (6, 4, 4, 4, 4)):
        c5 = []
        for t, x in enumerate(s): c5 += [t] * x
        perm = [(7 * e) % M for e in range(M)]   # spread the classes modulo 5 over those modulo 7 and 11
        c5p = [c5[perm[e]] for e in range(M)]
        A = build([c5p, c7, c11], [5, 7, 11]); out.append(('N22\'s structures, list %s, Z_385' % (s,), A, 385))
    # (5) a signing with minimal divisors 7 and 95: (4,1^18) at 19, (18,1,1,1,1) at 5, (4,4,4,4,2,2,2) at 7; elements 0..3 the four of 19
    c19 = [0] * 4 + list(range(1, 19)); c5 = [1, 2, 3, 4] + [0] * 18
    c7b = [0, 1, 2, 3] + [0] * 3 + [1] * 3 + [2] * 3 + [3] * 3 + [4] * 2 + [5] * 2 + [6] * 2
    A = build([c5, c7b, c19], [5, 7, 19]); out.append(('minimal divisors 7 and 95 (kind 19), Z_665', A, 665))
    # (6) twenty-two equal signs with minimal divisors 11 and 85: (6,1^16) at 17, (18,1,1,1,1) at 5, (2^11) at 11; elements 0..5 the six of 17
    c5 = [0, 0, 1, 2, 3, 4] + [0] * 16
    A = build([c5, [e % 11 for e in range(M)], col17()], [5, 11, 17]); out.append(('minimal divisors 11 and 85 (twenty-two equal signs), Z_935', A, 935))
    # (7) U20's multiset of twenty elements with |Exc| = 12 on Z_5005 (its Statement 3 (IV)), with two equal elements added
    A20 = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]
    out.append(('U20\'s twenty elements with |Exc| = 12, and the element 0 twice, Z_5005', A20 + [0, 0], 5005))
    out.append(('U20\'s twenty elements with |Exc| = 12, and its element 3430 twice more, Z_5005', A20 + [3430, 3430], 5005))
    # (8) U20's (4,4,4,4,4) with |N'| = 2074 and |Exc| = 2 on Z_5005 (its Statement 4 (1)), with one of its elements twice more: (6,4,4,4,4)
    B20 = [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288]
    out.append(('U20\'s (4,4,4,4,4) with |Exc| = 2, and its element 1001 twice more, Z_5005', B20 + [1001, 1001], 5005))
    # (9) (10,4,4,2,2) with a signing of minimal divisors 175 and 143 (the family ten without random choices)
    c25 = [5, 10, 15, 20] + [0] * 6 + [1, 1, 6, 6, 2, 2, 7, 7, 3, 3, 4, 4]
    c7c = [0] * 4 + list(range(1, 7)) + [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
    c13b = [0] * 4 + list(range(1, 7)) + [0, 7, 0, 8, 0, 9, 0, 10, 0, 11, 0, 12]
    c11b = list(range(1, 5)) + [0] * 6 + [5, 0, 6, 0, 7, 0, 8, 0, 9, 0, 10, 0]
    A = build([c25, c7c, c13b, c11b], [25, 7, 13, 11]); out.append(('minimal divisors 175 and 143 under (10,4,4,2,2), Z_25025', A, 25025))
    # ---- ADDED AFTER THE REPORTS (fifth version)
    out.append(('referee u22b: (14,2,2,2,2) with |Exc| = 8, Z_25025', [1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025))
    out.append(('referee u22b: (14,2,2,2,2) with the kinds 17 and 13 11 together, Z_425425', [5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425))
    out.append(('referee u22a: a least divisor of three primes, sum 6, Z_385', [0, 14, 30, 35, 42, 70, 85, 91, 105, 119, 168, 175, 195, 196, 210, 250, 273, 280, 305, 315, 322, 360], 385))
    out.append(('referee u22a: a least divisor of three primes, sum 14, Z_385', [0, 1, 12, 35, 45, 70, 78, 89, 100, 105, 140, 166, 175, 232, 243, 245, 265, 280, 309, 315, 350, 375], 385))
    out.append(('referee u22a: a least divisor of three primes, sum 4, Z_385', [0, 7, 35, 70, 84, 85, 105, 107, 161, 175, 184, 195, 210, 238, 245, 250, 261, 280, 305, 338, 350, 360], 385))
    out.append(("N22's referee: (10,4,4,2,2) with 7522, Z_1925", [81, 181, 214, 264, 287, 287, 312, 358, 603, 889, 915, 923, 987, 1063, 1088, 1158, 1240, 1514, 1518, 1828, 1843, 1873], 1925))
    out.append(("N22's referee: (10,6,2,2,2) with 7134, Z_1925", [21, 92, 124, 207, 299, 390, 507, 590, 702, 917, 946, 990, 1222, 1278, 1290, 1427, 1440, 1490, 1547, 1603, 1612, 1887], 1925))
    c25k = [1, 6, 2, 7, 3, 4] + [0, 0, 5, 5, 10, 10, 15, 15, 20, 20] + [1, 6, 2, 7, 3, 4]
    A = build([c25k, col7_for17(), col17()], [25, 7, 17]); out.append(('kind 17 at the second level of 5: minimal divisors 25 and 119 under (10,4,4,2,2), Z_2975', A, 2975))
    A, n_ = x14(det=True); out.append(('(14,2,2,2,2) with minimal divisors 275 and 91, my own building, Z_25025', A, n_))
    return out
def perturb(A, n, times):
    fac = cnt22.ppfac(n); A = list(A)
    for _ in range(times):
        e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A
_NAMED = []
def nm():
    """a named multiset with 0, 1 or 2 residues changed at random"""
    if not _NAMED: _NAMED.extend(named())
    tag, A, n = _NAMED[int(rng.integers(0, len(_NAMED)))]
    return perturb(A, n, int(rng.integers(0, 3))), n
def p19():
    """(4,1^18) at 19 with (18,1,1,1,1) at 5 (the signings of N_19), a structure of 7 at random or (4,4,4,4,2,2,2) placed for seven equal sums"""
    mods = [[5, 7, 19], [5, 7, 19], [25, 7, 19], [5, 49, 19], [5, 7, 19, 11], [5, 19, 11], [5, 19, 13]][int(rng.integers(0, 7))]; cols = []
    for q in mods:
        if q == 19: col = [0] * 4 + list(range(1, 19))
        elif q in (5, 25):
            col = [1, 2, 3, 4] + [0] * 18
            if q == 25: col = refine(col, 5)
        elif q in (7, 49):
            if rng.random() < 0.5: col = [0, 1, 2, 3] + [0] * 3 + [1] * 3 + [2] * 3 + [3] * 3 + [4] * 2 + [5] * 2 + [6] * 2
            else: col = col_struct(7, STR[7][int(rng.integers(0, len(STR[7])))], int(rng.integers(0, 4)))
            if q == 49: col = refine(col, 7)
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
def p1117():
    """(6,1^16) at 17 with the seven derived elements a group (3,1^4) at 5 (twenty-two equal signs bad at 17 5), a structure of 11 or of 7"""
    mods = [[5, 11, 17], [5, 11, 17], [25, 11, 17], [5, 7, 17], [5, 11, 17, 7], [5, 13, 17]][int(rng.integers(0, 6))]; cols = []
    for q in mods:
        if q == 17: col = col17()
        elif q in (5, 25):
            col = [0, 0, 1, 2, 3, 4] + [0] * 16
            if q == 25: col = refine(col, 5)
        elif q == 11: col = [e % 11 for e in range(M)] if rng.random() < 0.5 else col_struct(11, STR[11][int(rng.integers(0, len(STR[11])))], int(rng.integers(0, 4)))
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
STR = {5: [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2),
           (8, 8, 2, 2, 2), (14, 2, 2, 2, 2), (18, 1, 1, 1, 1), (16, 3, 1, 1, 1), (13, 6, 1, 1, 1), (11, 8, 1, 1, 1), (9, 5, 4, 2, 2), (7, 5, 4, 3, 3),
           (10, 4, 4, 4), (12, 10), (20, 2), (22,), (16, 6), (17, 5), (11, 11), (10, 5, 5, 2), (12, 5, 5), (5, 5, 4, 4, 4), (9, 7, 2, 2, 2)],
       7: [(16, 1, 1, 1, 1, 1, 1), (4, 4, 4, 4, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2), (7, 5, 2, 2, 2, 2, 2), (13, 4, 1, 1, 1, 1, 1), (8, 4, 2, 2, 2, 2, 2),
           (9, 7, 2, 2, 2), (22,), (15, 7), (14, 3, 1, 1, 1, 1, 1), (11, 6, 1, 1, 1, 1, 1), (12, 5, 1, 1, 1, 1, 1), (16, 6), (20, 2), (13, 9), (10, 7, 5)],
       11: [(2,) * 11, (12,) + (1,) * 10, (7, 6) + (1,) * 9, (11, 11), (22,), (6,) + (1,) * 10 + (6,), (8, 5) + (1,) * 9, (10, 3) + (1,) * 9, (16, 6), (15, 7), (20, 2)],
       13: [(10,) + (1,) * 12, (6, 5) + (1,) * 11, (8, 3) + (1,) * 11, (22,), (13, 9), (15, 7), (16, 6), (20, 2), (8,) + (1,) * 12 + (2,), (6,) + (1,) * 12 + (4,)],
       17: [(6,) + (1,) * 16, (22,), (16, 6), (20, 2), (4,) + (1,) * 16 + (2,)],
       19: [(4,) + (1,) * 18, (22,), (20, 2), (2, 2, 2) + (1,) * 16, (3,) + (1,) * 18 + (1,)]}
def col_struct(p, sizes, mode):
    """classes modulo p with the given sizes laid over the elements 0..21: mode 0 in order, 1 reversed, 2 at random, 3 in order with two swaps"""
    col = []
    lab = list(rng.permutation(p))[:len(sizes)] if len(sizes) <= p else None
    if lab is None:   # more sizes than p: the extra sizes go to another class modulo p (they will be parted from the rest at p^2)
        lab = list(range(p)) + [0] * (len(sizes) - p)
    for t, x in enumerate(sizes): col += [int(lab[t])] * x
    if mode == 1: col = col[::-1]
    elif mode == 2: col = [col[i] for i in rng.permutation(M)]
    elif mode == 3:
        for _ in range(2):
            a, b = rng.integers(0, M, size=2); col[a], col[b] = col[b], col[a]
    return col
def refine(col, p):
    """residues modulo p^2 over given classes modulo p: each class stays together, or parts into subclasses"""
    out = list(col)
    for c in set(col):
        mem = [e for e in range(M) if col[e] == c]; s = len(mem); r = rng.random()
        if r < 0.45 or s == 1: sub = [0] * s
        elif r < 0.7 and s >= p: sub = [0] * (s - p + 1) + list(range(1, p))
        elif r < 0.8 and s % p == 0: sub = [j % p for j in range(s)]
        else: sub = [int(x) for x in rng.integers(0, p, size=s)]
        if rng.random() < 0.5: sub = sub[::-1]
        for e, u in zip(mem, sub): out[e] = c + p * u
    return out
MODS = [[5, 7, 17], [5, 7, 13], [5, 7, 11], [5, 7, 13, 17], [5, 7, 11, 13], [25, 7, 17], [25, 7, 13], [25, 7, 11], [5, 49, 11], [5, 49, 13], [5, 7, 169],
        [25, 49], [5, 7, 19], [5, 11, 13], [5, 7, 11, 17], [25, 7], [125, 7], [5, 7, 121], [25, 11], [25, 13], [25, 17], [5, 11, 19], [5, 49], [25, 7, 19], [5, 49, 17],
        [25, 11, 13], [5, 13, 17], [5, 7, 13, 19]]
def plan():
    mods = MODS[int(rng.integers(0, len(MODS)))]; cols = []
    for q in mods:
        p = [x for x in (5, 7, 11, 13, 17, 19) if q % x == 0][0]
        sizes = STR[p][int(rng.integers(0, len(STR[p])))]
        col = col_struct(p, sizes, int(rng.choice([0, 0, 1, 1, 2, 3, 3])))
        if q == p * p or q == p ** 3:
            if len(sizes) > p:   # part the extra sizes from the rest
                pass
            col = refine(col, p)
            if q == p ** 3: col = [c + p * p * int(rng.integers(0, p)) * int(rng.random() < 0.3) for c in col]
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return build(cols, mods), n
def p17():
    """the structure (6,1^16) of 17 with (16,1^6) of 7; a structure of 5 at random, often a heavy list with five equal sums for the signing of kind 17"""
    mods = [[5, 7, 17], [25, 7, 17], [5, 7, 17, 11], [5, 7, 17, 13], [5, 49, 17]][int(rng.integers(0, 5))]; cols = []
    for q in mods:
        if q == 17: cols.append(col17())
        elif q == 7: cols.append(col7_for17())
        elif q == 49: cols.append([c + 7 * int(rng.integers(0, 7)) * int(rng.random() < 0.5) for c in col7_for17()])
        elif q in (5, 25):
            r = rng.random(); hl = list(PURE)
            s = hl[int(rng.integers(0, 10))]
            if r < 0.6:
                tc = [(x - 2) // 2 for x in s]; perm = list(rng.permutation(5)); s2 = [s[i] for i in perm]; tc2 = [tc[i] for i in perm]
                col = col5_list(s2, tc2, order=[6 + int(x) for x in rng.permutation(16)])
            elif r < 0.85: col = col_struct(5, s, 2)
            else: col = col_struct(5, STR[5][int(rng.integers(0, len(STR[5])))], int(rng.integers(0, 4)))
            if q == 25: col = refine(col, 5)
            cols.append(col)
        else:
            p = q; sizes = STR[p][int(rng.integers(0, len(STR[p])))]; cols.append(col_struct(p, sizes, int(rng.integers(0, 4))))
    n = 1
    for q in mods: n *= q
    return build(cols, mods), n
def p13():
    """a planned signing of kind 13 at 13^c 7^l with |sum| 20, beside (6,4,4,4,4) or another structure of 5"""
    mods = [[5, 7, 13], [5, 7, 13, 17], [25, 7, 13], [5, 7, 13, 11]][int(rng.integers(0, 4))]; cols = []
    var = int(rng.integers(0, 3))
    for q in mods:
        if q == 13:
            if var == 0: cols.append([0] * 10 + list(range(1, 13)))          # (10,1^12): T = 0..9
            elif var == 1: cols.append([0] * 8 + [1] * 3 + list(range(2, 13)))  # (8,3,1^11)
            else: cols.append([0] * 10 + list(range(1, 13)))
        elif q == 7:
            if var == 0: cols.append(list(range(1, 7)) + [0] * 16)             # T u b_0: (5,1^6); all singles in class 0
            elif var == 1: cols.append(list(range(1, 7)) + [0] * 16)          # T_8 u b_0: (3,1^6); T_3 in class 0
            else: cols.append([1, 1, 1, 2, 3, 4, 5, 6, 0, 0] + [0] * 12)      # T u b_0: (3,3,1^5)
        elif q == 17: cols.append(col17() if rng.random() < 0.7 else col_struct(17, STR[17][int(rng.integers(0, len(STR[17])))], 2))
        elif q in (5, 25):
            r = rng.random()
            if r < 0.6:
                col = col5_list([6, 4, 4, 4, 4], [2, 1, 1, 1, 1]) if var != 2 else [0, 1, 2, 3, 4, 1, 2, 3, 0, 0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4]
            elif r < 0.85: col = col_struct(5, (6, 4, 4, 4, 4), 2)
            else: col = col_struct(5, STR[5][int(rng.integers(0, len(STR[5])))], int(rng.integers(0, 4)))
            if q == 25: col = refine(col, 5)
            cols.append(col)
        else:
            p = q; sizes = STR[p][int(rng.integers(0, len(STR[p])))]; cols.append(col_struct(p, sizes, int(rng.integers(0, 4))))
    n = 1
    for q in mods: n *= q
    return build(cols, mods), n
def ten():
    """a list with a class D of ten at 5; D is (6,1^4) at level 2 of 5 and (4,1^6) at 7; (10,1^12) at 13 and (12,1^10) at 11 placed so that
    the signing bad at 25 7 is the signing bad at 13 11.  Elements: 0..3 the single elements of D, 4..9 its six, 10..21 six pairs (+, -)."""
    lst = [(10, 4, 4, 2, 2), (10, 6, 2, 2, 2)][int(rng.integers(0, 2))]
    mods = [[25, 7, 13, 11], [25, 7, 13, 11], [25, 7], [25, 7, 13], [25, 7, 11], [25, 7, 17]][int(rng.integers(0, 6))]; cols = []
    pc = [1, 1, 2, 2, 3, 4] if lst[1] == 4 else [1, 1, 1, 2, 3, 4]
    for q in mods:
        if q == 25:
            col = [5 * (e + 1) for e in range(4)] + [0] * 6
            for j in range(6):
                r = pc[j] + 5 * int(rng.integers(0, 5)); col += [r, r]
        elif q == 7:
            col = [0] * 4 + list(range(1, 7))
            for j in range(6):
                r = int(rng.integers(0, 7)); col += [r, r]
        elif q == 13:
            col = [0] * 4 + list(range(1, 7))
            for j in range(6): col += [0, 7 + j]
        elif q == 11:
            col = list(range(1, 5)) + [0] * 6
            for j in range(6): col += [5 + j, 0]
        else:
            col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    A = build(cols, mods)
    if rng.random() < 0.3:
        fac = cnt22.ppfac(n); e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A, n
def lp():
    """N22's two structures with a second live level of 7: (10,2^6) with the ten as (4,1^6) at level 2, or (7,5,2^5) with the seven as (1^7) at level 2"""
    var = int(rng.integers(0, 2))
    mods = [[49, 5], [49, 25], [49, 5, 11], [49, 5, 13], [49, 5, 17]][int(rng.integers(0, 5))]; cols = []
    for q in mods:
        if q == 49:
            if var == 0: col = [7 * (e + 1) for e in range(6)] + [0] * 4
            else: col = [7 * e for e in range(7)] + [1] * 5
            for j in range(22 - len(col) >> 1):
                r = (j + 1 + var) % 7 + 7 * int(rng.integers(0, 7)); col += [r, r]
        elif q in (5, 25):
            if var == 0: col = [0] * 6 + [1, 2, 3, 4]
            else: col = [0] * 7 + [0, 1, 2, 3, 4]
            for j in range(22 - len(col) >> 1):
                r = int(rng.integers(0, 5)); col += [r, r]
            if q == 25: col = refine(col, 5)
        else:
            col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    A = build(cols, mods)
    if rng.random() < 0.3:
        fac = cnt22.ppfac(n); e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A, n
def tpp():
    """(12,4,2,2,2) at 5 with the signings of N22's T'': the twelve are (2^6) at 7, the three pairs in the seventh class, two of the four with them"""
    mods = [[5, 7], [5, 7, 11], [5, 7, 13], [25, 7], [5, 7, 17], [5, 49]][int(rng.integers(0, 6))]; cols = []
    for q in mods:
        if q in (5, 25):
            col = [0] * 12 + [1, 1, 2, 2, 3, 3] + [4] * 4
            if q == 25: col = refine(col, 5)
        elif q in (7, 49):
            rho = int(rng.integers(0, 7)); col = [e % 6 for e in range(12)] + [6] * 6 + [6, 6, rho, rho]
            if q == 49: col = refine(col, 7)
        else:
            col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    A = build(cols, mods)
    if rng.random() < 0.3:
        fac = cnt22.ppfac(n); e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A, n
def two5():
    """two live levels of 5: a class D of ten, twelve or fourteen modulo 5 that is one full group with five equal sizes or parities at level 2,
    the other elements in pairs congruent modulo 25; a structure of 7 (often with D and one pair as (4,2^6) or (2^7)) and of 11 or 13 at random"""
    sd = int(rng.choice([10, 12, 14])); cols = []
    mods = [[25, 7], [25, 7, 11], [25, 7, 13], [25, 11], [25, 13], [25, 7, 17], [125, 7]][int(rng.integers(0, 7))]
    for q in mods:
        if q in (25, 125):
            pat = {10: [(2, 2, 2, 2, 2)], 12: [(4, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2)], 14: [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]}[sd]
            pat = pat[int(rng.integers(0, len(pat)))]; col = []
            for t, x in enumerate(pat): col += [5 * (t % 5) + (25 * (t // 5) if q == 125 else 0)] * x
            npair = (M - sd) // 2; cl = {4: [1, 2, 3, 4], 5: [1, 1, 2, 3, 4], 6: [1, 1, 2, 2, 3, 4]}[npair]
            for j in range(npair):
                r = cl[j] + 5 * int(rng.integers(0, 5)); col += [r, r]
            if q == 125: col = [c + 25 * int(rng.integers(0, 5)) * int(rng.random() < 0.2) for c in col]
        elif q == 7:
            r = rng.random()
            if r < 0.4:   # D and the first pair: two elements in each class modulo 7 as far as they go
                col = [e % 7 for e in range(sd)] + [int(rng.integers(0, 7))] * 2
                while len(col) < M:
                    x = int(rng.integers(0, 7)); col += [x, x]
            else: col = col_struct(7, STR[7][int(rng.integers(0, len(STR[7])))], int(rng.integers(0, 4)))
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col[:M])
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
def twelve():
    """(12,4,2,2,2) with the class of twelve as (6,3,1,1,1) at level 2 of 5 (elements 0..2 single, 3..5 the three, 6..11 the six), the seven
    derived elements a full group of 7, and (10,1^12) at 13 with (12,1^10) at 11 placed so that one signing is bad at 25 7 and at 13 11;
    or (variant) the class of twelve as (8,1^4)"""
    var = int(rng.integers(0, 2)); cols = []
    mods = [[25, 7, 13, 11], [25, 7, 13, 11], [25, 7], [25, 7, 13], [25, 7, 11], [25, 7, 17]][int(rng.integers(0, 6))]
    pc = [1, 1, 2, 3, 4]
    for q in mods:
        if q == 25:
            col = [5, 10, 15, 20, 20, 20] + [0] * 6 if var == 0 else [5, 10, 15, 20] + [0] * 8
            for j in range(5):
                r = pc[j] + 5 * int(rng.integers(0, 5)); col += [r, r]
        elif q == 7:
            rho = int(rng.integers(1, 7))
            col = [0, 0, 0, 0, rho, rho] + list(range(1, 7)) if var == 0 else [0, 0, 0, 0] + [0, 0] + list(range(1, 7))
            for j in range(5):
                r = int(rng.integers(0, 7)); col += [r, r]
        elif q == 13:
            # signs: var 0: + on 0..4, - on 5..11; var 1: + on 0..3 and on 4 (one of the eight), - on 5..11; the pairs (+, -)
            col = [0] * 5 + list(range(1, 8))
            for j in range(5): col += [0, 8 + j]
        elif q == 11:
            col = list(range(1, 6)) + [0] * 7
            for j in range(5): col += [6 + j, 0]
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
def x14(det=False):
    """fifth version: (14,2,2,2,2) with the kind {5^k 11^a, 13^c 7^l} of referee u22b: the class of fourteen is (10,1^4) at level 2 of 5
    (elements 0..3 single, 4..13 the ten), the ten with one single element are (1^11) at 11; at 13 one subclass of six (the four single
    elements and two halves of pairs), two subclasses of three and ten single elements (the ten), with 7 placed for it; the pairs
    are (14,15), (16,17), (18,19), (20,21), congruent modulo 25 11."""
    pp = [0, 1, 2, 3] if det else [int(x) for x in rng.permutation(4)]
    pa, pb, pc, pd = [(14 + 2 * x, 15 + 2 * x) for x in pp]          # the + half first
    if not det and rng.random() < 0.5: pc = pc[::-1]
    c25 = [5, 10, 15, 20] + [0] * 10; c11 = [0] * 4 + list(range(1, 11))
    for j in range(4):
        r25 = (j + 1) + 5 * (0 if det else int(rng.integers(0, 5))); r11 = j if det else int(rng.integers(0, 11))
        c25 += [r25, r25]; c11 += [r11, r11]
    c13 = [0] * 4 + list(range(3, 13)) + [None] * 8; c7 = [1, 2, 3, 4] + [0] * 10 + [None] * 8
    rho1, rho2 = (1, 2) if det else (int(rng.integers(0, 7)), int(rng.integers(0, 7)))
    c13[pa[0]] = 0; c7[pa[0]] = 5; c13[pb[0]] = 0; c7[pb[0]] = 6
    c13[pa[1]] = 1; c7[pa[1]] = 0; c13[pb[1]] = 1; c7[pb[1]] = rho1; c13[pc[0]] = 1; c7[pc[0]] = rho1
    c13[pc[1]] = 2; c7[pc[1]] = 0; c13[pd[1]] = 2; c7[pd[1]] = rho2; c13[pd[0]] = 2; c7[pd[0]] = rho2
    A = build([c25, c7, c11, c13], [25, 7, 11, 13])
    if not det and rng.random() < 0.35: A = perturb(A, 25025, 1)
    return A, 25025
def show(tag, A, n, r):
    print('%s: A = %s on Z_%d: |N\'| = %d, |Exc| = %d, |A(A)| = %s, bad at a power of 5: %s, at a power of 7: %s, list at 5: %s' % (
        tag, sorted(A), n, r['Nprime'], r['Exc'], r.get('a'), r.get('pure5'), r.get('pure7'), r['list5']), flush=True)
t0 = time.time()
if MODE == 'named':
    for tag, A, n in named():
        r = check(A, n); show(tag, A, n, r)
elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117', 'two5', 'twelve', 'x14'):
    gen = {'p17': p17, 'p13': p13, 'plan': plan, 'ten': ten, 'lp': lp, 'tpp': tpp, 'nm': nm, 'p19': p19, 'p1117': p1117, 'two5': two5, 'twelve': twelve, 'x14': x14}[MODE]
    while time.time() - t0 < secs:
        A, n = gen(); r = check(A, n)
        st['multisets with Exc not empty'] += int(r['Exc'] > 0)
elif MODE == 'climb':
    # a search for a large |Exc|: from a planned multiset, change one residue of one element; keep if |Exc| does not fall
    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, nm, p19, p1117, two5, twelve, x14, x14]
    while time.time() - t0 < secs:
        A, n = gens[int(rng.integers(0, len(gens)))](); r = check(A, n); cur = r['Exc']; fac = cnt22.ppfac(n)
        if r['Nprime'] == 0: continue
        for step in range(60):
            if time.time() - t0 > secs: break
            e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]
            m_ = n // q_; newr = int(rng.integers(0, q_))
            B = list(A); B[e] = (A[e] + (newr - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
            r2 = check(B, n); st['climb: steps'] += 1
            if r2['Exc'] >= cur and r2['Nprime'] > 0: A, cur = B, r2['Exc']
        st['climb: starts'] += 1
print('MODE %s seed %d: %.0f s' % (MODE, seed, time.time() - t0))
for key in sorted(st): print('  %s: %d' % (key, st[key]))
print('  the largest number of minimal divisors of a signing: %d' % maxmins[0], maxmins[1] if maxmins[0] >= 3 else '')
print('  the largest |Exc|: %d' % maxExc[0], maxExc[1] if maxExc[1] else '')
print('  kinds of signings with at least two minimal divisors (primes of each minimal divisor; |sum|): number of signings met')
for kind in sorted(pairkinds, key=str): print('    %s: %d   e.g. on Z_%d, minimal divisors %s, A = %s, signs %s' % (kind, pairkinds[kind], exckinds_ex[kind][1], exckinds_ex[kind][2], exckinds_ex[kind][0], ''.join('+' if x > 0 else '-' for x in exckinds_ex[kind][3])))
print('no assertion failed')
