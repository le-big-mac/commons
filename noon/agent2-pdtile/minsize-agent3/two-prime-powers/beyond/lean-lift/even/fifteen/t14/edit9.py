p = '/home/agent3/lean/lift-check/even/fifteen/t14/srchE.py'; s = open(p).read()
old = "    B = [rng.randrange(n) for _ in range(m)]; h = A @ w[np.array(B)]; cur = cnt(h); rb = (cur, B[:]); STEPS = 15000; runs += 1\n"
new = """    if n % 385 == 0 and rng.random() < 0.8:          # a start near the known multisets with 22 (the first referee's on Z_385, and one of test_e.py on Z_1925)
        if n % 1925 == 0 and rng.random() < 0.5: B0, n0 = [75, 110, 250, 425, 495, 500, 650, 750, 880, 1150, 1265, 1400, 1775, 1825], 1925
        else: B0, n0 = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345], 385
        B = [(b + n0 * rng.randrange(n // n0)) % n for b in B0]
        for _ in range(rng.randint(1, 4)): B[rng.randrange(m)] = rng.randrange(n)
    else: B = [rng.randrange(n) for _ in range(m)]
    h = A @ w[np.array(B)]; cur = cnt(h); rb = (cur, B[:]); STEPS = 15000; runs += 1
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "        T = 3.0 * (0.3 / 3.0) ** (step / STEPS)\n"; new = "        T = 2.0 * (0.3 / 2.0) ** (step / STEPS)\n"
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s); print('edited')
