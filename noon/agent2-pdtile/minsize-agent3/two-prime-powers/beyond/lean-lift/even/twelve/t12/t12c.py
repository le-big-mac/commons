"""Role T12, after the two referees' reports: tests of what was added to the text.
 (C) Theorem C (the first referee's).  For a multiset with (1) 3-split (8,2,2), classes C_8, P, P', and (2) for some i all
     of B in one class modulo 5^(i-1) and classes modulo 5^i equal to P u P' and four classes of two: the number of bad
     signings is 1046 + 4c, where c = the number of bad signings of C_8 outside its "sum 0" that are bad at some divisor d
     modulo which the two elements of P are congruent and the two of P' are congruent (c counted from the definition).
     And for EVERY multiset: 1078 bad signings if and only if (1), (2) and c = 8.
 (N) The additions to Lemma N12: no signing outside F0 is bad at 7^l (l the live level of 7); |N'| is 0, 4, 6 or 8;
     |N5| is exactly 8, 6, 4, 4 for the four structures of level i1 and 0 for every other.
 (R) (8.11) with 92 (the second referee's): eleven elements, |N| <= 92; if the live level l of 7 has structure
     ((5,1^6); 0), at most 20 signings are bad at some 7^l 5^k, k >= 0.
 (W) The row (10,1,1) with 92: |II \\ F0| <= 92 and |Bad \\ F0| <= 100.
 In the twelve-element modes every multiset also goes through all assertions of t12test.py (with 92 for the row (10,1,1)).
usage: t12c.py named | ex45 | famC SEED SECONDS | famC2 SEED SECONDS | randx SEED SECONDS | r11b SEED SECONDS | row1011 SEED SECONDS"""
import sys, random, time, itertools
from collections import Counter
import numpy as np
import t12test as T
from t12lib import *
T.B2[(10, 1, 1)] = (92, 0)
m = 12; A = T.A; N = T.N; F0 = T.F0; S8 = signs(8); SUM8 = S8.sum(1); S11 = signs(11)
xstats = Counter(); xfails = []
def xfail(kind, B, n, extra=''):
    xstats['FAIL ' + kind] += 1
    if len(xfails) < 20: xfails.append((kind, list(B), n, extra))
def n5_expected(B, i1):
    """the number that the statement of Lemma N12 gives for |N5|, from the structure of level i1 (all groups, full or not)"""
    groups = {}
    for b in B: groups.setdefault(b % 5 ** (i1 - 1), Counter())[b % 5 ** i1] += 1
    shape = sorted(tuple(sorted(g.values(), reverse=True)) for g in groups.values())
    if shape == [(4, 2, 2, 2, 2)]: return 8
    if shape == [(1, 1, 1, 1, 1), (3, 1, 1, 1, 1)]: return 6
    if shape == [(2,), (2, 2, 2, 2, 2)]: return 4
    if shape == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1), (2,)]: return 4
    return 0
def extra(B, n):
    B = list(B); Bm = np.array(B); pat, j0 = split3(B, n)
    l5 = live_levels(B, n, 5); l7 = live_levels(B, n, 7)
    i1 = l5[0][0] if l5 else 0; l1 = l7[0][0] if l7 else 0
    allbad = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); N5 = np.zeros(N, dtype=bool); N7a = np.zeros(N, dtype=bool)
    for d, R, f in info(n):
        bd = ~np.any(A @ R[Bm % d], axis=1); allbad |= bd
        if d > 1 and d % 3: Np |= bd
        if i1 and d == 5 ** i1: N5 |= bd
        if l1 and d == 7 ** l1: N7a |= bd
    Np &= ~F0; N5 &= ~F0; N7a &= ~F0; nbad = int(allbad.sum()); nN = int(Np.sum()); n5 = int(N5.sum())
    xstats['multisets'] += 1
    if N7a.any(): xfail('a signing outside F0 is bad at 7^l alone', B, n)
    if nN not in (0, 4, 6, 8): xfail("|N'| is not 0, 4, 6 or 8", B, n, nN)
    xstats["multisets with |N'| = %d" % nN] += 1
    exp5 = n5_expected(B, i1) if i1 else 0
    if n5 != exp5: xfail('|N5| is not the number of its structure', B, n, (n5, exp5))
    if exp5: xstats['multisets with |N5| = %d, as its structure says' % exp5] += 1
    c = None; cond12 = False
    if pat == (8, 2, 2):
        cl = {}
        for k, b in enumerate(B): cl.setdefault(b % 3 ** j0, []).append(k)
        C8 = [x for x in cl.values() if len(x) == 8][0]; pairs = [x for x in cl.values() if len(x) == 2]
        if i1:
            cls5 = {}
            for k, b in enumerate(B): cls5.setdefault(b % 5 ** i1, []).append(k)
            one = len(set(b % 5 ** (i1 - 1) for b in B)) == 1
            cond12 = one and sorted(len(v) for v in cls5.values()) == [2, 2, 2, 2, 4] and [sorted(v) for v in cls5.values() if len(v) == 4] == [sorted(pairs[0] + pairs[1])]
        if cond12:
            bad8 = np.zeros(256, dtype=bool); sub = Bm[C8]
            for d, R, f in info(n):
                if (B[pairs[0][0]] - B[pairs[0][1]]) % d == 0 and (B[pairs[1][0]] - B[pairs[1][1]]) % d == 0:
                    bad8 |= ~np.any(S8 @ R[sub % d], axis=1)
            c = int((bad8 & (SUM8 != 0)).sum())
            xstats['multisets with (1) and (2)'] += 1; xstats['multisets with (1), (2) and c = %d' % c] += 1
            if nbad != 1046 + 4 * c: xfail('Theorem C (a): the number of bad signings is not 1046 + 4c', B, n, (nbad, c))
    if (nbad == 1078) != (cond12 and c == 8): xfail('Theorem C (b)', B, n, (nbad, cond12, c))
    if nbad == 1078: xstats['multisets with 1078 bad signings'] += 1
    if nbad == 1076: xstats['multisets with 1076 bad signings'] += 1
    if nbad > 1078: xfail('MORE THAN 1078', B, n, nbad)
    return nbad, c, cond12
def both(B, n, deep=False):
    T.analyse(B, n, deep=deep); return extra(B, n)
def xreport():
    print('  -- the added statements (C), (N):')
    for k in sorted(xstats): print('  %-62s %d' % (k, xstats[k]))
    print('  FAILURES of the added assertions:', len(xfails), xfails[:6]); sys.stdout.flush()
class R(random.Random):
    def choice(self, seq):
        return 'x' if ('y' in seq and 'e1' in seq) else super().choice(seq)
def crt(res, mods, n):
    coef = [(n // q) * pow(n // q, -1, q) for q in mods]
    return sum(c * r for c, r in zip(coef, res)) % n
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'named':
        for B, n, note in (([5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38], 45, "the first referee's example for its change 1 (one element of the pair {22, 22} moved to 37)"),
                           ([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45, 'the multiset on Z_45'),
                           ([48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298], 315, 'the multiset on Z_315'),
                           ([5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20], 45, "the first referee's second multiset with 1076 (the class of four inside the eight)"),
                           ([28, 28, 37, 46, 91, 109, 109, 115, 115, 127, 130, 130], 135, "the first referee's multiset with 1078 and split level 2")):
            nbad, c, c12 = both(B, n, deep=True); pat, j0 = split3(B, n)
            print('%s on Z_%d (%s): bad signings %d of 4096; 3-split %s at level %d; (1) and (2): %s; c = %s; structure at 5: %s' % (B, n, note, nbad, pat, j0, c12, c, [(i, [sorted(len(s) for s in g) for g in full]) for i, full, _ in live_levels(B, n, 5)]))
        B = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]; Bm = np.array(B)
        print('the multiset on Z_45, number of signings bad at d (those of sum 0 included), by divisor d:', ', '.join('%d: %d' % (d, int((~np.any(A @ Rm[Bm % d], axis=1)).sum())) for d, Rm, f in info(45)))
        T.report('the named multisets'); xreport()
    elif mode == 'ex45':
        ch = list(itertools.combinations_with_replacement(range(3), 2)); cnt = 0
        for t in itertools.product(ch, repeat=6):
            B = []
            for q in range(4): B += [crt([3 * s, q + 1], [9, 5], 45) for s in t[q]]
            B += [crt([1 + 3 * s, 0], [9, 5], 45) for s in t[4]] + [crt([2 + 3 * s, 0], [9, 5], 45) for s in t[5]]
            cnt += 1; both(B, 45, deep=(cnt % 8 == 0))
        T.report('ALL multisets on Z_45 with (1) at split level 1 and (2) at level 1 of 5, up to translation: the eight at 0 modulo 3 as four pairs in the classes 1, 2, 3, 4 modulo 5, P at 1 and P\' at 2 modulo 3, both in the class 0 modulo 5; every choice of the residues modulo 9: %d multisets' % cnt); xreport()
    elif mode in ('famC', 'randx'):
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); per = Counter(); k = 0
        if mode == 'famC':
            rng = R(seed); mods = (45, 135, 135, 225, 315, 675)
            while time.time() - t0 < lim:
                for n in mods: k += 1; both(T.gen_fam(n, rng), n, deep=(k % 4 == 0)); per[n] += 1
            T.report("the kind x of the built family alone ((4,2,2,2,2) at 5; in 6 of 10 the class of four is P u P' and the eight are laid (4,2,2) one level deeper, the rest of the residues at random; in 4 of 10 the 3-split (8,2,2) is laid at random across it), about 3 in 10 with one residue redrawn; seed %d; multisets by modulus %s" % (seed, dict(sorted(per.items()))))
        else:
            rng = random.Random(seed); mods = (35, 175, 245, 1225, 105, 315, 525, 735, 45, 135, 225, 55, 385)
            while time.time() - t0 < lim:
                for n in mods:
                    for j in range(2): k += 1; both(T.gen_fam(n, rng) if j else gen_struct(n, m, rng), n, deep=(k % 4 == 0)); per[n] += 1
            T.report('half built family (all its kinds), half tree-shaped random; seed %d; multisets by modulus %s' % (seed, dict(sorted(per.items()))))
        xreport()
    elif mode == 'famC2':
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); per = Counter(); k = 0; mods = (135, 135, 405, 945, 675)
        while time.time() - t0 < lim:
            for n in mods:
                f, mm, coef = crt_maker(n); a3 = f[3]; idx = list(range(m)); rng.shuffle(idx); C8 = idx[:8]; P = idx[8:10]; Q = idx[10:]
                digs = rng.sample(range(3), 3); r3 = [0] * m; sub = tree_res(3, a3 - 1, 8, rng)
                for t, i in enumerate(C8): r3[i] = digs[0] + 3 * sub[t]
                for pair, dg in ((P, digs[1]), (Q, digs[2])):
                    h = rng.randrange(3 ** (a3 - 1))
                    for i in pair: r3[i] = dg + 3 * (h if rng.random() < 0.85 else rng.randrange(3 ** (a3 - 1)))
                res = {3: r3, 5: place(5, f[5], [[P + Q, C8[0:2], C8[2:4], C8[4:6], C8[6:8]]], m, rng)}
                for q in f:
                    if q not in res: res[q] = tree_res(q, f[q], m, rng) if rng.random() < 0.5 else [rng.randrange(q ** f[q])] * m
                k += 1; both(combine(n, res, m), n, deep=(k % 4 == 0)); per[n] += 1
        T.report('built for Theorem C (a): (1) at split level 1 and (2) forced; the eight with a random 3-tree below the split level; each pair with equal residues modulo the power of 3 in about 7 of 10; other primes a random tree or all elements equal; seed %d; multisets by modulus %s' % (seed, dict(sorted(per.items())))); xreport()
    elif mode == 'r11b':
        from t12small import gen_heavy11
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); st = Counter(); fl = []; big = Counter(); per = Counter()
        def r11(B, n):
            Bm = np.array(B); Nn = np.zeros(2048, dtype=bool); N7 = np.zeros(2048, dtype=bool)
            l7 = live_levels(B, n, 7); heavy = False
            if l7:
                l = l7[0][0]; heavy = len(set(b % 7 ** (l - 1) for b in B)) == 1 and sorted(Counter(b % 7 ** l for b in B).values()) == [1, 1, 1, 1, 1, 1, 5]
            for d, Rm, f in info(n):
                if d % 3 == 0: continue
                bd = ~np.any(S11 @ Rm[Bm % d], axis=1); Nn |= bd
                if heavy and f.get(7, 0) == l and set(f) <= {5, 7}: N7 |= bd
            c = int(Nn.sum()); st['multisets'] += 1; big['N'] = max(big['N'], c)
            if c > 92: st['FAIL N above 92'] += 1; fl.append((list(B), n, c))
            if c == 92: st['multisets with |N| = 92'] += 1
            if heavy:
                c7 = int(N7.sum()); st['multisets with ((5,1^6); 0) at the live level of 7'] += 1; big['at 7^l 5^k'] = max(big['at 7^l 5^k'], c7)
                if c7 > 20: st['FAIL more than 20 at 7^l 5^k'] += 1; fl.append((list(B), n, c7))
                if c7 == 20: st['of these, with exactly 20 signings bad at some 7^l 5^k'] += 1
            return c
        W = [92, 149, 165, 168, 175, 266, 280, 320, 350, 360, 370]
        print("the second referee's multiset %s on Z_385: |N| = %d of 2048" % (W, r11(W, 385)))
        for n in (5, 7):
            for rest in itertools.combinations_with_replacement(range(n), 10): r11((0,) + rest, n)
        ex = st['multisets'] - 1; mods = [35, 35, 77, 175, 245, 385, 385, 385, 105, 315, 1155]
        while time.time() - t0 < lim:
            for n in mods:
                for k in range(3): r11(gen_struct(n, 11, rng) if k == 0 else gen_heavy11(n, rng), n); per[n] += 1
        print('== r11b, seed %d: the multiset above; ALL multisets of eleven elements containing 0 on Z_5 and Z_7: %d; then built heavy (2 of 3) and tree-shaped random (1 of 3); by modulus %s' % (seed, ex, dict(sorted(per.items()))))
        for k in sorted(st): print('  %-62s %d' % (k, st[k]))
        print('  largest met:', dict(big)); print('  FAILURES:', len(fl), fl[:5])
    elif mode == 'row1011':
        from t12small import gen_heavy11
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); per = Counter(); k = 0
        while time.time() - t0 < lim:
            for e in (35, 55, 77, 385, 175, 385):
                A11 = gen_heavy11(e, rng) if rng.random() < 0.8 else gen_struct(e, 11, rng); n = 3 * e
                u = rng.randrange(11); u2 = A11[u] if rng.random() < 0.8 else rng.randrange(e)
                B = [crt([0, a], [3, e], n) for i, a in enumerate(A11) if i != u] + [crt([1, A11[u]], [3, e], n), crt([2, u2], [3, e], n)]
                k += 1; both(B, n, deep=False); per[n] += 1
        T.report('built for the row (10,1,1): an eleven-element multiset on Z_e (built heavy at 5, 7, 11 in 8 of 10, tree-shaped random otherwise), ten of its elements at 0 modulo 3, the eleventh at 1 modulo 3 and, in 8 of 10, a copy of it at 2 modulo 3 (otherwise a random residue modulo e); seed %d; multisets by modulus %s' % (seed, dict(sorted(per.items())))); xreport()
    print('seconds: %.0f' % (time.time() - t0))
