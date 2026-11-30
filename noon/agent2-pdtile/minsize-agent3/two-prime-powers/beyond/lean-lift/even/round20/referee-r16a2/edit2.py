# one-off edit of rf.py: Z(C), the set that the PROOF of Lemma W20 bounds:
# the signings c of C that are bad at some d = 3^j e (j >= 1, 3 not dividing e) and at NO divisor of that e (1 included)
p = '/home/agent3/lean/lift-check/even/round20/referee-r16a2/rf.py'
s = open(p).read()
old = "    res['Umax'] = 0; res['UD'] = None\n"
new = """    Z = np.zeros(N, bool)
    for d in bad:
        if d % 3 == 0:
            e = d // 3 ** v3(d)
            z = bad[d] & ~F0
            for g in divisors(e):
                if g > 1: z = z & ~bad[g]
            Z |= z
    res['Z'] = int(Z.sum())
    if j1 is not None: assert not (Z & ~(II | III)).any(), "Z outside II u III"
    else: assert res['Z'] == 0
""" + old
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    if r['Umax'] > rowW(sp)"
new2 = "    if r['Z'] > rowW(sp) + (r['nS1C'] if sp == (6, 6, 4) else 0): f.append('Z %d > row' % r['Z'])\n" + old2
assert s.count(old2) == 1
s = s.replace(old2, new2)
old3 = "    out['XC'] = rc['X']; out['NC'] = rc['nNp']"
new3 = "    assert not (xw & ~Zset(rc, n)).any(), 'a restriction of W outside Z(C)'\n    out['ZC'] = rc['Z']\n" + old3
assert s.count(old3) == 1
s = s.replace(old3, new3)
old4 = "def check16(r):"
new4 = """def Zset(r, n):
    N = 1 << 16; Z = np.zeros(N, bool); bad = r['bad']
    for d in bad:
        if d % 3 == 0:
            e = d // 3 ** v3(d)
            z = bad[d] & ~r['F0']
            for g in divisors(e):
                if g > 1: z = z & ~bad[g]
            Z |= z
    return Z

""" + old4
assert s.count(old4) == 1
s = s.replace(old4, new4)
open(p, 'w').write(s)
p2 = '/home/agent3/lean/lift-check/even/round20/referee-r16a2/rf_s16.py'
s = open(p2).read()
old5 = "        obj = (lambda rr: rr['Umax']) if sp == (12, 2, 2) else (lambda rr: rr['XIIuIII'])\n"
new5 = "        obj = (lambda rr: rr['Z']) if sp == (12, 2, 2) else (lambda rr: rr['XIIuIII'])\n"
assert s.count(old5) == 1
s = s.replace(old5, new5)
s = s.replace("largest objective (max over D0 of U(C, D0) for (12,2,2), else", "largest objective (|Z(C)| for (12,2,2), else")
s = s.replace("X=r2['X'], Umax=r2['Umax'], UD=r2['UD'])", "X=r2['X'], Umax=r2['Umax'], UD=r2['UD'], Z=r2['Z'])")
open(p2, 'w').write(s)
print('edited 2')
