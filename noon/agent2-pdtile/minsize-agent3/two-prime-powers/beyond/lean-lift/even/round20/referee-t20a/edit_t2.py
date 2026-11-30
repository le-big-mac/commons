# one-off: makes t_exact2.py from the copy of t_exact.py (adds the set check of (b), the 306, a family without single elements)
s = open("t_exact2.py").read()
a = '''        note("extra heavy %s (bound %d)" % (sizes, extra), ex, B, n)
'''
b = a + '''        # the cover of (b) as sets: N' minus Pure_i minus (a) lies in T(B, i) and T''
        T = OUT0.copy()
        codes = np.arange(1 << 20)
        classes = {}
        for j, x in enumerate(B):
            classes.setdefault(x % 5 ** i, []).append(j)
        for pos in classes.values():
            Bc = [B[j] for j in pos]
            Nc = np.zeros(1 << len(pos), dtype=bool)
            for d in divisors(n):
                Nc |= bad_at(Bc, d)
            r = np.zeros(1 << 20, dtype=np.int64)
            for t, j in enumerate(pos):
                r |= ((codes >> j) & 1) << t
            T &= Nc[r]
        T2 = np.zeros(1 << 20, dtype=bool)
        if sizes == (12, 2, 2, 2, 2):
            big = max(classes.values(), key=len)
            mk = sum(1 << j for j in big)
            T2[mk] = True; T2[((1 << 20) - 1) ^ mk] = True
        rest = NP & ~bad[5 ** i] & ~A
        check(not (rest & ~T & ~T2).any(), "N20 (b): the cover by Pure_i, (a), T(B,i), T'' as sets", B, n)
        nt = int(T.sum())
        check(nt <= {(10, 4, 2, 2, 2): 96, (12, 2, 2, 2, 2): 128}.get(sizes, 0), "N20 (b): |T(B,i)| met %d" % nt, B, n)
        note("T(B,i) heavy %s" % (sizes,), nt, B, n)
        if sizes == (12, 2, 2, 2, 2):
            note("T'' signings in N'", int((NP & T2).sum()), B, n)
            check(nprime <= 1840, "REFEREE's: (12,2,2,2,2) at most 1840, met %d" % nprime, B, n)
            if (NP & T2).any():
                check(na <= 112, "REFEREE's: T'' in N' leaves at most 112 in (a), met %d" % na, B, n)
'''
assert s.count(a) == 1
s = s.replace(a, b)
a = '''    for q in cnt:
        note("N_%d outside F_0" % q, cnt[q], B, n)
'''
b = a + '''    if 7 in f and live[7]:
        l = live[7][0]
        groups = {}
        for x in B:
            groups.setdefault(x % 7 ** (l - 1), Counter())[x % 7 ** l] += 1
        fulls = [g for g in groups.values() if len(g) == 7]
        if all(min(g.values()) >= 2 for g in fulls):
            check(cnt[7] <= 306, "C20 (7): no full group with a single element: at most 306, met %d" % cnt[7], B, n)
            note("N_7 outside F_0, no single element", cnt[7], B, n)
'''
assert s.count(a) == 1
s = s.replace(a, b)
a = '''gens = {"57": gen_57,'''
b = '''def gen_ns7():
    # one full group of 7 without a single element; residues of 5 by pattern
    sizes, R = rng.choice([((5, 5, 2, 2, 2, 2, 2), 0), ((5, 5, 2, 2, 2, 2, 2), 0), ((8, 2, 2, 2, 2, 2, 2), 0), ((7, 3, 2, 2, 2, 2, 2), 0),
                           ((5, 3, 2, 2, 2, 2, 2), 2), ((3, 3, 2, 2, 2, 2, 2), 4), ((4, 4, 3, 3, 2, 2, 2), 0), ((7, 2, 2, 2, 2, 2, 2), 1),
                           ((5, 2, 2, 2, 2, 2, 2), 3), ((6, 3, 3, 2, 2, 2, 2), 0), ((2, 2, 2, 2, 2, 2, 2), 6), ((5, 4, 3, 2, 2, 2, 2), 0)])
    m5 = rng.choice([5, 5, 25])
    B = []
    for t, r in enumerate(sizes):
        k = rng.random()
        if r == 5 and k < .6:
            res = rng.choice([[0, 1, 2, 3, 4], [0, 0, 0, 1, 2], [0, 0, 1, 2, 3], [1, 2, 3, 4, 0]])
        elif r == 2 and k < .7:
            res = [0, 0]
        elif r == 3 and k < .6:
            res = rng.choice([[1, 2, 3], [0, 0, 0], [2, 3, 4]])
        elif r == 8 and k < .6:
            res = rng.choice([[0, 0, 1, 1, 2, 2, 3, 3], [1, 1, 2, 2, 3, 3, 4, 4], [0] * 8])
        elif r == 7 and k < .6:
            res = rng.choice([[0, 0, 0, 1, 2, 3, 4], [1, 1, 2, 2, 3, 3, 4], [0] * 7])
        else:
            res = [rng.choice([0, 0, 1, 2, 3, 4]) for _ in range(r)]
        B += [crt((x * (m5 // 5) if rng.random() < .5 else x, t), (m5, 7)) for x in res]
    for _ in range(R):
        B.append(crt((rng.randrange(5), 0), (m5, 7)) + 7 * m5 * 0)
    n = m5 * 7
    if R:  # the others in another class modulo 7: use Z_(m5*49), the group in the class 0 modulo 7
        n = m5 * 49
        B = [crt((x % m5, 7 * (x % 7)), (m5, 49)) for x in B[:20 - R]] + [crt((rng.choice([0, 0, 1]), 1), (m5, 49)) for _ in range(R)]
    return B, n, "ns7"


gens = {"ns7": gen_ns7, "57": gen_57,'''
assert s.count(a) == 1
s = s.replace(a, b)
open("t_exact2.py", "w").write(s)
print("edited")
