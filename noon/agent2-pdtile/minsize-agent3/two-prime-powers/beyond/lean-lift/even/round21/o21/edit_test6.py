"""one-off: test_o21d.py: the labels of the Corollary P line say the numbers that are asserted now; the family r1533
gets a design in which II has signings with unequal sums (both classes of three in one class modulo 5)"""
s = open('test_o21d.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("the largest count %d (asserted <= 62838); prime to 5: %d, the largest count %d (asserted <= 199102,", "the largest count %d (asserted <= 62702); prime to 5: %d, the largest count %d (asserted <= 198864,")
rep("""def gen_r1533():
    ps = [3, 5] + rng.choice([[], [7], [7], [7, 11]]); n = 1
""", """def gen_r1533():
    if rng.random() < 0.5:
        n = 15 * rng.choice([1, 1, 7]); order = rng.sample(range(m), m); c = rng.randrange(5); others = [j for j in range(5) if j != c]; rng.shuffle(others)
        kc, ks = rng.choice([(1, [4, 4, 4, 2]), (3, [4, 4, 2, 2]), (7, [2, 2, 2, 2]), (5, [4, 2, 2, 2]), (1, [6, 4, 2, 2]), (3, [6, 2, 2, 2])])
        r3 = {t: (0 if k < 15 else 1 if k < 18 else 2) for k, t in enumerate(order)}; r5 = {t: c for t in order}; pos = kc
        for j, sz in zip(others, ks):
            for t in order[pos:pos + sz]: r5[t] = j
            pos += sz
        ms = [3, 5] + ([7] if n % 7 == 0 else [])
        return [lib19.crt([r3[t], r5[t]] + ([0] if n % 7 == 0 else []), ms) for t in range(m)], n
    ps = [3, 5] + rng.choice([[], [7], [7], [7, 11]]); n = 1
""")
open('test_o21d.py', 'w').write(s)
