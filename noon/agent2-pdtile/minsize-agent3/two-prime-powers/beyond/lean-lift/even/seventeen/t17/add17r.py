# ================= added after the three referees' reports =================
def lay_ns(rng, m, sizes):
    order = list(range(m)); rng.shuffle(order); k = sum(sizes)
    if k == m: c7 = shape_res(rng, 7, m, sizes, order); p7 = 7
    else: c7 = two_level(rng, 7, m, sizes, order); p7 = 49
    subs = []; pos = 0
    for s_ in sizes: subs.append(order[pos:pos + s_]); pos += s_
    return c7, p7, subs, order[k:]
def res5_ns(rng, m, sizes, subs, left, same):
    a, b, c, d, e = rng.sample(range(5), 5); c5 = [rng.randrange(5)] * m
    for t in subs:
        if len(t) == 2:
            if same: c5[t[0]] = c5[t[1]] = rng.randrange(5)
            else: c5[t[0]], c5[t[1]] = d, e
        elif len(t) == 3:
            for i, r in zip(t, (a, b, c)): c5[i] = r
        elif len(t) == 4:
            r = rng.choice([a, b, c])
            for i, x in zip(t, (d, e, r, r)): c5[i] = x
        elif len(t) == 5:
            for i, x in zip(t, (a, b, c, d, e) if same else (a, b, c, c, c)): c5[i] = x
    if left:
        r = rng.randrange(5)
        for i in left: c5[i] = r
    if rng.random() < 0.15: c5[rng.randrange(m)] = rng.randrange(5)
    return c5
NS17 = [(3, 3, 3, 2, 2, 2, 2), (3, 2, 2, 2, 2, 2, 2), (4, 3, 2, 2, 2, 2, 2), (5, 2, 2, 2, 2, 2, 2), (5, 2, 2, 2, 2, 2, 2), (2,) * 7, (4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2)]
def gen_g7(rng):
    """seventeen elements on Z_35 or Z_245: a group of 7 without a single element, residues of 5 as the hand counts need"""
    m = 17; sizes = rng.choice(NS17); c7, p7, subs, left = lay_ns(rng, m, sizes)
    c5 = res5_ns(rng, m, sizes, subs, left, same=(sizes[0] == 5 and rng.random() < 0.5))
    return [crt([c5[i], c7[i]], [5, p7]) for i in range(m)], 5 * p7
NS16 = [(2,) * 7, (4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (3, 2, 2, 2, 2, 2, 2)]
def gen_g7x16(rng):
    m = 16; sizes = rng.choice(NS16); c7, p7, subs, left = lay_ns(rng, m, sizes)
    c5 = res5_ns(rng, m, sizes, subs, left, same=(rng.random() < 0.3))
    if sizes[0] != 3 and rng.random() < 0.5: c5 = [rng.randrange(5) for _ in range(m)] if rng.random() < 0.5 else [0] * m
    return [crt([c5[i], c7[i]], [5, p7]) for i in range(m)], 5 * p7
def gen_e11(rng):
    """aimed at |Y_11| = 4: heavy at 7, (7,1^10) at 11, u_1, u_2 in T_11, the seven elements A'' with ((1^5); 2) at level 2 of 5"""
    m = 17; idx = list(range(m)); rng.shuffle(idx); u1, u2 = idx[0], idx[1]
    S11 = idx[7:]; b0 = S11[0]; App = [u1] + idx[2:7] + [b0]
    out2 = rng.sample(App, 2); five = [x for x in App if x not in out2]
    c0, c1 = rng.sample(range(5), 2); digs = rng.sample(range(5), 5); c25 = [0] * m
    for x, dg in zip(five, digs): c25[x] = c0 + 5 * dg
    r2 = c1 + 5 * rng.randrange(5)
    for x in out2: c25[x] = r2
    for x in S11: c25[x] = c25[b0]
    c25[u2] = c25[u1]
    if rng.random() < 0.2: c25[rng.randrange(m)] = rng.randrange(25)
    c11 = residues(rng, 11, m, S11)
    S7 = rng.sample([i for i in range(m) if i not in (u1, u2)], 6) if rng.random() < 0.7 else rng.sample(range(m), 6)
    c7 = residues(rng, 7, m, S7); c3 = [0] * m; c3[u1] = 1; c3[u2] = 2
    return [crt([c3[i], c25[i], c7[i], c11[i]], [3, 25, 7, 11]) for i in range(m)], 5775
def gen_famred(rng):
    """the family of Theorem 2 reduced modulo 255255/p, p = 17, 13, 11 or 7 (the largest counts by modulus)"""
    B, n = gen_family(rng); p = rng.choice([17, 13, 11, 7]); n2 = n // p
    return [b % n2 for b in B], n2
MODS2 = [15015, 19635, 23205, 36465, 2145, 2805, 3315, 45045, 58905, 69615, 109395, 6435, 8415, 9945]
def gen_tree2(rng):
    n = rng.choice(MODS2)
    return random_tree_multiset(rng, 17, n, heavy_bias=rng.choice([0.4, 0.7, 0.9])), n
def gen_near2(rng):
    """`near` reduced modulo 255255/p half of the time"""
    B, n = gen_near(rng)
    if rng.random() < 0.5: return B, n
    p = rng.choice([17, 13, 11, 7]); return [b % (n // p) for b in B], n // p
def run16r(gen, seed, secs, tag):
    rng = random.Random(seed); t0 = time.time(); k = 0
    while time.time() - t0 < secs:
        B, n = gen(rng); a = An(B, n); k += 1
        check_Nq(a, tag); note((16, "N' (outside sum 0)"), cnt(a.N & ~a.F0))
    print(tag, 'seed', seed, ':', k, 'multisets of sixteen elements on moduli prime to 3, no failure')
    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
if __name__ == '__main__':
    kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    import test17b
    G = {'family': gen_family, 'near': gen_near, 'tree': gen_tree, 'rows': gen_rows, 'g7': gen_g7, 'e11': gen_e11, 'famred': gen_famred,
         'tree2': gen_tree2, 'near2': gen_near2, 'y2': test17b.gen_y2, 'n7': test17b.gen_n7, 'deep2': test17b.gen_deep2}
    if kind in G: run17(G[kind], seed, secs, kind + ' (r)')
    elif kind == 'g7x16': run16r(gen_g7x16, seed, secs, 'g7x16 (r)')
    elif kind == 'c5':
        rng = random.Random(seed); t0 = time.time(); k = 0; hist = {}
        while time.time() - t0 < secs:
            B, n, expected = test17b.gen_c5(rng); r = check17(B, n, 'c5 (r)'); k += 1
            assert r['total'] == expected, ('Corollary 5', r['total'], expected, B, n)
            hist[expected] = hist.get(expected, 0) + 1
        print('c5 (r) seed', seed, ':', k, 'multisets of seventeen elements with (i) to (iv), (vii), (viii), no failure; counts and how often:', sorted(hist.items(), reverse=True))
        for key in sorted(CNT, key=str): print('  how often:', key, CNT[key])
