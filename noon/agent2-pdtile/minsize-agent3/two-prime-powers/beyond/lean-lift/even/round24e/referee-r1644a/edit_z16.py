s = open('t_z16.py').read()
old = "# (3) random classes of sixteen"
new = '''# (4) the residues modulo 81 of D6 (1872 + 336 at the powers of 3) with the built pattern (7,7,2) laid on its 3-classes
cl0 = [k for k in range(16) if r81[k] % 3 == 0]; cl1 = [k for k in range(16) if r81[k] % 3 == 1]; cl2 = [k for k in range(16) if r81[k] % 3 == 2]
assert (len(cl0), len(cl1), len(cl2)) == (6, 6, 4)
for rep in range(max(2, nrep // 4)):
    perm = random.sample(range(5), 5); perm2 = random.sample(range(5), 5)
    dD, dDp, dF = random.sample(range(5), 3)
    def r25(cl, sub): return cl + 5 * sub
    K3 = [r25(dD, perm[0]), r25(dD, perm[1]), r25(dD, perm[2]), r25(dDp, perm2[0]), r25(dDp, perm2[1]), r25(dDp, perm2[2])]
    K1 = [r25(dD, perm[3]), r25(dD, perm[4]), r25(dDp, perm2[3]), r25(dDp, perm2[4])] + [r25(dF, 0)] * 2
    K2 = [r25(dD, perm[3]), r25(dD, perm[4]), r25(dDp, perm2[3]), r25(dDp, perm2[4])]
    for six_a, six_b in ((cl0, cl1), (cl1, cl0)):
        a = random.sample(six_a, 6); b = random.sample(six_b, 6); c = random.sample(cl2, 4)
        C = [rc.crt([r81[k], r], [81, 25]) for k, r in zip(a, K3)] + [rc.crt([r81[k], r], [81, 25]) for k, r in zip(b, K1)] + [rc.crt([r81[k], r], [81, 25]) for k, r in zip(c, K2)]
        record('D6 residues modulo 81 with the built (7,7,2): misses "each at most six"', C, 2025)
# (3) random classes of sixteen'''
assert s.count(old) == 1
open('t_z16.py', 'w').write(s.replace(old, new))
