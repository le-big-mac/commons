# generator for two full groups at one level of 7 (modulus 49), aimed at counts other than 0
def gen_two7b(rnd, crt):
    idx = list(range(17))
    perm = idx[:]
    rnd.shuffle(perm)
    cfg = rnd.choice(['1+4', '1+4', '1+1+3', '1+3+1', '1+2+2', '2+3', 'rand'])
    if cfg == '1+4':
        g = [[1] * 7, [4] + [1] * 6]; rest = 0
    elif cfg == '1+1+3':
        g = [[1] * 7, [1] * 7]; rest = 3
    elif cfg == '1+3+1':
        g = [[1] * 7, [3] + [1] * 6]; rest = 1
    elif cfg == '1+2+2':
        g = [[1] * 7, [2] + [1] * 6]; rest = 2
    elif cfg == '2+3':
        g = [[2] + [1] * 6, [3] + [1] * 6]; rest = 0
    else:
        s1 = rnd.choice([7, 8, 9, 10]); s2 = rnd.choice([x for x in (7, 8, 9, 10) if s1 + x <= 17])
        def split(s):
            sz = [1] * 7
            for _ in range(s - 7):
                sz[0 if rnd.random() < 0.7 else rnd.randrange(7)] += 1
            return sz
        g = [split(s1), split(s2)]; rest = 17 - s1 - s2
    K = rnd.choice([1, 2])
    q = 5 ** K
    low = 5 ** (K - 1)
    base = rnd.randrange(low)
    dg = list(range(5)); rnd.shuffle(dg)
    val5 = [base + d * low for d in dg]
    r7, r5 = {}, {}
    cls7 = rnd.sample(range(7), 3)
    pos = 0
    for sizes, c in zip(g, cls7):
        digs = list(range(7)); rnd.shuffle(digs)
        for d, s in zip(digs, sizes):
            els = perm[pos:pos + s]; pos += s
            for j, e in enumerate(els):
                r7[e] = c + 7 * d
                if s == 1:
                    r5[e] = val5[0] if rnd.random() < 0.93 else rnd.randrange(q)
                else:
                    r5[e] = val5[1 + j % 4] if rnd.random() < 0.93 else rnd.randrange(q)
    for e in perm[pos:]:
        r7[e] = cls7[2] + 7 * (0 if rnd.random() < 0.8 else rnd.randrange(7))
        r5[e] = val5[0] if rnd.random() < 0.8 else rnd.randrange(q)
    return crt([(q, [r5[e] for e in idx]), (49, [r7[e] for e in idx])], 17)
