s = open('rfframe.py').read()
old = "    r['eta_values'] = int(len(np.unique(eta)))\n"
assert s.count(old) == 1
s = s.replace(old, old + "    r['eta'] = eta\n")
open('rfframe.py', 'w').write(s)
t = open('t_rows.py').read()
old = "            cnt7 = r['S_eta'](b7 & ~b5) if callable(r.get('S_eta')) else None\n"
assert t.count(old) == 1
t = t.replace(old, "            cnt7 = int((b7 & ~b5)[r['eta']].sum())\n")
old = "            extra += ' | 9+(a): level %d, Q_7 %d, |A(A)| %d, |A^7| %d, |A(A) minus A^7| %d, bound for S %d' % (lA, Q7, int(AA.sum()), int(A7.sum()), rest, 7200 + Q7 + rest)\n"
assert t.count(old) == 1
t = t.replace(old, "            extra += ' | 9+(a): level %d, Q_7 %d, signings of S with eta bad at 7^l and not in Pure %d, |A(A)| %d, |A^7| %d, |A(A) minus A^7| %d, bound for S %d' % (lA, Q7, cnt7, int(AA.sum()), int(A7.sum()), rest, 7200 + Q7 + rest)\n            if cnt7 > Q7: msgs.append('Statement 9+ (a): %d > Q_7 %d' % (cnt7, Q7))\n")
open('t_rows.py', 'w').write(t)
