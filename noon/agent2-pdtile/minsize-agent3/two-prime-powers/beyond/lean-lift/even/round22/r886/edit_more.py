"""one-off edits (run through the wrapper; compute nothing):
(1) lib886.py: Remark L as assertions (|III minus F_0| <= 11200 if v_3(n) <= j_0 + 1, <= 15040 if v_3(n) <= j_0 + 2);
(2) test886.py: shapes with 27 (two exponents above j_0) with the classes of eight parted (4,2,2) at level 2 or 3;
(3) trip886.py: Remark L for the triples (levels on one exponent: at most 11200; on two: at most 15040)."""
s = open('lib886.py').read()
old = "        assert r['III'] <= 16192, ('Lemma III886', B, n, r['III'])\n"
new = old + "        v3n = v3(n)\n        if v3n <= j0 + 1: assert r['III'] <= 11200, ('Remark L, one exponent', B, n, r['III'])\n        if v3n <= j0 + 2: assert r['III'] <= 15040, ('Remark L, two exponents', B, n, r['III'])\n"
assert s.count(old) == 1; s = s.replace(old, new); open('lib886.py', 'w').write(s)
t = open('test886.py').read()
old = "    shape = rng.choice(['15', '15', '105', '105', '105', '75', '525', '165', '195', '45', '315', '1155'])\n"
new = "    shape = rng.choice(['15', '15', '105', '105', '105', '75', '525', '165', '195', '45', '315', '1155', '135', '945'])\n"
assert t.count(old) == 1; t = t.replace(old, new)
old = "    cols = [(r3, q3)]\n"
new = """    if shape in ('135', '945'):
        q3 = 27; lx, lx2, ly = rng.choice([2, 3]), rng.choice([2, 3]), rng.choice([2, 3])
        e8 = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1], [0] * 8]); e8b = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2, 2, 2]])
        e6 = rng.choice([[0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2], [0] * 6, [0, 0, 0, 0, 1, 2]])
        r3 = [0 + 3 ** (lx - 1) * y for y in e8] + [1 + 3 ** (lx2 - 1) * y for y in e8b] + [2 + 3 ** (ly - 1) * y for y in e6]
    cols = [(r3, q3)]
"""
assert t.count(old) == 1; t = t.replace(old, new)
old = "    if shape in ('105', '525', '315', '1155'):"
new = "    if shape in ('105', '525', '315', '1155', '945'):"
assert t.count(old) == 1; t = t.replace(old, new)
open('test886.py', 'w').write(t)
u = open('trip886.py').read()
old = "    best = max(best, t); bestF = max(bestF, F); big[t // 2000 * 2000] += 1\n"
new = """    V = set(v for pr in profs for v in pr[1] if pr[1][v]); kk = len(V)
    if kk <= 1: assert t <= 11200, ('Remark L, one exponent', Ks, n, t)
    if kk == 2: assert t <= 15040, ('Remark L, two exponents', Ks, n, t)
    mxk[kk] = max(mxk.get(kk, 0), t); st['random triples with levels on %d exponents' % kk] += 1
""" + old
assert u.count(old) == 1; u = u.replace(old, new)
old = "st = Counter(); t0 = time.time(); big = Counter(); nt = 0; ncl = 0; best = 0; bestF = 0\n"
assert u.count(old) == 1; u = u.replace(old, old + "mxk = {}\n")
old = "print('random triples by range of 2000 of the count:', sorted(big.items()))\n"
assert u.count(old) == 1; u = u.replace(old, old + "print('largest count of random triples by the number of exponents that carry levels (Remark L asserted: 11200 for one, 15040 for two):', sorted(mxk.items()))\n")
open('trip886.py', 'w').write(u)
print('lib886.py, test886.py, trip886.py edited')
