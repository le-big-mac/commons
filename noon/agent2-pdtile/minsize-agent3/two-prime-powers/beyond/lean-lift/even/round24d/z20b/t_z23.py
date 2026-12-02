r"""Z20b, test of Statements 5 to 10 (Z2 and Z3): multisets C of twenty elements that meet at most four classes modulo 5
(i = 1), one class D of at most ten elements and the others of at most four; three classes of even sizes at the split level of 3.
Exact, all 2^20 signings, every divisor of the modulus (zcnt's forms).  For every multiset, with Y = S'(C) n Z_II(C),
Y_E = the signings c of Y for which some pair of classes with unequal sums has eta_st(c) bad at an e > 1 prime to 15,
Y_new = Y \ Y_E, the program ASSERTS:
 (B1) every pair with unequal sums of a signing of Y: of the kind E with its difference in SE(|U_st|), or not, and then the
      union holds ten elements of D and the difference is +-10 or +-2;
 (B2) if |C n D| < 10 (Z2 and more): Y_new is empty;
 (B3) if Y_new is not empty: C has the sizes (10,4,3,3) modulo 5; D lies in one class K_3 of C; each c of Y_new has equal sums
      on the two other classes; each class of three has one element in each class of C and one sign under c; the class of
      four has sum 0 on each of its parts; |Y_new| <= 48, and <= 32 for (12,4,4) and (14,4,2); the 3-split is one of
      (16,2,2), (12,6,2), (12,4,4), (14,4,2);
 (B4) |Y_E| <= the number of the row (32, 48, 30, 48, 0, 8, 0, 2 for the rows in the order of ROWS);
 (B6) for (16,2,2): eta = (c|C16, -c|Q) is one-to-one on Y_E, and so is eta' = (c|C16, -c|Q');
 (B10) (added after the reports, referee z20bb's change 3) a signing of Y_E has at most one pair with unequal sums that is not of the kind E;
       and (B4) reads with 0, 8, 0 for the rows (10,8,2), (10,6,4), (8,8,4);
 (B11) (added after the reports, Statement 7 (b''), mine) a signing of Y_E has NO pair with unequal sums that is not of the kind E;
       (referee z20bb, second look: on the moduli of this program, 3 or 9 times 25 or 125 times 7, (B10), (B11) and (B4) cannot
       fail once (B1) holds, since a triple of sums that they exclude has a pair of the kind E with the difference +-4, which
       needs the prime 11; and (B11) asserts the conclusion of (b'') only, not its clauses on v_5 of the witness's e);
 (B7) for every c of Y_new and every witness (j1, e) of c: v_5(e) is the level k_D of the structure of D, c|D = +-pi_D,
      and the three elements of each class of three are congruent modulo e;
 (B8) for (8,6,6): every c of Y_E has one sign on the class of eight and the other on both classes of six;
 (B9) if no level of 7 is live for C, Y_E is empty;  (B4') with fewer than ten elements of D: |Y_E| <= 32, 48, 30, 48, 0, 8, 0, 2;
 (B5) Z(C) lies in E(C) u Y(C) u Z_III(C); |Z_III(C)| <= the row's number III; |Z(C)| <= E + III + |Y_E| + |Y_new| and
      <= 31792; <= 31778 if C has no class of exactly three elements modulo 5.
usage: t_z23.py fixed | t_z23.py rand NUMBER SEED | t_z23.py fam NUMBER SEED | t_z23.py famE NUMBER SEED"""
import sys, random, time
import numpy as np
from lib3 import *
S20 = Signings(20)
ROWS = [(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]
EROW = {(16, 2, 2): 22880, (14, 4, 2): 24024, (12, 6, 2): 23760, (12, 4, 4): 26334, (10, 8, 2): 23520, (10, 6, 4): 26640, (8, 8, 4): 26656, (8, 6, 6): 27232}
IIIROW = {(16, 2, 2): 8832, (14, 4, 2): 6960, (12, 6, 2): 7408, (12, 4, 4): 5256, (10, 8, 2): 7008, (10, 6, 4): 4968, (8, 8, 4): 4512, (8, 6, 6): 4544}
YEROW = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}
YNROW = {(16, 2, 2): 48, (14, 4, 2): 32, (12, 6, 2): 48, (12, 4, 4): 32, (10, 8, 2): 0, (10, 6, 4): 0, (8, 8, 4): 0, (8, 6, 6): 0}
def SE(n):
    return set() if n <= 12 else {14, -14} if n == 14 else {14, -14, 4, -4} if n == 16 else {14, -14, 4, -4, 18, -18, 6, -6}

YE9 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}
def struct_level(Dv, n):
    """the structure (a), (b) or (c) of ten elements Dv and its level, or None"""
    k = 1
    while n % 5 ** k == 0:
        low = {}; high = {}
        for x in Dv:
            low.setdefault(x % 5 ** (k - 1), []).append(x); high.setdefault(x % 5 ** k, []).append(x)
        sizes = sorted((len(v) for v in high.values()), reverse=True)
        if len(low) == 1 and sizes == [2, 2, 2, 2, 2]: return 'b', k
        if len(low) == 1 and sizes == [6, 1, 1, 1, 1]: return 'c', k
        if len(low) == 2 and sorted(len(v) for v in low.values()) == [5, 5] and len(high) == 10: return 'a', k
        k += 1
    return None
def live7(C, n):
    l = 1
    while n % 7 ** l == 0:
        g = {}
        for x in C: g.setdefault(x % 7 ** (l - 1), set()).add(x % 7 ** l)
        if any(len(v) == 7 for v in g.values()): return True
        l += 1
    return False

def run(C, n, name, quiet=False):
    t0 = time.time()
    r = study(C, n, S20); K = r['K']; row = tuple(len(k) for k in K)
    assert row in EROW, row
    c5 = {}
    for k, b in enumerate(C): c5.setdefault(b % 5, []).append(k)
    sizes5 = sorted((len(v) for v in c5.values()), reverse=True)
    assert len(c5) <= 4 and sizes5[0] <= 10 and all(s <= 4 for s in sizes5[1:]), sizes5
    D = max(c5.values(), key=len); nD = len(D)
    cs = r['csum']; Y = [int(c) for c in r['Y']]
    YE = []; YN = []; mixed = 0
    for c in Y:
        e = signs_of(c, 20); a = [int(cs[t][c]) for t in range(3)]; anyE = False; anyO = False; nO = 0
        for s in range(3):
            for t in range(s + 1, 3):
                if a[s] == a[t]: continue
                U = [C[k] for k in K[s] + K[t]]; eta = [e[k] for k in K[s]] + [-e[k] for k in K[t]]
                isE = kindE(U, eta, n)
                if isE:
                    anyE = True
                    assert a[s] - a[t] in SE(len(U)), ('B1 kind E', a, row)
                else:
                    assert nD == 10 and all(k in K[s] + K[t] for k in D) and abs(a[s] - a[t]) in (10, 2), ('B1 other', a, row)
                    anyO = True; nO += 1
        (YE if anyE else YN).append(c)
        if anyE and anyO: mixed += 1
        if anyE: assert nO <= 1, 'B10'
        if anyE: assert nO == 0, 'B11'
    if nD < 10: assert not YN, 'B2'
    if YN:
        assert sizes5 == [10, 4, 3, 3], ('B3 sizes', sizes5)
        k3 = [t for t in range(3) if all(k in K[t] for k in D)]
        assert len(k3) == 1, 'B3 D in one class'
        k3 = k3[0]; o = [t for t in range(3) if t != k3]
        for c in YN:
            e = signs_of(c, 20)
            assert cs[o[0]][c] == cs[o[1]][c] != cs[k3][c], 'B3 sums'
            for v in c5.values():
                if len(v) == 3:
                    assert sorted(sum(1 for k in v if k in K[t]) for t in range(3)) == [1, 1, 1] and len(set(e[k] for k in v)) == 1, 'B3 three'
                elif len(v) == 4:
                    assert all(sum(e[k] for k in v if k in K[t]) == 0 for t in range(3)), 'B3 four'
        assert len(YN) <= YNROW[row], ('B3 number', len(YN), row)
    assert len(YE) <= YEROW[row], ('B4', len(YE), row)
    if nD < 10: assert len(YE) <= YE9[row], ("B4'", len(YE), row)
    if row == (16, 2, 2) and YE:
        keys = set()
        for c in YE:
            e = signs_of(c, 20); keys.add(tuple(int(e[k]) for k in K[0]) + tuple(int(-e[k]) for k in K[1]))
        assert len(keys) == len(YE), 'B6'
        keys2 = set()
        for c in YE:
            e = signs_of(c, 20); keys2.add(tuple(int(e[k]) for k in K[0]) + tuple(int(-e[k]) for k in K[2]))
        assert len(keys2) == len(YE), "B6 with A'"
    if YN:
        st = struct_level([C[k] for k in D], n); assert st is not None, 'B7 structure'
        kind, kD = st; hi = {}
        for k in D: hi.setdefault(C[k] % 5 ** kD, []).append(k)
        six = [v for v in hi.values() if len(v) == 6]
        for c in YN:
            e = signs_of(c, 20)
            if kind == 'c': assert len(set(e[k] for k in six[0])) == 1 and len(set(e[k] for k in D if k not in six[0])) == 1 and e[six[0][0]] != e[[k for k in D if k not in six[0]][0]], 'B7 pi_D'
            else: assert len(set(e[k] for k in D)) == 1, 'B7 pi_D'
            nw = 0
            for d, w in r['wit'].items():
                if not w[c]: continue
                nw += 1; ee = d // 3 ** r['j1']; k5 = 0
                while ee % 5 ** (k5 + 1) == 0: k5 += 1
                assert k5 == kD, ('B7 level', k5, kD)
                for v in c5.values():
                    if len(v) == 3: assert len(set(C[k] % ee for k in v)) == 1, 'B7 congruent'
            assert nw >= 1
    if row == (8, 6, 6):
        for c in YE:
            e = signs_of(c, 20)
            assert len(set(e[k] for k in K[0])) == 1 and all(e[k] == -e[K[0][0]] for k in K[1] + K[2]), 'B8'
    if not live7(C, n): assert not YE, 'B9'
    Z = r['Z']; nZ = int(Z.sum()); nIII = int(r['ZIII'].sum())
    uneq = ~((cs[0] == cs[1]) & (cs[1] == cs[2]))
    inY = np.zeros(S20.N, dtype=bool)
    if Y: inY[Y] = True
    assert not (Z & uneq & ~inY & ~r['ZIII']).any(), 'B5 cover'
    nE = int((Z & ~uneq).sum())
    assert nE <= EROW[row] and nIII <= IIIROW[row], ('B5 III', nIII, row)
    assert nZ <= EROW[row] + IIIROW[row] + len(YE) + len(YN) and nZ <= 31792, 'B5 number'
    if 3 not in sizes5: assert nZ <= 31778, 'B5 31778'
    if not quiet or Y:
        print('%s n=%d 3-split %s sizes modulo 5 %s |Z|=%d E=%d |Z_III|=%d |Y_E|=%d |Y_new|=%d ; signings by witness divisor (one signing may have several) %s ; %.0fs'
              % (name, n, row, sizes5, nZ, nE, nIII, len(YE), len(YN), {d: int(v.sum()) for d, v in r['wit'].items()} if not quiet else '-', time.time() - t0), flush=True)
    return dict(row=row, sizes=tuple(sizes5), Z=nZ, YE=len(YE), YN=len(YN), mixed=mixed, live7=live7(C, n))

# ---- fixed multisets
F8B = [209, 209, 515, 640, 787, 915, 1045, 1082, 1450, 1482, 1698, 1698, 1717, 1833, 1833, 1855, 2002, 2122, 2819, 2819]   # Z20's Fact 8 (b), Z_2835: 31778
REC20 = [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]                                        # Z_2835: 32256
def fixed():
    out = []
    # (1), (2): Fact 8 (b)'s residues modulo 81 and 7 with the lists (8,4,4,4) and (10,4,4,2) modulo 5
    for lst in ((8, 4, 4, 4), (10, 4, 4, 2)):
        r5 = [k for k, s in enumerate(lst) for _ in range(s)]
        C = [crt([x % 81, x % 7, r], [81, 7, 5]) for x, r in zip(sorted(F8B), r5)]
        out.append(run(C, 2835, "Fact 8 (b) of Z20 with %s modulo 5" % (lst,)))
    # (3): record20's residues modulo 81 and 7; modulo 25: D = (2,2,2,2,2), two classes of three with one element in each class of C, one class of four in C16
    c16 = [x for x in REC20 if x % 3 == 0]; P = [x for x in REC20 if x % 3 == 1]; Q = [x for x in REC20 if x % 3 == 2]
    def build(dres, name, mod5, extra=None):
        r = list(dres) + [1, 2] + [3, 3, 3, 3]
        C = [crt([x % 81, x % 7, y], [81, 7, mod5]) for x, y in zip(c16, r)] + [crt([x % 81, x % 7, y], [81, 7, mod5]) for x, y in zip(P + Q, [1, 2, 1, 2])]
        return run(C, 81 * 7 * mod5, name)
    out.append(build([0, 5, 10, 15, 20] * 2, "record20's residues modulo 81 and 7; (10,4,3,3) modulo 5, D = (2,2,2,2,2) modulo 25", 25))
    out.append(build([25 * x for x in range(5)] + [5 + 25 * x for x in range(5)], "the same with D = (5,5) modulo 25 and (1^5),(1^5) modulo 125", 125))
    # (4): kind (c): D = (6,1,1,1,1) modulo 25 with the six and one single element in seven classes modulo 7; small tree (modulus 3*25*7)
    d = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (5, 0), (10, 0), (15, 0), (20, 0)]
    f = [(1, 0)] * 3 + [(2, 3)] * 3 + [(3, 5)] * 4
    r3 = [0] * 10 + [0, 1, 2] + [0, 1, 2] + [0, 0, 0, 0]
    C = [crt([a, b[0], b[1]], [3, 25, 7]) for a, b in zip(r3, d + f)]
    out.append(run(C, 525, "D = (6,1,1,1,1) modulo 25, the six and a single element in seven classes modulo 7; (10,4,3,3); Z_525"))
    return out

def rand_ms(rng):
    row = rng.choice(ROWS + [(16, 2, 2), (12, 4, 4), (12, 6, 2), (14, 4, 2)])
    lst = rng.choice(((8, 4, 4, 4), (10, 4, 4, 2), (10, 4, 3, 3), (10, 4, 3, 3), (9, 4, 4, 3), (10, 4, 4, 2)))
    n3 = rng.choice((3, 9, 9)); p5 = rng.choice((25, 25, 125)); n = n3 * p5 * 7
    # class modulo 3 of each element
    k3 = [t for t, s in enumerate(row) for _ in range(s)]
    # class modulo 5 of each element: D into the largest class of C where it fits ('fit') or at random
    place = rng.choice(('fit', 'fit', 'rand'))
    c5 = [k for k, s in enumerate(lst) for _ in range(s)]
    if place == 'rand': rng.shuffle(c5)
    else:
        # D first (the largest class takes it), then the classes of three one element in each class of C, the rest at random
        slots = {t: [x for x in range(20) if k3[x] == t] for t in range(3)}
        c5 = [None] * 20
        dn = lst[0]; take = slots[0][:dn] if len(slots[0]) >= dn else slots[0] + slots[1][:dn - len(slots[0])]
        for x in take: c5[x] = 0
        free = {t: [x for x in slots[t] if c5[x] is None] for t in range(3)}
        cl = 1
        for s in lst[1:]:
            if s == 3 and all(free[t] for t in range(3)):
                for t in range(3): c5[free[t].pop()] = cl
            else:
                pool = [x for t in range(3) for x in free[t]]
                # keep a class of four together where it can be
                best = max(range(3), key=lambda t: len(free[t]))
                got = []
                while len(got) < s and free[best]: got.append(free[best].pop())
                while len(got) < s:
                    t = max(range(3), key=lambda t: len(free[t])); got.append(free[t].pop())
                for x in got: c5[x] = cl
            cl += 1
        assert None not in c5
    styleD = rng.choice(('b', 'c', 'a', 'same', 'rand', 'b', 'c'))
    Dx = [x for x in range(20) if c5[x] == 0]
    hi = {}; r7 = {}
    for pos, x in enumerate(Dx):
        if styleD == 'b': hi[x] = pos % 5
        elif styleD == 'c': hi[x] = 0 if pos < 6 else pos - 5
        elif styleD == 'a' and p5 == 125: hi[x] = (pos // 5) + 5 * (pos % 5)
        elif styleD == 'same': hi[x] = 0
        else: hi[x] = rng.randrange(p5 // 5)
        r7[x] = (pos + 1 if pos < 6 else 0) if styleD == 'c' else None
    st7 = rng.choice(('same', 'class', 'rand', 'form'))
    for x in range(20):
        if c5[x] != 0: hi[x] = rng.choice((0, 0, 0, rng.randrange(p5 // 5)))
        if r7.get(x) is None:
            r7[x] = 0 if st7 == 'same' else c5[x] if st7 == 'class' else rng.randrange(7) if st7 == 'rand' else (x % 7)
    r3 = [k3[x] + 3 * rng.randrange(n3 // 3) for x in range(20)]
    C = [crt([r3[x], (c5[x] + 5 * hi[x]) % p5, r7[x]], [n3, p5, 7]) for x in range(20)]
    return C, n

def fam_ms(rng, forceE=False):
    """structured: the small classes modulo 5 are cut over the classes of C in chosen ways (a class of three: one element in
    each; a class of four: whole or two and two; ...), D mostly inside one class of C; residues modulo 25 (125) and 7 in styles
    that make the class slices equal (congruent elements), with noise; or a union of two classes one full group at 7."""
    tight = rng.random() < 0.55
    while True:
        lst = (10, 4, 3, 3) if tight else rng.choice(((10, 4, 3, 3),) * 4 + ((10, 4, 4, 2),) * 2 + ((8, 4, 4, 4),) * 2 + ((9, 4, 4, 3),))
        def parts(z):
            if z == 3: p = (1, 1, 1) if tight else rng.choice(((1, 1, 1),) * 5 + ((3, 0, 0), (2, 1, 0)))
            elif z == 4: p = rng.choice(((4, 0, 0), (2, 2, 0))) if tight else rng.choice(((4, 0, 0), (4, 0, 0), (2, 2, 0), (2, 2, 0), (2, 1, 1), (3, 1, 0)))
            else: p = rng.choice(((2, 0, 0), (2, 0, 0), (1, 1, 0)))
            p = list(p); rng.shuffle(p); return p
        nD = lst[0]
        dp = [0, 0, nD] if (tight or rng.random() < 0.85) else list(rng.choice(((2, 0, nD - 2), (1, 1, nD - 2), (0, 4, nD - 4))))
        pl = [dp] + [parts(z) for z in lst[1:]]
        K = [sum(p[t] for p in pl) for t in range(3)]
        if all(k % 2 == 0 and k >= 2 for k in K) and tuple(sorted(K, reverse=True)) in EROW: break
    n3 = rng.choice((3, 3, 9)); styleD = rng.choice(('b', 'c', 'a')) if tight else rng.choice(('b', 'b', 'c', 'c', 'a', 'same', 'noise'))
    if forceE and styleD == 'c': styleD = 'b'
    p5 = 125 if styleD == 'a' else rng.choice((25, 25, 25, 125)); n = n3 * p5 * 7
    el = []                                   # (class of C, class modulo 5, index inside the class modulo 5)
    for c, p in enumerate(pl):
        pos = 0
        for t in range(3):
            for _ in range(p[t]): el.append((t, c, pos)); pos += 1
    # D: put its elements of K_3 in a random order of positions
    hi = {}; r7 = {}
    Dx = [x for x in range(20) if el[x][1] == 0]; rng.shuffle(Dx)
    for pos, x in enumerate(Dx):
        if styleD in ('b', 'noise'): hi[x] = pos % 5
        elif styleD == 'c': hi[x] = 0 if pos < 6 else pos - 5
        elif styleD == 'a': hi[x] = (pos // 5) + 5 * (pos % 5)
        else: hi[x] = 0
        if styleD == 'c': r7[x] = pos + 1 if pos < 6 else 0
    if styleD == 'noise': hi[Dx[0]] = rng.randrange(p5 // 5)
    if forceE and styleD == 'c': styleD = 'b'
    mode7 = 'E' if forceE else 'c' if styleD == 'c' else rng.choice(('const', 'class')) if tight else rng.choice(('const', 'class', 'E', 'E'))
    keep = 2.0 if tight else 0.93
    for c in range(1, len(lst)):
        xs = [x for x in range(20) if el[x][1] == c]
        h = rng.randrange(p5 // 5); v7 = rng.randrange(7)
        for x in xs:
            hi[x] = h if rng.random() < keep else rng.randrange(p5 // 5)
            if mode7 in ('c', 'class'): r7[x] = v7 if rng.random() < keep else rng.randrange(7)
            elif mode7 == 'const': r7[x] = 0
    if mode7 == 'const':
        for x in Dx: r7[x] = 0
    if mode7 == 'class':
        for x in Dx: r7[x] = 3
    if mode7 == 'E':
        prs = [(a, b) for a in range(3) for b in range(a + 1, 3) if K[a] + K[b] in (14, 16, 18)]
        if prs:
            a, b = rng.choice(prs); r = 3 - a - b
            if K[a] < K[b]: a, b = b, a
            U = [x for x in range(20) if el[x][0] in (a, b)]; rng.shuffle(U)
            pat = {14: [[q for q in range(7) for _ in (0, 1)]], 16: [[0, 0] + [q for q in range(7) for _ in (0, 1)]],
                   18: [[0, 0, 1, 1] + [q for q in range(7) for _ in (0, 1)], [0, 0, 0, 0] + [q for q in range(7) for _ in (0, 1)]]}[len(U)]
            pat = rng.choice(pat)
            for pos, x in enumerate(U): r7[x] = pat[pos]
            small = [x for x in range(20) if el[x][0] == b]; third = [x for x in range(20) if el[x][0] == r]; rng.shuffle(third)
            for pos, x in enumerate(third):
                if pos < len(small): r7[x] = r7[small[pos]]
                else: r7[x] = (pos - len(small)) // 2 % 7
        else:
            for x in range(20): r7[x] = 0
    if tight and rng.random() < 0.35:
        x = rng.randrange(20)
        if rng.random() < 0.5: hi[x] = rng.randrange(p5 // 5)
        else: r7[x] = rng.randrange(7)
    C = []
    for x in range(20):
        t, c, _ = el[x]
        r3 = t + 3 * (rng.randrange(n3 // 3) if rng.random() < 0.5 else 0)
        C.append(crt([r3, (c + 5 * hi[x]) % p5, r7[x]], [n3, p5, 7]))
    return C, n

if __name__ == '__main__':
    if sys.argv[1] == 'fixed':
        out = fixed()
    else:
        num = int(sys.argv[2]); rng = random.Random(int(sys.argv[3])); out = []
        while len(out) < num:
            C, n = fam_ms(rng) if sys.argv[1] == 'fam' else fam_ms(rng, True) if sys.argv[1] == 'famE' else rand_ms(rng)
            j1, K = split3(C)
            if K is None or tuple(len(k) for k in K) not in EROW: continue
            out.append(run(C, n, 'rand-%d' % len(out), quiet=True))
    by = {}
    for o in out:
        key = (o['row'], o['sizes']); b = by.setdefault(key, [0, 0, 0, 0]); b[0] += 1; b[1] = max(b[1], o['Z']); b[2] = max(b[2], o['YE']); b[3] = max(b[3], o['YN'])
    for key in sorted(by): print('  3-split %s, sizes modulo 5 %s: multisets %d, largest |Z| %d, largest |Y_E| %d, largest |Y_new| %d' % (key + tuple(by[key])))
    print('SUMMARY %s: multisets %d; with Y_new not empty %d; with Y_E not empty %d; with both %d; signings of Y_E with a pair that is not of the kind E, total %d; without a live level of 7: %d; largest |Z| %d; no assertion failed'
          % (sys.argv[1], len(out), sum(1 for o in out if o['YN']), sum(1 for o in out if o['YE']), sum(1 for o in out if o['YE'] and o['YN']), sum(o['mixed'] for o in out), sum(1 for o in out if not o['live7']), max(o['Z'] for o in out)))
