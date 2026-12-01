src = open("fa.py").read()
new_fn = r'''
def build_host():
    """classes laid so that signings bad at 5^k * m (k > i live) exist, and perturbed ones that the lemma excludes"""
    K = rng.choice([2, 3, 3])
    k = rng.randint(2, K)
    m0 = rng.choice([1, 7, 7, 7, 49, 11, 13, 77, 91])
    r = rng.random()
    if r < 0.2:
        u = list(rng.choice(named_u + [(5,5,5,5,0),(7,7,6,0,0),(7,5,8,0,0),(5,5,5,5,2),(7,7,4,2,0),(5,7,8,0,0)])); rng.shuffle(u)
        if sum(u) >= 18:
            m0 = rng.choice([1, 7, 7, 11, 13])
    else:
        while True:
            u = [rng.choice([0, 0, 0, 2, 2, 4, 5, 5, 5, 6, 7, 7, 7, 8, 8, 1, 3]) for _ in range(5)]
            if 5 <= sum(u) <= 17 and max(u) >= 5: break
    Y = 5 ** (K - 1)
    gm = rng.choice(["allsame", "allsame", "allsame", "persub", "rand"])
    x0 = rng.randrange(m0)
    perturb = rng.random() < 0.3
    U = []; cls = []
    for t in range(5):
        rr = u[t]
        if rr == 0: continue
        a = rng.randrange(5)
        def sub(j):
            if k == 2: return j + 5 * (0 if K == 2 else 0)
            return a + 5 * j
        def otherpair():
            if k == 3:
                a2 = rng.choice([x for x in range(5) if x != a]); return a2 + 5 * rng.randrange(5)
            return None
        ys = None; seven = False
        typ = None
        if rr == 5:
            typ = "h5"
        elif rr == 7:
            typ = rng.choice(["h7a", "h7b", "s7"])
        elif rr % 2 == 0:
            typ = rng.choice(["one", "pairs"])
        else:
            typ = "rnd"
        if perturb and rng.random() < 0.5:
            typ = rng.choice(["p-h5+x", "p-41111", "p-22111", "p-rnd", "p-h5+pairin", "p-one"])
        if typ == "h5":
            ys = [sub(j) for j in range(5)]
        elif typ == "h7a":
            y2 = otherpair()
            if y2 is None:
                j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j0)]
            else:
                ys = [sub(j) for j in range(5)] + [y2, y2]
        elif typ == "h7b":
            j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j0)]
        elif typ == "s7":
            j0 = rng.randrange(5); ys = [sub(j0)] * 7; seven = True
        elif typ == "one":
            j0 = rng.randrange(5); ys = [sub(j0)] * rr
        elif typ == "pairs":
            ys = []
            while len(ys) < rr:
                y2 = rng.randrange(Y); ys += [y2, y2]
            ys = ys[:rr]
        elif typ == "p-h5+x" and rr >= 5:
            ys = [sub(j) for j in range(5)] + [rng.choice([sub(rng.randrange(5)), rng.randrange(Y)]) for _ in range(rr - 5)]
        elif typ == "p-41111" and rr >= 8:
            j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0)] * 3
        elif typ == "p-22111" and rr >= 7:
            j0, j1 = rng.sample(range(5), 2); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j1)] + [rng.randrange(Y) for _ in range(rr - 7)]
        elif typ == "p-h5+pairin" and rr >= 7:
            j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j0)] + [sub(j0)] * (rr - 7)
        elif typ == "p-one":
            j0 = rng.randrange(5); ys = [sub(j0)] * rr; seven = (rr == 7)
        else:
            ys = [rng.randrange(Y) for _ in range(rr)]
        # residues modulo m0
        if m0 == 1:
            ms = [0] * rr
        elif seven and m0 % 7 == 0 and rng.random() < 0.85:
            p7 = 49 if m0 % 49 == 0 else 7
            other = m0 // p7
            if p7 == 49 and rng.random() < 0.5:
                base7 = rng.randrange(7); r7 = [base7 + 7 * j for j in range(7)]
            else:
                hh = rng.randrange(p7 // 7); r7 = [j + 7 * hh for j in range(7)]
            rng.shuffle(r7)
            o = x0 % other if other > 1 else 0
            ms = [crt([x, o], [p7, other]) if other > 1 else x for x in r7]
        elif gm == "allsame":
            ms = [x0] * rr
        elif gm == "persub":
            mp = {}
            ms = [mp.setdefault(y, rng.randrange(m0)) for y in ys]
            if typ in ("h5", "h7a", "h7b") and rng.random() < 0.7:
                xx = rng.randrange(m0); ms = [xx] * 5 + ms[5:]
                if typ == "h7b": ms = [xx] * 7
        else:
            ms = [rng.randrange(m0) for _ in range(rr)]
        for y, x in zip(ys, ms):
            U.append(crt([t + 5 * y, x], [5 ** K, m0]) if m0 > 1 else t + 5 * y)
            cls.append(t)
    return K, m0, tuple(u), U, cls
'''
src = src.replace("def fullgroup_in_class(elts, k):", new_fn + "\ndef fullgroup_in_class(elts, k):")
src = src.replace("    K, m0, u, U, cls = build()\n", "    K, m0, u, U, cls = build_host() if rng.random() < 0.65 else build()\n")
open("fa.py", "w").write(src)
