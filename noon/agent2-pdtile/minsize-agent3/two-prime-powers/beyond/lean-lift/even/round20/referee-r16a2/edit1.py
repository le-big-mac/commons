# one-off edit of rf.py: U(C, D0), the count that the PROOF of Lemma W20 bounds, for every D0 | n0
p = '/home/agent3/lean/lift-check/even/round20/referee-r16a2/rf.py'
s = open(p).read()
old = "    res['XIIuIII'] = int(((II | III) & ~F0).sum())\n"
new = old + """    # U(C, D0) = the signings c outside F_0(C), bad at some 3^j e with j >= j1 and e | D0, and bad at no g > 1 dividing D0:
    # what W can take from C if the two pairs are congruent exactly modulo 3^k D0; the proof of Lemma W20 uses of W
    # only (star), so it bounds every U(C, D0) by the row's number.  D0 = n0 gives X; D0 = 1 the pure powers of 3.
    res['Umax'] = 0; res['UD'] = None
    if j1 is not None:
        k3 = v3(n); n0 = n // 3 ** k3
        for D0 in divisors(n0):
            good = OR([bad[d] for d in bad if v3(d) >= j1 and D0 % (d // 3 ** v3(d)) == 0], N)
            excl = OR([bad[g] for g in bad if g % 3 and D0 % g == 0], N)
            u = int((good & ~F0 & ~excl).sum())
            if u > res['Umax']: res['Umax'] = u; res['UD'] = D0
"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    if r['X'] > rowW(sp) + (r['nS1C'] if sp == (6, 6, 4) else 0): f.append('X %d > row' % r['X'])\n"
new2 = old2 + "    if r['Umax'] > rowW(sp) + (r['nS1C'] if sp == (6, 6, 4) else 0): f.append('U %d > row at D0 = %s' % (r['Umax'], r['UD']))\n"
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(p, 'w').write(s)
p2 = '/home/agent3/lean/lift-check/even/round20/referee-r16a2/rf_s16.py'
s = open(p2).read()
old3 = "        obj = (lambda rr: rr['X']) if sp == (12, 2, 2) else (lambda rr: rr['XIIuIII'])\n"
new3 = "        obj = (lambda rr: rr['Umax']) if sp == (12, 2, 2) else (lambda rr: rr['XIIuIII'])\n"
assert s.count(old3) == 1
s = s.replace(old3, new3)
s = s.replace("largest objective (X(C) for (12,2,2), else", "largest objective (max over D0 of U(C, D0) for (12,2,2), else")
s = s.replace("bestparts = dict(II=r2['nII'], III=r2['nIII'], Np=r2['nNp'], bad=r2['nBAD'], S1C=r2.get('nS1C'))", "bestparts = dict(II=r2['nII'], III=r2['nIII'], Np=r2['nNp'], bad=r2['nBAD'], S1C=r2.get('nS1C'), X=r2['X'], Umax=r2['Umax'], UD=r2['UD'])")
open(p2, 'w').write(s)
print('edited')
