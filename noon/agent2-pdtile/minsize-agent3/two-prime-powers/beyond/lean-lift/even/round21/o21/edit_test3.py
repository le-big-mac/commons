"""one-off: test_o21b.py gets the families lev11 (two live levels of 11) and d20b (3-split (19,1,1), the twenty
elements D with one of T20's seven heavy lists of sizes modulo 5 and classes of even size modulo 7)"""
s = open('test_o21b.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("""single structures or near ones at 11, 13, 17, 19; S_3 and S_5 mostly inside the class of thirteen).\"\"\"""", """single structures or near ones at 11, 13, 17, 19; S_3 and S_5 mostly inside the class of thirteen), lev11 (two live
levels of 11 on a modulus with 121: the classes (11,1^10) modulo 11 and the class of eleven in eleven classes modulo
121), d20b (3-split (19,1,1) on Z_105, the twenty elements D = B less u_2 with one of T20's seven heavy lists of
sizes modulo 5 and classes of even size modulo 7, u_2 mostly in the classes of u_1).\"\"\"""")
rep("""['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133']""", """['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133', 'lev11', 'd20b']""")
rep("""stat = {'c133_allb': 0,""", """def gen_lev11():
    ps = [121] + rng.choice([[5], [3, 5], [3, 7], [5, 7], [3, 5, 7]]); n = 1
    for p in ps: n *= p
    order = rng.sample(range(m), m); c = rng.sample(range(11), 11); d = rng.sample(range(11), 11); r121 = {}
    for k, t in enumerate(order[:11]): r121[t] = c[0] + 11 * d[k]
    for k, t in enumerate(order[11:]): r121[t] = c[k + 1] + 11 * rng.randrange(11)
    cols = [r121]
    for p in ps[1:]:
        if rng.random() < 0.5: cols.append({t: 0 for t in range(m)} if rng.random() < 0.5 else single_digits(p, rng.sample(range(m), p - 1)))
        else: cols.append({t: rng.randrange(p) if rng.random() < 0.3 else 0 for t in range(m)})
    return [lib19.crt([col[t] for col in cols], ps) for t in range(m)], n
def gen_d20b():
    n = 105; order = rng.sample(range(m), m); u1, u2 = order[0], order[1]; rest = [t for t in order if t != u2]
    r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
    def lay(p, sizes):
        rng.shuffle(rest); res = {}; cls = rng.sample(range(p), p); pos = 0
        for cc, sz in zip(cls, sizes):
            for t in rest[pos:pos + sz]: res[t] = cc
            pos += sz
        res[u2] = res[u1] if rng.random() < 0.8 else rng.randrange(p)
        return res
    r5 = lay(5, rng.choice([[4, 4, 4, 4, 4], [4, 4, 4, 4, 4], [6, 4, 4, 4, 2], [6, 6, 4, 2, 2], [8, 4, 4, 2, 2], [8, 6, 2, 2, 2], [10, 4, 2, 2, 2], [12, 2, 2, 2, 2]]))
    r7 = lay(7, rng.choice([[4, 4, 4, 2, 2, 2, 2], [4, 4, 4, 2, 2, 2, 2], [6, 4, 2, 2, 2, 2, 2], [8, 2, 2, 2, 2, 2, 2]]))
    return [lib19.crt([r3[t], r5[t], r7[t]], [3, 5, 7]) for t in range(m)], n
EXTRA = {'c133': gen_c133, 'lev11': gen_lev11, 'd20b': gen_d20b}
stat = {'c133_allb': 0,""")
rep("""B, n = gen_c133() if fam == 'c133' else gen(fam);""", """B, n = EXTRA[fam]() if fam in EXTRA else gen(fam);""")
open('test_o21b.py', 'w').write(s)
