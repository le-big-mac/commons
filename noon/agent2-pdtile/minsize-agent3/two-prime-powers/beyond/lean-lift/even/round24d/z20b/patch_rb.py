"""one-off edit after the referees' reports: t_z1.py (A6: referee z20ba's F2; A7: Statement 3^0; docstring), t_z23.py
(B10: a signing of Y_E has at most one pair not of the kind E, referee z20bb's change 3; the numbers 0, 8, 0; B6 with A'
too; docstring), enum3.py (the column 'at most one difference outside SE'; the triples with one; docstring; stub removed),
rows3.py (the three rows of the second table), t_b16.py (docstring)."""
def rep(s, old, new, count=1):
    assert s.count(old) >= 1, old[:70]
    return s.replace(old, new)
# ---------- t_z1.py
s = open('t_z1.py').read()
s = rep(s, '"""Z20b, test of Statements 1 and 2 (Z1):', '"""Z20b, test of Statements 1, 2, 3 and 3^0 (Z1):')
s = rep(s, " (A5) Z(C) lies in E(C) u Y(C) u Z_III(C); |Z_III(C)| <= 4 |Z(C16)|; |Z(C16)| <= 2226; |Z(C)| <= 22880 + |Y(C)| + 8904 and <= 32328.",
 " (A5) Z(C) lies in E(C) u Y(C) u Z_III(C); |Z_III(C)| <= 4 |Z(C16)|; |Z(C16)| <= 2226; |Z(C)| <= 22880 + |Y(C)| + 8904 and <= 32328;\n"
 " (A6) (added after the reports, referee z20ba's F2) if |Y(C)| > 518, then A and A' are each one full group (4,4,4,4,2) at a level of 5;\n"
 "      so |Z(C)| > 32302 only then;\n"
 " (A7) (Statement 3^0) |Z(C16)| <= 2208 if the 3-split of C16 is not (6,6,4); for (6,6,4): |Z(C16)| <= 1872 + 336 + |Y(C16)|, |Y(C16)| <= 18;\n"
 "      |Z(C)| <= 32256 unless C16 has the 3-split (6,6,4) and Y(C16) is not empty.")
s = rep(s, "def zcount(C16, n):\n    r = study(C16, n, S16)\n    return int(r['Z'].sum())\n",
 "def zcount(C16, n):\n    r = study(C16, n, S16)\n    return int(r['Z'].sum()), (tuple(len(k) for k in r['K']) if r['K'] else ()), (len(r['Y']) if 'Y' in r else 0)\n\n"
 "def group44442(A, n):\n    \"\"\"is A one full group (4,4,4,4,2) at a level of 5?\"\"\"\n    i = 1\n    while n % 5 ** i == 0:\n        cl = {}\n        for a in A: cl[a % 5 ** i] = cl.get(a % 5 ** i, 0) + 1\n        if len(cl) > 1: return sorted(cl.values()) == [2, 4, 4, 4, 4]\n        i += 1\n    return False\n")
s = rep(s, "    z16 = zcount([C[k] for k in K[0]], n)\n    assert nIII <= 4 * z16 and z16 <= 2226, ('A5 III', nIII, z16)\n",
 "    z16, split16, y16 = zcount([C[k] for k in K[0]], n)\n    assert nIII <= 4 * z16 and z16 <= 2226, ('A5 III', nIII, z16)\n"
 "    if len(Y) > 518: assert group44442(A, n) and group44442(A2, n), 'A6'\n"
 "    if nZ > 32302: assert len(Y) > 518, 'A6 number'\n"
 "    if split16 == (6, 6, 4): assert z16 <= 1872 + 336 + y16 and y16 <= 18, ('A7', z16, y16)\n"
 "    else: assert z16 <= 2208, ('A7', z16, split16)\n"
 "    if nZ > 32256: assert split16 == (6, 6, 4) and y16 > 0, 'A7 32256'\n")
s = rep(s, "    return dict(Y=len(Y), yN=yN, two=len(two1) + len(two2), Z=nZ, np=max(len(Np1) + len(Ex1), len(Np2) + len(Ex2)), z16=z16, III=nIII)",
 "    return dict(Y=len(Y), yN=yN, two=len(two1) + len(two2), Z=nZ, np=max(len(Np1) + len(Ex1), len(Np2) + len(Ex2)), z16=z16, III=nIII, y16=y16, big=len(Y) > 518)")
s = rep(s, "largest |Z(C16)| %d; largest |Z_III| %d; no assertion failed'", "largest |Z(C16)| %d; largest |Z_III| %d; with |Y| > 518: %d; with Y(C16) not empty: %d; no assertion failed'")
s = rep(s, "max(t['z16'] for t in tot), max(t['III'] for t in tot)))", "max(t['z16'] for t in tot), max(t['III'] for t in tot), sum(1 for t in tot if t['big']), sum(1 for t in tot if t['y16'])))")
open('t_z1.py', 'w').write(s)
# ---------- t_z23.py
s = open('t_z23.py').read()
s = rep(s, " (B6) for (16,2,2): eta = (c|C16, -c|Q) is one-to-one on Y_E;", " (B6) for (16,2,2): eta = (c|C16, -c|Q) is one-to-one on Y_E, and so is eta' = (c|C16, -c|Q');\n (B10) (added after the reports, referee z20bb's change 3) a signing of Y_E has at most one pair with unequal sums that is not of the kind E;\n       and (B4) reads with 0, 8, 0 for the rows (10,8,2), (10,6,4), (8,8,4);")
s = rep(s, "YEROW = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 32, (10, 6, 4): 32, (8, 8, 4): 32, (8, 6, 6): 2}",
           "YEROW = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}")
s = rep(s, "e = signs_of(c, 20); a = [int(cs[t][c]) for t in range(3)]; anyE = False; anyO = False\n", "e = signs_of(c, 20); a = [int(cs[t][c]) for t in range(3)]; anyE = False; anyO = False; nO = 0\n")
s = rep(s, "                    anyO = True\n", "                    anyO = True; nO += 1\n")
s = rep(s, "        if anyE and anyO: mixed += 1\n", "        if anyE and anyO: mixed += 1\n        if anyE: assert nO <= 1, 'B10'\n")
s = rep(s, "        assert len(keys) == len(YE), 'B6'\n", "        assert len(keys) == len(YE), 'B6'\n        keys2 = set()\n        for c in YE:\n            e = signs_of(c, 20); keys2.add(tuple(int(e[k]) for k in K[0]) + tuple(int(-e[k]) for k in K[2]))\n        assert len(keys2) == len(YE), \"B6 with A'\"\n")
open('t_z23.py', 'w').write(s)
# ---------- enum3.py
s = open('enum3.py').read()
s = rep(s, '"""Z20b, a step of proof (Statement 6):', '"""Z20b, a step of proof (Statement 7 (b) and (b\')):')
s = rep(s, "The least total over the six orders is printed.", "The least total over the six orders is printed.  Added after the reports (referee z20bb's change 3): the column 'at most\none difference in X' (a signing of Y_E has at most one pair that is not of the kind E), and the triples of sums that have\na pair of the kind E and exactly one difference in X.")
s = rep(s, "def triples(k, X):\n    out = []", "def triples(k, X, atmost=3):\n    out = []")
s = rep(s, "                if ok: out.append(t)", "                nx = sum(1 for s in range(3) for u in range(s + 1, 3) if t[s] != t[u] and t[s] - t[u] not in SE(k[s] + k[u]))\n                if ok and nx <= atmost: out.append(t)")
s = rep(s, "def bound(k, X):\n    T = triples(k, X);", "def bound(k, X, atmost=3):\n    T = triples(k, X, atmost);")
a = s.index("    print('3-split | X = {} |"); 
s = s[:a] + '''    print('3-split | X = {} | X = {+-10} | X = {+-2} | X = {+-10,+-2} | X = {+-10,+-2}, at most one difference in X | Z20 (iitab.out; typed here)')
    BOTH = frozenset((10, -10, 2, -2))
    for k in ROWS:
        v = [bound(k, frozenset(X)) for X in ((), (10, -10), (2, -2), (10, -10, 2, -2))] + [bound(k, BOTH, 1)]
        print(k, '|', ' | '.join(map(str, v)), '|', Z20[k])
        assert v[0] <= v[1] and v[0] <= v[2] and v[4] <= v[3]
        assert v[1] == Z20[k]
    assert [bound(k, BOTH, 1) for k in ROWS] == [64, 48, 30, 48, 0, 8, 0, 2]
    for k in ROWS:
        mixed = [t for t in triples(k, BOTH, 1) if any(t[s] - t[u] in SE(k[s] + k[u]) for s in range(3) for u in range(s + 1, 3))
                 and any(t[s] != t[u] and t[s] - t[u] not in SE(k[s] + k[u]) for s in range(3) for u in range(s + 1, 3))]
        print(k, 'triples of sums with a pair of the kind E and exactly one difference in X:', mixed)
    print('(6,6,4): triples with X = {}:', triples((6, 6, 4), frozenset()))
'''
open('enum3.py', 'w').write(s)
# ---------- rows3.py
s = open('rows3.py').read()
s = rep(s, "YE10 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 32, (10, 6, 4): 32, (8, 8, 4): 32, (8, 6, 6): 2}",
           "YE10 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}   # after the reports: Statement 7 (b')")
s = rep(s, "assert max(t10.values()) == 31792 == t10[(16, 2, 2)] and sorted(t10.values())[-2] == 31778 == t10[(8, 6, 6)] and sorted(t10.values())[-3] == 31670",
           "assert max(t10.values()) == 31792 == t10[(16, 2, 2)] and sorted(t10.values())[-2] == 31778 == t10[(8, 6, 6)] and sorted(t10.values())[-3] == 31670\nassert (t10[(10, 8, 2)], t10[(10, 6, 4)], t10[(8, 8, 4)]) == (30528, 31616, 31168)\n# what the two asked numbers rest on: without Statement 2 (64 for 32 in the row (16,2,2)); with T18's 4896 for T20's 4512 in the row (8,8,4)\nprint('the row (16,2,2) with the enumeration\\'s 64 for the 32 of Statement 7 (a): Z2', 22880 + 8832 + 64, '; Z3', 22880 + 8832 + 64 + 48)\nprint('the row (8,8,4) with 4896 for 4512: Z2', 26656 + 4896 + YE9[(8, 8, 4)], '; Z3', 26656 + 4896 + YE10[(8, 8, 4)])\nprint('Z1 against the map\\'s numbers: 32428 - 32328 =', 32428 - 32328, '; 32346 - 32328 =', 32346 - 32328, '; 22880 + 518 + 8904 =', 22880 + 518 + 8904)")
open('rows3.py', 'w').write(s)
# ---------- t_b16.py
s = open('t_b16.py').read()
s = rep(s, 'r"""Z20b, test of Statement 7 (Lemma B\'):', 'r"""Z20b, test of Statement 8 (Lemma B\'), for sixteen elements with the classes (6,6,4) only:')
open('t_b16.py', 'w').write(s)
