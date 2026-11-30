s = open('test_s866.py').read()
old = "    else: kX, kY, kZ = randvec(8), randvec(6), randvec(6)\n    mode = rng.choice(['pairs', 'pairs', 'free', 'seven'])\n    B = build(m, kX, kY, kZ, mode); n = 3 * m; nB += 1\n"
new = '''    else: kX, kY, kZ = randvec(8), randvec(6), randvec(6)
    mode = rng.choice(['pairs', 'pairs', 'free', 'seven'])
    if fam == 'n7x':
        # X: one class modulo 7 (eight elements), Y and Z: one element in each other class modulo 7; modulo 5: X as (4,1,1,1,1)
        # or (3,2,1,1,1) or (8), Y and Z each in one class (the class of four of X, mostly): the unions X u Y, X u Z can have
        # the structures ((8,1^6); 0) of 7 with twenty signings of N_7x each; then one to three elements are moved at random
        m = rng.choice([35, 35, 175, 385]); c0 = rng.randrange(5)
        x5 = rng.choice([[c0] * 4 + [(c0 + t) % 5 for t in (1, 2, 3, 4)], [c0] * 3 + [(c0 + 1) % 5] * 2 + [(c0 + t) % 5 for t in (2, 3, 4)], [c0] * 8, [c0] * 4 + [(c0 + 1) % 5] * 4])
        cy = c0 if rng.random() < 0.8 else rng.randrange(5); cz = c0 if rng.random() < 0.8 else rng.randrange(5)
        r5 = x5 + [cy] * 6 + [cz] * 6; r7 = [0] * 8 + [1, 2, 3, 4, 5, 6] * 2; r3 = [0] * 8 + [1] * 6 + [2] * 6
        for _ in range(rng.choice([0, 0, 1, 2, 3])):
            q = rng.randrange(20)
            if rng.random() < 0.5: r5[q] = rng.randrange(5)
            else: r7[q] = rng.randrange(7)
        B = []
        for q in range(20):
            res = [(r3[q], 3), (r5[q], 5), (r7[q], 7)] + ([(rng.randrange(m // 35), m // 35)] if m > 35 else [])
            b = 0
            for ai, mi in res: M = 3 * m // mi; b += ai * M * pow(M, -1, mi)
            B.append(b % (3 * m))
    else: B = build(m, kX, kY, kZ, mode)
    n = 3 * m; nB += 1
'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "            if n5 == 0: assert nn <= 22, ('Remark N14\\' fails', Aset, m); mx['N\\' of fourteen with N_5 empty'] = max(mx['N\\' of fourteen with N_5 empty'], nn)\n"
assert s.count(old2) == 1
open('test_s866.py', 'w').write(s)
