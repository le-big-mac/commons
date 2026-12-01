"""W18, tests added after the two referees' reports (exact counts, w18lib.analyse, on Z_(3M); the first split is the split modulo 3).
usage: test_after.py M SECONDS SEED [ex3]     (M = 175 for the families; M = 1225 with "ex3" for the first referee's multiset on Z_3675 and its neighbours)
ASSERTED for every multiset (names of result.md):
  (8,6,4): Statement 6+ : |S'| <= 126; Proposition 6: |S'| <= 158, the product bound, |S'| <= 120 if n_X = 0;
           in the region n_Y = 6, n_Z >= 32 of case (4): |S'| <= 112
  (10,4,4): s_C <= 130; Remark 5+ : s_C <= 2 if C is one full group (6,6,2,2,2) with C_10 = (2,2,2,2,2) and D, D' inside two different classes of six
  (6,6,6): |S'| <= 36, 32, 26, 18 by the number of unions with a signing of N' of sum other than +-10 (18: Remark E1);
           Remark E2: if two of the n_c are 8, the third is 0 or 8, and |S'| > 32 only if n = (8,8,8);
           Remark E3: if n = (8,8,8), then s_C = |S'| is 24, 32 or 36
  Remark E4 (family "nine"): C in four classes modulo 5 of which at most one has more than four elements, and that one at most nine:
           every union of two classes is 5-free; so |S'| = 0 for (6,6,6) and (8,6,4), <= 2 for (10,4,4), s_C <= 8 for (14,2,2)"""
import sys, time, re
import numpy as np
from collections import Counter
import w18lib
from w18lib import analyse, nprime
m, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
EX3 = len(sys.argv) > 4 and sys.argv[4] == 'ex3'
rng = np.random.default_rng(seed); n = 3 * m
pp = [q for p, q in w18lib.lib18.ppfac(m)]
Q5 = [q for q in pp if q % 5 == 0][0]; Q7 = [q for q in pp if q % 7 == 0][0]
def crt(r3, r5, r7):
    v = r3
    while not (v % Q5 == r5 % Q5 and v % Q7 == r7 % Q7): v += 3
    return v % n
VEC = {}
for nm in ('666', '1044', '864'):
    for l in open('exh15-%s.out' % nm):
        mm = re.search(r'\(\((\d+, \d+, \d+, \d+, \d+)\), \((\d+, \d+, \d+, \d+, \d+)\), \((\d+, \d+, \d+, \d+, \d+)\),', l)
        if mm: VEC.setdefault(nm, []).append(tuple(tuple(int(a) for a in g.split(', ')) for g in mm.groups()))
def ri(k): return int(rng.integers(k))
def pool7():
    pool = [ri(Q7) for _ in range(1 + ri(6))]
    return lambda: pool[ri(len(pool))]
def dig5(): return 5 * ri(Q5 // 5) if rng.random() < 0.25 else 0
def fam_vec():
    nm = ('666', '1044', '864')[ri(3)]; ks = VEC[nm][ri(len(VEC[nm]))]; perm = [int(x) for x in rng.permutation(5)]; p7 = pool7()
    els = []
    for r3, k in enumerate(ks):
        for t in range(5): els += [[r3, perm[t] + dig5(), p7()] for _ in range(k[t])]
    return els, 'vec'
def fam_864_n5():
    # case (4), N_5: X in two classes a, b modulo 5 ((4,4) or (6,2)), Y three pairs in the three others, Z with 3 and 1 in a, b;
    # modulo 25 the class of seven is (3,1,1,1,1) and the class of five (1,1,1,1,1)
    cl = [int(x) for x in rng.permutation(5)]; a, b = cl[0], cl[1]; p7 = pool7()
    if rng.random() < 0.5: xa, xb, za, zb = 4, 4, 3, 1
    else: xa, xb, za, zb = (6, 2, 1, 3)
    seven, five = (a, b) if xa + za == 7 else (b, a)
    d7 = [int(x) for x in rng.permutation([0, 0, 0, 1, 2, 3, 4])]; d5 = [int(x) for x in rng.permutation(5)]
    dig = {seven: d7, five: d5}; pos = {a: 0, b: 0}
    els = []
    for r3, cnts in ((0, {a: xa, b: xb}), (2, {a: za, b: zb})):
        for c, k in cnts.items():
            for _ in range(k): els.append([r3, c + 5 * dig[c][pos[c]], p7()]); pos[c] += 1
    for c in cl[2:]:
        dd = ri(5)
        for _ in range(2): els.append([1, c + 5 * (dd if rng.random() < 0.7 else ri(5)), p7()])
    return els, '864-n5'
def fam_864_n7():
    # case (4), N_7: X u Z is a subclass of six of 7 (two of them at r0 modulo 5, four at the other residues) beside six single elements at r0
    r0 = ri(5); c0 = ri(7); oth5 = [r for r in range(5) if r != r0]; oth7 = [c for c in range(7) if c != c0]
    U = [(r0, c0), (r0, c0)] + [(r, c0) for r in oth5] + [(r0, c) for c in oth7]
    opt = ri(4); atr0 = [i for i in range(12) if U[i][0] == r0]; others = [i for i in range(12) if U[i][0] != r0]
    if opt in (0, 1): X = [int(x) for x in rng.permutation(atr0)[:4]] + others; ky = {r0: 2, **{r: 1 for r in oth5}} if opt == 0 else {r0: 0, oth5[0]: 3, oth5[1]: 1, oth5[2]: 1, oth5[3]: 1}
    elif opt == 2: X = [int(x) for x in rng.permutation(atr0)[:5]] + others[:3]; ky = {r0: 1, U[others[0]][0]: 1, U[others[1]][0]: 1, U[others[2]][0]: 1, U[others[3]][0]: 2}
    else: X = [int(x) for x in rng.permutation(atr0)[:6]] + others[:2]; ky = {r0: 0, U[others[0]][0]: 1, U[others[1]][0]: 1, U[others[2]][0]: 2, U[others[3]][0]: 2}
    p7 = pool7(); els = []
    for i in range(12): els.append([0 if i in X else 2, U[i][0], U[i][1]])
    for r, k in ky.items():
        for _ in range(k): els.append([1, r, p7()])
    return els, '864-n7'
REF864 = [[75, 90, 21, 21, 21, 42, 63, 84, 40, 55, 91, 7, 28, 49, 50, 65, 80, 95], [15, 30, 45, 21, 21, 42, 63, 84, 85, 100, 10, 7, 28, 49, 95, 5, 20, 56]]
def fam_864_ref():
    C = REF864[ri(2)]
    return [[c % 3, c % 5, c % 7] for c in C], '864-ref'
def fam_ab():
    cl = [int(x) for x in rng.permutation(5)]; p7 = pool7(); els = []
    for c in cl:
        for _ in range(2): els.append([0, c + dig5(), p7()])
    for _ in range(4): els.append([1, cl[0] + dig5(), p7()])
    for _ in range(4): els.append([2, cl[1] + dig5(), p7()])
    return els, 'ab'
NINE = [(6, 4, 4, 4), (8, 4, 4, 2), (9, 4, 4, 1), (7, 4, 4, 3), (8, 4, 3, 3), (9, 4, 3, 2), (9, 3, 3, 3), (5, 5, 4, 4)]
SPL = [(6, 6, 6), (10, 4, 4), (8, 6, 4), (14, 2, 2)]
def fam_nine():
    sizes = NINE[ri(len(NINE) - 1)]      # the last list (two classes of five) is outside the hypothesis: not dealt
    cl = [int(x) for x in rng.permutation(5)]; lab = []
    for c, k in zip(cl, sizes): lab += [c] * k
    lab = [lab[int(x)] for x in rng.permutation(18)]; sp = SPL[ri(4)]; p7 = pool7(); els = []; i = 0
    pool5 = [ri(Q5 // 5) for _ in range(1 + ri(5))]
    for r3, k in enumerate(sp):
        for _ in range(k): els.append([r3, lab[i] + 5 * pool5[ri(len(pool5))], p7()]); i += 1
    return els, 'nine'
EX = [0, 1275, 2550, 150, 1425, 2700, 1525, 55, 2701, 202, 1378, 2554, 650, 2225, 2330, 2435, 2540, 2645]
def fam_ex3(): return [[c % 3, c % Q5, c % Q7] for c in EX], 'ex3'
FAMS = [fam_vec, fam_vec, fam_864_n5, fam_864_n7, fam_864_n7, fam_864_ref, fam_ab, fam_nine, fam_nine]
cnt = Counter(); best = {}; t0 = time.time(); first = True
def note(key, val, C):
    if val > best.get(key, (-1,))[0]: best[key] = (val, sorted(C))
def check(els, kind):
    C = [crt(*e) for e in els]
    r = analyse(C, n); sp = r['split']
    if sp not in SPL: return
    IX = [[i for i in range(18) if els[i][0] == c] for c in range(3)]
    IX.sort(key=lambda t: -len(t))
    un = [nprime([C[i] for i in IX[a] + IX[b]], n) for a, b in ((1, 2), (0, 2), (0, 1))]
    ns = [u[0] for u in un]; S = r["S'"]; s = r['s']
    cnt['multisets'] += 1; cnt['multisets of the family ' + kind] += 1
    if sp == (8, 6, 4):
        nX, nY, nZ = ns
        assert S <= 126 and 2 * S <= nY * nZ + nX * (nZ + nY), ('Statement 6+', C, n, S, ns)
        if nX == 0: assert S <= 120, ('Proposition 6, 120', C, n, S, ns)
        if nY == 6 and nZ >= 32:
            cnt['(8,6,4) in case (4): n_Y = 6, n_Z >= 32'] += 1
            assert S <= 112, ('Statement 6+ (4)', C, n, S, ns)
        if nY in (4, 6): cnt['(8,6,4) with n_Y = 4 or 6'] += 1
        note('(8,6,4): largest |S\'|', S, C); note("(8,6,4) with (n_X, n_Y, n_Z) = %s: largest |S'|" % str(tuple(ns)), S, C)
    elif sp == (10, 4, 4):
        assert s <= 130, ('Proposition 5', C, n, s)
        if kind == 'ab':
            assert s <= 2, ('Remark 5+', C, n, s, S)
            note("(10,4,4), D and D' in two classes of six: largest s_C", s, C); note("(10,4,4), D and D' in two classes of six: largest |S'|", S, C)
    elif sp == (6, 6, 6):
        k7 = sum(1 for u in un if not u[2]); n8 = sum(1 for v in ns if v == 8)
        cnt["(6,6,6) with %d unions that have a signing of N' with a sum other than +-10" % k7] += 1
        assert S <= (36, 32, 26, 18)[k7], ('Proposition 7 with Remark E1', C, n, S, k7, ns)
        note("(6,6,6) with %d such unions: largest |S'|" % k7, S, C)
        if n8 == 2:
            cnt['(6,6,6) with exactly two n_c = 8 (the third is 0: asserted)'] += 1
            assert sorted(ns)[0] == 0 and S <= 32, ('Remark E2', C, n, ns, S)
        if S > 32: assert n8 == 3, ('Remark E2', C, n, ns, S)
        if n8 == 3:
            cnt['(6,6,6) with n = (8,8,8) (s_C = |S\'| in {24, 32, 36}: asserted)'] += 1
            assert s == S and S in (24, 32, 36), ('Remark E3', C, n, s, S)
    if kind == 'nine':
        assert all(u[1] for u in un), ('Remark E4', C, n, un)
        lim = {(6, 6, 6): 0, (8, 6, 4): 0, (10, 4, 4): 2, (14, 2, 2): 8}[sp]
        assert (S if sp != (14, 2, 2) else s) <= lim, ('Remark E4 with Theorem 9', C, n, sp, S, s)
        cnt['family nine with first split ' + str(sp)] += 1
    return r, ns
if EX3:
    r, ns = check(fam_ex3()[0], 'ex3')
    C = [crt(*e) for e in fam_ex3()[0]]; assert sorted(C) == sorted(EX)
    print("the first referee's multiset on Z_3675:", EX, '| first split', r['split'], '| n_1, n_2, n_3 =', ns, "| |S'| =", r["S'"], '| |Z(C)| =', r['Z'], flush=True)
    IXx = [[i for i in range(18) if EX[i] % 3 == c] for c in range(3)]
    for a, b in ((1, 2), (0, 2), (0, 1)):
        U = [EX[i] for i in IXx[a] + IXx[b]]; A = w18lib.lib18.signs(12)
        bad = np.zeros(len(A), dtype=bool)
        for d in w18lib.lib18.divisors(m):
            if d > 1: bad |= w18lib.lib18.bad_at(U, d, A)
        sm = np.abs(A.sum(axis=1, dtype=np.int64)); bad &= sm != 0
        print('   union of the classes', a, b, "modulo 3: sums of the signings of N':", sorted(Counter(int(v) for v in sm[bad]).items()), flush=True)
while time.time() - t0 < secs:
    if EX3:
        els, kind = fam_ex3(); els = [list(e) for e in els]
        for _ in range(1 + ri(2)):
            i = ri(18)
            if rng.random() < 0.5: els[i][1] = ri(Q5)
            else: els[i][2] = ri(Q7)
        kind = 'ex3-neighbour'
    else:
        els, kind = FAMS[ri(len(FAMS))]()
        if kind != 'nine' and kind != 'ab' and rng.random() < 0.3:
            i = ri(18)
            if rng.random() < 0.5: els[i][1] = ri(Q5)
            else: els[i][2] = ri(Q7)
            kind += '~'
    check(els, kind.rstrip('~') if kind.endswith('~') else kind)
print('modulus', n, 'seed', seed, 'seconds %.0f' % (time.time() - t0), '; no assertion failed')
for k in sorted(cnt): print('  ', k, ':', cnt[k])
for k in sorted(best): print('  ', k, ':', best[k][0], best[k][1] if best[k][0] > 0 else '')
