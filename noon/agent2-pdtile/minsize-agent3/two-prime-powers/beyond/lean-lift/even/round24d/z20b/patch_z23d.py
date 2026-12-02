"""one-off edit of t_z23.py: more clauses asserted (B6 to B9, and the second line of Statement 7 (b)); mixed signings counted"""
s = open('t_z23.py').read()
# 1. docstring
old = " (B5) Z(C) lies in E(C) u Y(C) u Z_III(C);"
new = ''' (B6) for (16,2,2): eta = (c|C16, -c|Q) is one-to-one on Y_E;
 (B7) for every c of Y_new and every witness (j1, e) of c: v_5(e) is the level k_D of the structure of D, c|D = +-pi_D,
      and the three elements of each class of three are congruent modulo e;
 (B8) for (8,6,6): every c of Y_E has one sign on the class of eight and the other on both classes of six;
 (B9) if no level of 7 is live for C, Y_E is empty;  (B4') with fewer than ten elements of D: |Y_E| <= 32, 48, 30, 48, 0, 8, 0, 2;
 (B5) Z(C) lies in E(C) u Y(C) u Z_III(C);'''
assert old in s; s = s.replace(old, new)
# 2. helpers
old = "def run(C, n, name, quiet=False):"
new = '''YE9 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}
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

def run(C, n, name, quiet=False):'''
assert old in s; s = s.replace(old, new)
# 3. mixed signings
old = "        e = signs_of(c, 20); a = [int(cs[t][c]) for t in range(3)]; anyE = False\n"
new = "        e = signs_of(c, 20); a = [int(cs[t][c]) for t in range(3)]; anyE = False; anyO = False\n"
assert old in s; s = s.replace(old, new)
old = "                    assert nD == 10 and all(k in K[s] + K[t] for k in D) and abs(a[s] - a[t]) in (10, 2), ('B1 other', a, row)\n"
new = old + "                    anyO = True\n"
assert old in s; s = s.replace(old, new)
old = "        (YE if anyE else YN).append(c)\n"
new = old + "        if anyE and anyO: mixed += 1\n"
assert old in s; s = s.replace(old, new)
old = "    YE = []; YN = []\n"
new = "    YE = []; YN = []; mixed = 0\n"
assert old in s; s = s.replace(old, new)
# 4. the new assertions, before (B5)
old = "    assert len(YE) <= YEROW[row], ('B4', len(YE), row)\n"
new = old + '''    if nD < 10: assert len(YE) <= YE9[row], ("B4'", len(YE), row)
    if row == (16, 2, 2) and YE:
        keys = set()
        for c in YE:
            e = signs_of(c, 20); keys.add(tuple(int(e[k]) for k in K[0]) + tuple(int(-e[k]) for k in K[1]))
        assert len(keys) == len(YE), 'B6'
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
'''
assert old in s; s = s.replace(old, new)
# 5. report
old = "    return dict(row=row, sizes=tuple(sizes5), Z=nZ, YE=len(YE), YN=len(YN))"
new = "    return dict(row=row, sizes=tuple(sizes5), Z=nZ, YE=len(YE), YN=len(YN), mixed=mixed, live7=live7(C, n))"
assert old in s; s = s.replace(old, new)
old = "    print('SUMMARY %s: multisets %d; with Y_new not empty %d; with Y_E not empty %d; largest |Z| %d; no assertion failed'\n          % (sys.argv[1], len(out), sum(1 for o in out if o['YN']), sum(1 for o in out if o['YE']), max(o['Z'] for o in out)))"
new = "    print('SUMMARY %s: multisets %d; with Y_new not empty %d; with Y_E not empty %d; with both %d; signings of Y_E with a pair that is not of the kind E, total %d; without a live level of 7: %d; largest |Z| %d; no assertion failed'\n          % (sys.argv[1], len(out), sum(1 for o in out if o['YN']), sum(1 for o in out if o['YE']), sum(1 for o in out if o['YE'] and o['YN']), sum(o['mixed'] for o in out), sum(1 for o in out if not o['live7']), max(o['Z'] for o in out)))"
assert old in s; s = s.replace(old, new)
open('t_z23.py', 'w').write(s)
