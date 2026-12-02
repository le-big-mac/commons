s = open('t_n18.py').read()
old = """    A = [x % n for x in r]"""
new = """    if n % 25 == 0 and 0.6 <= st < 0.9:
        # two levels of 5 forced: the classes modulo 5 with given sizes, and inside each class the second digits with given sizes
        first = rng.choice([(16, 2), (10, 8), (12, 6), (9, 9), (14, 4), (13, 5), (18,), (10, 6, 2), (8, 8, 2), (10, 4, 4), (11, 5, 2), (6, 6, 6)])
        def parts(m):
            if m <= 2: return [m]
            opts = [p for p in [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (2, 2, 2, 2, 2), (4, 2, 2, 2, 2), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (1, 1, 1, 1, 1), (5, 1, 1, 1, 1), (9, 1, 1, 1, 1), (3, 3, 1, 1, 1),
                                (2, 2, 2, 1, 1), (4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (10, 2, 2, 2, 2), (4, 1, 1, 1, 1), (2, 2, 2, 2, 1), (6, 1, 1, 1, 1), (3, 1, 1, 1, 1), (4, 4, 2, 1, 1)] if sum(p) == m]
            if opts and rng.random() < 0.85: return list(rng.choice(opts))
            if m >= 10 and rng.random() < 0.5:      # two full groups cannot sit in one class modulo 25; one subclass, or two
                return [m]
            a = rng.randrange(1, m); return [a, m - a]
        cls1 = list(range(5)); rng.shuffle(cls1); t = 0
        for q1, sz in zip(cls1, first):
            pp = parts(sz); cls2 = list(range(5)); rng.shuffle(cls2)
            for q2, s2 in zip(cls2, pp):
                for _ in range(s2):
                    r[t] = r[t] - (r[t] % 25) + q1 + 5 * q2; t += 1
        assert t == 18
    A = [x % n for x in r]"""
assert s.count(old) == 1
open('t_n18.py', 'w').write(s.replace(old, new))
