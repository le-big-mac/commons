"""Role R888, revision after the referees.  Extends my programs (run through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
# ---- pieces888.py: r888a's O2 (80 unless large or fives) and r888b's change 4 (S5 = Q_1 + Q_2 + Q_3; 0 unless TWO unions are large there)
s = open(D + 'pieces888.py').read()
old = "            assert nA <= 96, ('a union that is not large with more than 96', A, nA)\n            info[(j, l)] = dict(n=nA, large=None)\n"
new = "            assert nA <= 96, ('a union that is not large with more than 96', A, nA)\n            fives = g is not None and tuple(sorted(g[1].values(), reverse=True)) == (5, 5, 2, 2, 2)      # one full group (5,5,2,2,2) at its first live level\n            assert fives or nA <= 80, ('a union that is neither large nor fives with more than 80', A, nA)   # Statement U (v) (referee r888a's O2)\n            info[(j, l)] = dict(n=nA, large=None, fives=fives)\n"
assert old in s; s = s.replace(old, new)
old = "        assert not s5 or 'L' in kinds                                                      # Remark X (X2): S5 > 0 needs a union that is large at level i\n"
new = "        assert not s5 or kinds.count('L') >= 2                                             # Remark X (X2), referee r888b's change 4: S5 > 0 needs TWO unions that are large at level i\n        assert s5 == Qform(k[0], k[1], k[2]) + Qform(k[1], k[0], k[2]) + Qform(k[2], k[0], k[1]), 'S5 = Q_1 + Q_2 + Q_3'\n"
assert old in s; s = s.replace(old, new)
s = s.replace("  per union of sixteen: |N'| <= 96 unless large; if large: N_5 = five equal sums +-2 inside N', at most 8 others;\n", "  per union of sixteen: |N'| <= 96 unless large, and <= 80 unless large or one full group (5,5,2,2,2) at its first live level;\n      if large: N_5 = five equal sums +-2 inside N', at most 8 others;\n")
s = s.replace("  when B lies in five classes modulo 5^i of one class modulo 5^(i-1): the signings of S' bad at 3^(j_0) 5^i = the formula S5 of s5max.py.\n", "  when B lies in five classes modulo 5^i of one class modulo 5^(i-1): the signings of S' bad at 3^(j_0) 5^i = the formula S5 of s5max.py\n      = Q_1 + Q_2 + Q_3, and 0 unless TWO unions are large at level i.\n")
open(D + 'pieces888.py', 'w').write(s)
# ---- s888g.py: the largest values of W in table (G2)
g = open(D + 's888g.py').read()
old = "best = (-1, None); n2 = 0; nheavy = 0; bestnh = (-1, None); three = 0\n"
new = old + "Wvals = {}\n"
assert old in g; g = g.replace(old, new)
old = "            assert W <= TOP, (k1, k2, k3, W)\n"
new = old + "            Wvals[W] = Wvals.get(W, 0) + 1\n"
assert old in g; g = g.replace(old, new)
old = "print('ASSERTED: (G1) at most'"
new = "print('     the largest values of W in (G2) (value, ways):', sorted(Wvals.items(), reverse=True)[:4])\n" + old
assert old in g; g = g.replace(old, new)
open(D + 's888g.py', 'w').write(g)
# ---- g888.py: referee r888a's O3 (every class with signings in O)
g = open(D + 'g888.py').read()
old = "print('g888: every assertion passed')\n"
new = '''def largestF_all(L):
    """as largestF, over the distributions in which EVERY class has a signing in O"""
    o, zeta = dists(L); keep = o.any(axis=1); o = o[keep]; zeta = zeta[keep]; w = o + zeta; best = 0
    for i in range(len(o)):
        F = (w[i][None, :] * w) @ w.T - (zeta[i][None, :] * zeta) @ zeta.T
        best = max(best, int(F.max()))
    return best, len(o) ** 3
(f1, c1), (f2, c2) = largestF_all(1), largestF_all(2)
print('(6) every class with a signing in O: the largest F on one level', f1, '(', c1, 'choices), on two levels', f2, '(', c2, 'choices)')
assert f1 == 18944 and f2 == 49952
''' + old
assert old in g; g = g.replace(old, new); open(D + 'g888.py', 'w').write(g)
# ---- u16test.py: Statement U (v)
u = open(D + 'u16test.py').read()
old = "            assert nA <= 96, ('NOT LARGE AND ABOVE 96', n, A, nA)\n"
new = old + "            fv = fives_at(A, n); nfives += fv\n            assert fv or nA <= 80, ('NEITHER LARGE NOR FIVES AND ABOVE 80', n, A, nA)\n            if fv and nA > best_f[0]: best_f = (nA, (n, sorted(A)))\n            if not fv and nA > best_o[0]: best_o = (nA, (n, sorted(A)))\n"
assert old in u; u = u.replace(old, new)
old = "def large_at(A, n):\n"
new = '''def fives_at(A, n):
    """one full group (5,5,2,2,2) at the first live level of 5"""
    i = 1
    while n % 5 ** i == 0:
        if len({a % 5 ** (i - 1) for a in A}) == 1:
            cl = {}
            for a in A: cl[a % 5 ** i] = cl.get(a % 5 ** i, 0) + 1
            if len(cl) == 5: return tuple(sorted(cl.values(), reverse=True)) == (5, 5, 2, 2, 2)
        i += 1
    return False
''' + old
assert old in u; u = u.replace(old, new)
old = "    done = 0; nlarge = 0; best_not = (-1, None); best = (-1, None); hist = {}\n"
new = "    done = 0; nlarge = 0; best_not = (-1, None); best = (-1, None); hist = {}; nfives = 0; best_f = (-1, None); best_o = (-1, None)\n"
assert old in u; u = u.replace(old, new)
old = "    print(f'   those that are not large, by |N\\'| (from, how many): {sorted(hist.items())}')\n"
new = old + "    print(f'   Statement U (v) asserted: one full group (5,5,2,2,2) at the first live level (\"fives\"): {nfives} multisets, largest |N\\'| {best_f[0]} (bound 96); neither large nor fives: largest |N\\'| {best_o[0]} (bound 80)')\n"
assert old in u; u = u.replace(old, new)
u = u.replace("FIVES = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 4, 4), (6, 6, 2, 2), (5, 5, 2, 2, 2),", "FIVES = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 4, 4), (6, 6, 2, 2), (5, 5, 2, 2, 2), (5, 5, 2, 2, 2), (5, 5, 2, 2, 2), (8, 6, 2), (12, 4), (11, 5), (9, 7),")
open(D + 'u16test.py', 'w').write(u)
# ---- battery.py: a kind in which B lies in two classes modulo 5 and unions are two full groups at the second level (referee r888b's change 2)
b = open(D + 'battery.py').read()
old = "    if kind == 'random': fives = [[rng.randrange(p5) for i in range(8)] for j in range(3)]\n"
new = old + '''    elif kind == 'twoclass':            # referee r888b's multisets E1 to E4 (unions that are two full groups at level 2 of 5, or a full group and two outside), moved by a unit and a shift modulo 25, the classes in a drawn order
        T = rng.choice(E_TEMPL); u = rng.choice([x for x in range(1, 25) if x % 5]); t = rng.randrange(25)
        fives = [[(u * x + t) % 25 for x in row] for row in T]; rng.shuffle(fives); assert p5 == 25
        for row in fives: rng.shuffle(row)
'''
assert old in b; b = b.replace(old, new)
old = "def make(rng, kind, a3, p5, p7):\n"
new = "E_TEMPL = [[[0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]], [[0] * 6 + [1, 1], [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]],\n           [[0] * 5 + [5] * 3, [0] * 5 + [5] * 3, [10, 15, 20, 1, 6, 11, 16, 21]], [[0] * 5 + [1] * 3, [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]]]\n" + old
assert old in b; b = b.replace(old, new)
old = "('two', 1, 5, 49), ('random', 2, 25, 7)]"
new = "('two', 1, 5, 49), ('random', 2, 25, 7), ('twoclass', 1, 25, 7), ('twoclass', 1, 25, 1), ('twoclass', 2, 25, 7), ('twoclass', 1, 25, 7)]"
assert old in b; b = b.replace(old, new)
b = b.replace("  random  residues drawn from small pools, no plan at 5\n", "  random  residues drawn from small pools, no plan at 5\n  twoclass  (added after the reports) B in two classes modulo 5: referee r888b's multisets E1 to E4 moved by a unit and a shift modulo 25\n")
open(D + 'battery.py', 'w').write(b)
# ---- built888.py: the referees' multisets
t = open(D + 'built888.py').read()
old = "if __name__ == '__main__':\n"
new = '''# ---- ADDED AFTER THE REPORTS: referee r888b's multisets (its extra888.py and its battery), recounted here
E1 = [[0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]]
tests.append(('R1 referee r888b E1: no large union, two unions two full groups (7,1,1,1,1), (1^5) at level 2 of 5, on Z_75', ) + build((3, 25), [[(j, x) for x in E1[j]] for j in range(3)]) + (dict(S=2450),))
tests.append(('R2 referee r888b E1 with every class (2,1^6) at 7, on Z_525', ) + build((3, 25, 7), [[(j, x, y) for x, y in zip(E1[j], [0, 0, 1, 2, 3, 4, 5, 6])] for j in range(3)]) + (dict(S=2486),))
tests.append(('R3 referee r888b: exactly one large union, on Z_525', 525, [375, 0, 75, 225, 150, 300, 201, 51, 55, 130, 460, 310, 190, 490, 220, 145, 275, 125, 425, 200, 50, 500, 350, 425], dict(S=3396)))
F1 = [[0] * 8, [0] * 8, [1, 1, 2, 2, 3, 3, 4, 4]]
tests.append(('R4 referee r888b F1: the kind of (f) with every class (2,1^6) at 7, on Z_105', ) + build((3, 5, 7), [[(j, x, y) for x, y in zip(F1[j], [0, 0, 1, 2, 3, 4, 5, 6])] for j in range(3)]) + (dict(S=6308),))
F2 = [[0, 0, 5, 5, 10, 10, 15, 20], [0, 0, 5, 5, 10, 10, 15, 20], [1, 1, 2, 2, 3, 3, 4, 4]]
tests.append(('R5 referee r888b F2: the kind of (f), the class of sixteen (4,4,4,2,2) modulo 25, every class (2,1^6) at 7, on Z_525', ) + build((3, 25, 7), [[(j, x, y) for x, y in zip(F2[j], [0, 0, 1, 2, 3, 4, 5, 6])] for j in range(3)]) + (dict(S=6308),))
''' + old
assert t.count(old) == 1; t = t.replace(old, new); open(D + 'built888.py', 'w').write(t)
print('rev_patch1: done')
