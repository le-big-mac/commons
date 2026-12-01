"""U20: test of Lemma U20 (twenty elements: the minimal divisors prime to 3 of a signing outside sum 0) and of its corollary.
Exact sets of bad signings by cnt22.bad_sets (N22's counter, copied); multisets by the builders of R16a's u18.py (gen20.py)
and by named multisets.  For every multiset A of twenty elements on a modulus prime to 3 and every signing eta of N'(A)
(first sign +; so every count below is doubled at the end): D = the divisors d > 1 at which eta is bad, mins = its minimal
members.  ASSERTED for every signing:
 (E)   the members of D prime to 5, if any: one of them divides all the others; its largest prime q is 7, 11 or 13 and
       |sum| is 14 (q = 7), 4 or 18 (q = 11), 6 or 20 (q = 13); and 7 divides it;
 (I)   if D holds a power of 5: |sum| is 10 or 20; if moreover |mins| >= 2: eta has twenty equal signs and
       mins = {5^k, e} with e prime to 5 and 13 | e;
 (II)  if |mins| >= 2: some member of mins has a prime >= 11  (so Exc is inside N_11, N_13, N_17);
 (III) if A is one full group at a level of 5 with sizes in H20: |mins| >= 2 only under (4,4,4,4,4) and only for twenty equal signs;
ASSERTED for every multiset (Corollary U20c): |Exc(A)| <= 120; if A is one full group (4,4,4,4,4) at a level of 5:
|N'(A)| + |Exc(A)| <= 2178, |Exc(A)| <= 2, and |N'(A)| <= 2074 if Exc(A) is not empty; under the four other lists of H20:
Exc(A) empty and |N'(A)| <= 2048, 1928, 1920, 1808; for every other A: |N'(A)| + |Exc(A)| <= 2026; and (T20's statements, tested
again) |N'(A)| <= 2178, and <= 1906 if A is not one full group with one of T20's seven heavy lists (T20's Remark R1).
(The runs exc20-plan-11 and exc20-tmpl-12 were made before the last three assertions took this form: they asserted
"<= 2180 and |Exc| <= 2" under (4,4,4,4,4) and "<= 2048" elsewhere; every later run asserts what is written here.)
usage: exc20.py SEED SECONDS MODE      MODE = blocks | tmpl | plan (R16a's builders) | named (R16a's two multisets and the record's C + P)
       | h20 (a list of H20 at 5 with a planned signing of the kinds 7, 11, 13) | two5 (two live levels of 5)
       | climb (a search for a large |Exc|, from planned multisets)
       | zq (ADDED AFTER THE REPORTS: two live levels of 5 beside 7 and 11 or 13, also with 121 or 169)
AFTER THE REPORTS every run also asserts, for every signing of N': Statement 11 (the forms of the minimal divisors; no divisor
13^c 7^l 11^a with live levels; (Y), (Y2) for every pair of divisors of the modulus; the sums at q^l 5^k), Statement 12 (at most two
minimal divisors, of the three types; Lemma Z; |Exc| <= 26; |N'| + |Exc| <= 1932 outside H20)."""
import sys, time
import numpy as np
from collections import Counter
import cnt22, gen20
seed, secs, MODE = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
M = 20; gen20.init(seed, M); rng = gen20.rng
H20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]
HEAVY7 = H20 + [(10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]
def one_full_group5(A, n):
    """the list of sizes if A is one full group at a level of 5 (one class modulo 5^(i-1), five classes modulo 5^i), else None"""
    i = 1
    while n % 5 ** i == 0:
        if len(set(b % 5 ** (i - 1) for b in A)) == 1:
            c = tuple(sorted(Counter(b % 5 ** i for b in A).values(), reverse=True))
            if len(c) == 5: return c
            if len(c) > 1: return None
        else: return None
        i += 1
    return None
def primes(d): return [p for p, q in cnt22.ppfac(d)]
h1 = (M - 1) // 2; h2 = M - 1 - h1
st = Counter(); minkinds = Counter(); maxExc = [0, None]; maxSum = [0, None]; leastk = Counter(); shown = 0
def check(A, n, tag=''):
    global shown
    divs = [d for d in cnt22.divisors(n)]
    bs = cnt22.bad_sets(A, n, divs)
    F0 = bs[1].ravel(); dl = [d for d in divs if d > 1]; k = len(dl)
    X = np.stack([bs[d].ravel() for d in dl], axis=1) if k else np.zeros((len(F0), 0), dtype=bool)
    sel = np.nonzero(X.any(axis=1) & ~F0)[0]; st['multisets'] += 1
    npr = 2 * len(sel)
    s5 = one_full_group5(A, n)
    assert npr <= 2178, ('N20', A, n, npr)
    if s5 not in HEAVY7: assert npr <= 1906, ('T20 R1', A, n, npr, s5)
    if len(sel) == 0: return npr, 0
    Xs = X[sel].astype(np.int64)
    # signs of the selected signings
    I = sel >> h2; J = sel & ((1 << h2) - 1)
    S = cnt22.sign_rows(M, h1, I, J); sm = np.abs(S.sum(axis=1))
    dv = np.array([[dl[j] % dl[i] == 0 for j in range(k)] for i in range(k)], dtype=np.int64)     # dv[i][j]: d_i | d_j
    nonmult = Xs @ (1 - dv).T                    # [s, i]: members of D that are not multiples of d_i
    least = (Xs == 1) & (nonmult == 0)
    nleast = least.sum(axis=1)
    pd = dv - np.eye(k, dtype=np.int64)          # pd[j][i]: d_j | d_i, j != i
    hasdiv = Xs @ pd                             # [s, i]: members of D that divide d_i properly
    mins = (Xs == 1) & (hasdiv == 0)
    nmins = mins.sum(axis=1)
    assert ((nleast == 1) == (nmins == 1)).all()
    AFTER = True
    pr = [set(primes(d)) for d in dl]
    c5 = np.array([d % 5 != 0 for d in dl]); pw5 = np.array([pr[i] == {5} for i in range(k)]); big = np.array([max(pr[i]) >= 11 for i in range(k)])
    # (E)
    X15 = Xs[:, c5]; d15 = [d for d in dl if d % 5]
    if len(d15):
        dv15 = dv[np.ix_(c5, c5)]
        l15 = (X15 == 1) & ((X15 @ (1 - dv15).T) == 0)
        has15 = X15.any(axis=1)
        assert (l15.sum(axis=1)[has15] == 1).all(), ('(E) least', A, n)
        wl = l15.argmax(axis=1)
        for q, ok in ((7, (14,)), (11, (4, 18)), (13, (6, 20))):
            m_ = has15 & np.array([max(primes(d15[w])) == q for w in wl])
            assert np.isin(sm[m_], ok).all(), ('(E) sums', A, n, q)
            st['(E) signings of kind %d' % q] += int(m_.sum())
        assert all(max(primes(d15[w])) in (7, 11, 13) and d15[w] % 7 == 0 for w in set(wl[has15].tolist())), ('(E) kinds', A, n)
        assert all(set(primes(d15[w])) != {7, 11, 13} for w in set(wl[has15].tolist())), ('Statement 11 (a): the least divisor prime to 15 has two primes at most', A, n)
    # ---- ADDED AFTER THE REPORTS: the first referee's E1 to E5 with (Y), (Y2) and Lemma Z (Statements 11 and 12 of the text)
    live = {}
    for p_, q_ in cnt22.ppfac(n):
        a_ = 0
        while q_ % p_ == 0: q_ //= p_; a_ += 1
        live[p_] = set(cnt22.live_levels(A, p_, a_))
    def expo(d, p_):
        a_ = 0
        while d % p_ == 0: d //= p_; a_ += 1
        return a_
    alllive = [all(expo(dl[i], p_) in live[p_] for p_ in pr[i]) for i in range(k)]
    FORMS = [{5}, {7}, {5, 7}, {7, 11}, {5, 11}, {7, 13}, {5, 13}, {5, 17}]
    formok = np.array([pr[i] in FORMS for i in range(k)], dtype=bool)
    assert not (mins & ~formok[None, :]).any(), ('Statement 11 (c): the forms of the minimal divisors', A, n)
    assert (nmins <= 2).all(), ('Statement 12: at most two minimal divisors', A, n)
    for i in range(k):
        if pr[i] == {7, 11, 13} and alllive[i]: assert not (Xs[:, i] == 1).any(), ('Statement 11 (a): 13 7 11 with live levels', A, n, dl[i])
        if len(pr[i]) == 2 and 5 in pr[i] and max(pr[i]) >= 11 and expo(dl[i], max(pr[i])) in live[max(pr[i])]:
            rows = Xs[:, i] == 1
            assert np.isin(sm[rows], {11: (4, 6, 16), 13: (8, 18), 17: (12,)}[max(pr[i])]).all(), ('Statement 11 (d): the sums at q^l 5^k', A, n, dl[i])
            st['after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor)'] += int(rows.sum())
    idx_ = {d: i for i, d in enumerate(dl)}
    for i in range(k):
        for j in range(i + 1, k):
            di, dj = dl[i], dl[j]
            for p_ in pr[i]:
                ti = di // p_ ** expo(di, p_)
                for q_ in pr[j]:
                    if ti == dj // q_ ** expo(dj, q_):
                        both = (Xs[:, i] == 1) & (Xs[:, j] == 1)
                        if both.any():
                            assert ti > 1 and (Xs[both, idx_[ti]] == 1).all(), ('Statement 11 (b): (Y), (Y2)', A, n, di, dj, ti)
                            st['after: signings bad at both divisors of a pair p^i t, q^j t, and then at t (half count, one for each pair)'] += int(both.sum())
            for a_i, b_j in ((i, j), (j, i)):
                if pr[a_i] == {5, 7} and len(pr[b_j]) == 2 and 5 in pr[b_j] and max(pr[b_j]) in (11, 13) and expo(dl[a_i], 5) != expo(dl[b_j], 5) and alllive[a_i] and alllive[b_j]:
                    st['after: Lemma Z: pairs of divisors 7^a 5^k, q^b 5^k2, k != k2, all levels live (one for each multiset)'] += 1
                    st['after: Lemma Z: signings bad at one divisor of such a pair (half count)'] += int(((Xs[:, a_i] == 1) | (Xs[:, b_j] == 1)).sum())
                    assert not ((Xs[:, a_i] == 1) & (Xs[:, b_j] == 1)).any(), ('Lemma Z', A, n, dl[a_i], dl[b_j])
    TYPES = {(frozenset({frozenset({5}), frozenset({7, 13})}), 20), (frozenset({frozenset({5, 11}), frozenset({7, 13})}), 6), (frozenset({frozenset({5, 13}), frozenset({7, 11})}), 18)}
    # (I)
    has5 = Xs[:, pw5].any(axis=1) if pw5.any() else np.zeros(len(sel), dtype=bool)
    assert np.isin(sm[has5], (10, 20)).all(), ('(I) sums', A, n)
    st['(I) signings bad at a power of 5'] += int(has5.sum())
    exc = np.nonzero(nmins >= 2)[0]
    for s in exc:
        mm = tuple(dl[i] for i in range(k) if mins[s, i]); D = [dl[i] for i in range(k) if Xs[s, i]]
        allequal = int(sm[s]) == 20
        if has5[s]:
            assert allequal and len(mm) == 2 and sum(1 for d in mm if set(primes(d)) == {5}) == 1 and all(d % 5 != 0 and d % 13 == 0 for d in mm if set(primes(d)) != {5}), ('(I)', A, n, D, mm, int(sm[s]))
        assert any(max(primes(d)) >= 11 for d in mm), ('(II)', A, n, D, mm)
        if s5 in H20: assert s5 == (4, 4, 4, 4, 4) and allequal, ('(III)', A, n, D, mm, s5)
        minkinds[(mm, int(sm[s]), 'bad at a power of 5' if has5[s] else 'at none')] += 1
        assert (frozenset(frozenset(primes(d)) for d in mm), int(sm[s])) in TYPES, ('Statement 12: the three types', A, n, mm, int(sm[s]))
        if shown < 4 and not allequal:
            shown += 1; print('no least divisor: n', n, 'A', A, 'classes', {q: gen20.describe(A, n)[q] for q in gen20.describe(A, n)}, 'sum', int(S[s].sum()), 'signs', S[s].tolist(), 'D', D, 'minimal', mm, flush=True)
    ne = 2 * len(exc)
    assert ne <= 120, ('Exc <= 120', A, n, ne)
    assert ne <= 26, ('Statement 12: Exc <= 26', A, n, ne)
    if s5 not in H20: assert npr + ne <= 1932, ('Statement 12: 1932', A, n, npr, ne)
    if s5 == (4, 4, 4, 4, 4): assert npr + ne <= 2178 and ne <= 2 and (ne == 0 or npr <= 2074), ('cor 2178', A, n, npr, ne)
    elif s5 in H20: assert ne == 0 and npr <= {(6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808}[s5], ('cor H20', A, n, npr, ne, s5)
    else: assert npr + ne <= 2026, ('cor 2026', A, n, npr, ne, s5)
    if s5 in H20: st['one full group of H20 at a level of 5: %s' % (s5,)] += 1; st['largest N\' + Exc under %s' % (s5,)] = max(st['largest N\' + Exc under %s' % (s5,)], npr + ne)
    else: st['largest N\' + Exc outside H20'] = max(st['largest N\' + Exc outside H20'], npr + ne)
    if ne > maxExc[0]: maxExc[0] = ne; maxExc[1] = (n, A, npr)
    if ne: st['multisets with Exc not empty'] += 1
    st['signings of N\' (half count)'] += len(sel); st['with at least two minimal divisors (half count)'] += len(exc)
    return npr, ne
NAMED = [(455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104], "R16a's Remark U20"),
         (1001, [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286], "R16a's Remark E20'"),
         (385, [19483 % 385, 38207 % 385, 44540 % 385, 60401 % 385, 65930 % 385, 67814 % 385, 70931 % 385, 73805 % 385, 82098 % 385, 91979 % 385, 93047 % 385], 'record')]
NAMED2 = [(5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430], "the first referee's multiset with |Exc| = 12 (R16a's A_X with two more copies of 3430)"),
          (5005, [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288], "the first referee's multiset with |N'| = 2074 and |Exc| = 2 (R16a's Remark E20' with classes (4,4,4,4,4) modulo 5)")]
def zq():
    """ADDED AFTER THE REPORTS.  Two live levels of 5 beside 7 and q = 11 or 13 (modulo 121 or 169 in a third of the draws, with pairs outside the
    full group), with a planned signing bad at q^l * 5 and not at 5: anchors of one sign v in the class 0 modulo 5 (second digits free, so that
    level 2 of 5 is live inside it), tB subclasses of four elements of sign -v in the four other classes modulo 5, P pairs of opposite signs
    inside classes modulo 5 (joined to anchors, or outside the full group of q); modulo 7: random, in threes, or the elements of sign v of
    the class 0 modulo 25 in seven classes (towards a signing bad at 7 * 25).  Returns (n, A)."""
    q = rng.choice([11, 13]); sq = rng.random() < 0.35
    tB, P = rng.choice([(1, 3), (3, 0)]) if q == 11 else (1, 2)
    v = rng.choice([1, -1]); nanch = q - tB; nout = rng.randrange(0, P + 1) if sq else 0; els = []
    for t in range(nanch): els.append([v, 5 * (rng.randrange(5) if t >= 6 or rng.random() < 0.3 else 0), t])
    for t in range(tB):
        for c in range(1, 5): els.append([-v, c + 5 * rng.randrange(5), nanch + t])
    for j in range(P):
        c = rng.randrange(5); tgt = ('out', j) if j < nout else rng.randrange(nanch)
        els.append([1, c + 5 * rng.randrange(5), tgt]); els.append([-1, c + 5 * rng.randrange(5), tgt])
    assert len(els) == M
    Q = q * q if sq else q; zd = [rng.randrange(q) for _ in range(P + 1)]; rq = []
    for sg, r25, tgt in els:
        if isinstance(tgt, tuple): rq.append((1 + tgt[1]) % q + q * zd[tgt[1]])
        else: rq.append(q * tgt if sq else tgt)
    u = rng.random()
    if u < 0.35: r7 = [rng.randrange(7) for _ in range(M)]
    elif u < 0.6: pm = rng.sample(range(M), M); r7 = [0] * M; [r7.__setitem__(b, t // 3) for t, b in enumerate(pm)]
    else:
        w = rng.choice([1, -1]); r7 = [rng.randrange(7) for _ in range(M)]; c7 = 0
        for b, (sg, r25, tgt) in enumerate(els):
            if sg == w and r25 == 0 and c7 < 7: r7[b] = c7; c7 += 1
    if rng.random() < 0.1: b = rng.randrange(M); els[b][1] = rng.randrange(25)
    mods = [25, 7, Q]; n = 25 * 7 * Q
    return n, [gen20.crt([els[b][1], r7[b], rq[b]], mods) for b in range(M)]
if MODE == 'named':
    for n, A, name in NAMED[:2] + NAMED2:
        r = check(A, n); print(name, n, A, "N' =", r[0], 'Exc =', r[1], 'classes', gen20.describe(A, n))
    assert check(NAMED2[0][1], 5005) == (90, 12) and check(NAMED2[1][1], 5005) == (2074, 2)
    # the record of the brief (eleven pairs on Z_93555): C = its class of eighteen modulo 3, P and P' the two pairs; A = C + P, A' = C + P',
    # reduced modulo 385 = 93555 / 243 (the part of the modulus prime to 3; a divisor prime to 3 of 93555 divides 385)
    rec = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    cl = Counter(x % 3 for x in rec); big = max(cl, key=cl.get); assert sorted(cl.values()) == [1, 1, 9]
    C = [x for x in rec if x % 3 == big]; Ps = [x for x in rec if x % 3 != big]
    for P in Ps:
        A = sorted([x % 385 for x in C for _ in range(2)] + [P % 385] * 2)
        r = check(A, 385); print("the record's C + P with P = the pair %d:" % P, 385, A, "N' =", r[0], 'Exc =', r[1], 'classes', gen20.describe(A, 385))
        assert r == (2048, 0) and gen20.describe(A, 385)[5] == (6, 4, 4, 4, 2)
else:
    t0 = time.time()
    while MODE == 'climb' and time.time() - t0 < secs:
        # a search for many signings with at least two minimal divisors: start from a planned multiset that has some; a move changes the
        # residue of one element modulo one prime power of the modulus (to a random residue, or to the residue of another element);
        # a move is kept if |Exc| does not fall (now and then also if it falls by 2).  Every multiset visited passes through check().
        t = gen20.planned()
        if t is None: continue
        n, A = t; qs = [q for p_, q in cnt22.ppfac(n)]
        if rng.random() < 0.3 and n % 25 != 0 and n * 5 < 200000: n *= 5; qs = [q for p_, q in cnt22.ppfac(n)]; A = [gen20.crt([a % (q // 5) + (q // 5) * rng.randrange(5) if q == 25 else a % q for q in qs], qs) for a in A]
        cur = check(A, n)[1]
        if cur == 0: continue
        st['climbs started'] += 1; stall = 0
        while stall < 150 and time.time() - t0 < secs:
            b = rng.randrange(M); q = rng.choice(qs); r = rng.randrange(q) if rng.random() < 0.5 else A[rng.randrange(M)] % q
            B2 = A[:]; B2[b] = gen20.crt([r if q_ == q else A[b] % q_ for q_ in qs], qs)
            if B2[b] == A[b]: continue
            v = check(B2, n)[1]
            if v > cur or (v == cur and rng.random() < 0.5) or (v == cur - 2 and rng.random() < 0.05):
                stall = 0 if v > cur else stall + 1; A = B2; cur = v
            else: stall += 1
        st['largest |Exc| at the end of a climb'] = max(st['largest |Exc| at the end of a climb'], cur)
    while MODE != 'climb' and time.time() - t0 < secs:
        if MODE == 'zq':
            n, A = zq(); check(A, n); continue
        if MODE == 'two5':
            # two live levels of 5 with signings at the higher power (probes Statement 3 (I), the step 0 < k_2 < k, and (III) at level 2):
            # modulo 25 one full group at level 1 with a class of ten or twelve that is a full group (2,2,2,2,2) or (4,2,2,2,2) at level 2,
            # or a list of H20 at level 2 inside one class modulo 5, or (10,10) with two full groups (2,2,2,2,2); the other primes by blocks or pairs
            mods = rng.choice([[25, 7], [25, 7, 11], [25, 7, 13], [25, 11, 13], [25, 7, 11, 13], [125, 7]])
            u = rng.random(); perm = rng.sample(range(5), 5); r = []
            if u < 0.35: lst = rng.choice([(10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (10, 2, 2, 2, 4), (10, 6, 2, 1, 1), (10, 3, 3, 2, 2)])
            elif u < 0.55: lst = (10, 10)
            elif u < 0.75: lst = (20,)
            else: lst = rng.choice([(10, 4, 4, 2), (12, 4, 2, 2), (10, 5, 5), (14, 2, 2, 2)])
            for t_, s_ in enumerate(lst):
                if s_ >= 10 and s_ < 20: dig = [j // 2 % 5 for j in range(s_)] if s_ == 10 else [0, 0] + [j // 2 % 5 for j in range(s_ - 2)]
                elif s_ == 20:
                    hl = rng.choice(H20); dig = []
                    for c_, k_ in enumerate(hl): dig += [c_] * k_
                else: dig = [rng.randrange(5)] * s_ if rng.random() < 0.7 else [rng.randrange(5) for _ in range(s_)]
                r += [perm[t_] + 5 * d_ for d_ in dig]
            if mods[0] == 125: r = [x + 25 * rng.randrange(5) * (rng.random() < 0.3) for x in r]
            if rng.random() < 0.1: r[rng.randrange(M)] = rng.randrange(mods[0])
            lists = [r]
            for q in mods[1:]:
                v_ = rng.random()
                if v_ < 0.4: l_ = [rng.randrange(q) for _ in range(10)]; lists.append([l_[j // 2] for j in range(M)])
                elif v_ < 0.7:
                    k_ = rng.randrange(1, min(q, 6)); cl_ = [rng.randrange(q) for _ in range(k_)]; lists.append([rng.choice(cl_) for _ in range(M)])
                elif v_ < 0.85: lists.append(list(range(q)) + [0] * (M - q) if q <= M else [rng.randrange(q) for _ in range(M)])
                else: lists.append([rng.randrange(q) for _ in range(M)])
                if rng.random() < 0.5: rng.shuffle(lists[-1])
            n = 1
            for q in mods: n *= q
            A = [gen20.crt([l_[j] for l_ in lists], mods) for j in range(M)]
            check(A, n); continue
        if MODE == 'h20':
            # one full group with a list of H20 at level 1 of 5 (now and then at level 2, or one element moved), and at 7, 11, 13 a planned
            # signing of the kinds 7, 11, 13 (R16a's builder `planned` with plans prime to 5): probes (III) and the corollary under H20
            t = gen20.planned(rng.choice([[(11, 7)], [(11, 7)], [(13, 7)], [(13, 7)], [(7,)], [(11, 7), (13,)], [(13, 7), (11,)], [(7,), (11, 13)], [(11, 13), (7,)]]))
            if t is None: continue
            n0, A0 = t
            if n0 % 5 == 0: continue
            lst = rng.choice(H20 + [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2)]); perm = rng.sample(range(5), 5); r5 = []
            for c_, s_ in zip(perm, lst): r5 += [c_] * s_
            if rng.random() < 0.7: rng.shuffle(r5)
            q5 = 5
            if rng.random() < 0.2: q5 = 25; z_ = rng.randrange(5); r5 = [z_ + 5 * x for x in r5]
            if rng.random() < 0.1: r5[rng.randrange(M)] = rng.randrange(q5)
            n = n0 * q5; A = [gen20.crt([a, r], [n0, q5]) for a, r in zip(A0, r5)]
            if n > 200000: continue
            check(A, n); continue
        if MODE == 'tmpl':
            t = gen20.tmpl()
            if t is None: continue
            n, A = t
            if n > 100000: continue
        elif MODE == 'plan':
            t = gen20.planned()
            if t is None: continue
            n, A = t
        else: n = rng.choice(gen20.MODS); A = gen20.build(n)
        check(A, n)
print('mode %s seed %d: all assertions passed' % (MODE, seed))
for kv in sorted(st.items()): print('  %s: %s' % kv)
print('  largest |Exc| met: %d at %s' % (maxExc[0], maxExc[1]))
print('  signings with at least two minimal divisors, by (minimal divisors, |sum|, pure power of 5) (half counts):')
for kv in sorted(minkinds.items(), key=lambda kv: -kv[1])[:60]: print('    %s: %d' % kv)
