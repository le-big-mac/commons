"""one-off edit of t_z1.py: a fourth family ('e664'): the class of sixteen is T16's multiset of its Remark E664' (Z20's
planted control: sixteen elements on Z_15 with |Z| = 1872 + 10, the ten in Y(C_16)), lifted to the class 0 modulo 3 of Z_45
(classes modulo 9 = its classes modulo 3), or to Z_315 with residues modulo 7; the two pairs with residues modulo 5 (and 7)
at random, equal inside a pair or not.  Here |Z(C_16)| > 1872, the case in which Statement 3 allows more than 32256."""
s = open('t_z1.py').read()
old = "    else:\n        num = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))\n        for it in range(num):\n            C, n = rand_ms(rng)\n"
new = '''    elif what == 'e664':
        num = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
        M16 = [0, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]
        for it in range(num):
            with7 = rng.random() < 0.5; n = 315 if with7 else 45
            def el(c3, r5, r7):
                return crtl([c3, r5, r7], [9, 5, 7]) if with7 else crtl([c3, r5], [9, 5])
            s7 = rng.choice(('zero', 'pairs', 'rand'))
            C = [el(3 * (x % 3), x % 5, 0 if s7 == 'zero' else (k // 2) % 7 if s7 == 'pairs' else rng.randrange(7)) for k, x in enumerate(M16)]
            for c3 in (1, 2):
                a = c3 + 3 * rng.randrange(3); r5 = rng.randrange(5); r7 = rng.randrange(7)
                same = rng.random() < 0.6
                C.append(el(a, r5, r7)); C.append(el(a if rng.random() < 0.8 else c3 + 3 * rng.randrange(3), r5 if same else rng.randrange(5), r7 if same else rng.randrange(7)))
            tot.append(run(C, n, 'e664-%d' % it))
'''
assert old in s; s = s.replace(old, new + old)
s = s.replace("usage: t_z1.py fixed | t_z1.py bx NUMBER SEED | t_z1.py rand NUMBER SEED", "usage: t_z1.py fixed | t_z1.py bx NUMBER SEED | t_z1.py rand NUMBER SEED | t_z1.py e664 NUMBER SEED")
old = "    return dict(Y=len(Y), yN=yN, two=len(two1) + len(two2), Z=nZ, np=max(len(Np1) + len(Ex1), len(Np2) + len(Ex2)))"
new = "    return dict(Y=len(Y), yN=yN, two=len(two1) + len(two2), Z=nZ, np=max(len(Np1) + len(Ex1), len(Np2) + len(Ex2)), z16=z16, III=nIII)"
assert old in s; s = s.replace(old, new)
old = "largest |N\\'(A)|+|Exc(A)| %d; no assertion failed'\n          % (what, len(tot), sum(1 for t in tot if t['Y']), max(t['Y'] for t in tot), max(t['Z'] for t in tot), sum(1 for t in tot if t['two']), sum(t['yN'] for t in tot), max(t['np'] for t in tot)))"
new = "largest |N\\'(A)|+|Exc(A)| %d; largest |Z(C16)| %d; largest |Z_III| %d; no assertion failed'\n          % (what, len(tot), sum(1 for t in tot if t['Y']), max(t['Y'] for t in tot), max(t['Z'] for t in tot), sum(1 for t in tot if t['two']), sum(t['yN'] for t in tot), max(t['np'] for t in tot), max(t['z16'] for t in tot), max(t['III'] for t in tot)))"
assert old in s, 'summary'
s = s.replace(old, new)
open('t_z1.py', 'w').write(s)
