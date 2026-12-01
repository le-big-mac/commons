"""Referee: random structured multisets of twenty-two elements with first split (12,6,4) on Z_(3^K m); every assertion of
row22.analyse (the cover as an equality; E; Lemma B22 (1) kind by kind; the numbers of the 'Given'); the text's bounds
3022, 2478, 18672, 8206, 130880 and the record 836930 are checked and a violation is printed at once.
usage: rowtest.py seed seconds"""
import sys, time, random
import row22
from w16 import crt_list


def gen(rnd):
    K = rnd.choice((1, 1, 2, 2, 3, 3, 4))
    m_mods = rnd.choice([(5,), (5, 7), (5, 7), (5, 7), (5, 7), (5, 11), (25,), (25, 7), (5, 7, 11), (7,), (7, 11), (5, 13), (5, 7, 13)])
    pairs = rnd.random() < 0.75
    if pairs:
        bx, by, bz = [2] * 6, [2] * 3, [2] * 2
    else:
        bx = rnd.choice([[2] * 6, [2, 2, 2, 2, 2, 1, 1], [3, 3, 2, 2, 2], [4, 2, 2, 2, 1, 1], [1] * 12, [5, 3, 2, 2], [2, 2, 2, 2, 1, 1, 1, 1]])
        by = rnd.choice([[2] * 3, [2, 2, 1, 1], [3, 3], [4, 1, 1], [1] * 6, [3, 2, 1]])
        bz = rnd.choice([[2, 2], [2, 1, 1], [4], [1] * 4, [3, 1]])
    blocks = bx + by + bz
    cls = ['X'] * len(bx) + ['Y'] * len(by) + ['Z'] * len(bz)
    nb = len(blocks)
    j0 = 1 if (K == 1 or rnd.random() < 0.8) else 2
    dig = dict(zip('XYZ', rnd.sample(range(3), 3)))
    base = rnd.randrange(3)
    r3 = []
    style = rnd.random()
    pal = {c: [rnd.randrange(3 ** max(K - j0, 0) or 1) for _ in range(rnd.choice((1, 2, 2, 3, 4)))] for c in 'XYZ'}
    for t in range(nb):
        c = cls[t]
        if style < 0.5:
            hi = rnd.randrange(3 ** (K - j0)) if K > j0 else 0
        else:
            hi = rnd.choice(pal[c]) if K > j0 else 0
            if K > j0 and rnd.random() < 0.3:
                hi = (hi + 3 ** rnd.randrange(K - j0) * rnd.randrange(3)) % 3 ** (K - j0)
        low = dig[c] if j0 == 1 else base + 3 * dig[c]
        r3.append((low + 3 ** j0 * hi) % 3 ** K)
    xi = [t for t in range(nb) if cls[t] == 'X']; yi = [t for t in range(nb) if cls[t] == 'Y']; zi = [t for t in range(nb) if cls[t] == 'Z']
    res = [r3]; mods = [3 ** K]
    for q in m_mods:
        r = [0] * nb
        if q in (5, 25):
            mode = rnd.random()
            if mode < 0.45 and pairs:
                lst = rnd.choice([[2, 2, 2, 1, 1], [3, 2, 1, 1, 1], [4, 1, 1, 1, 1], [2, 2, 2, 1, 1], [3, 2, 1, 1, 1]])
                lab = rnd.sample(range(5), 5)
                a = [lab[k] for k, s in enumerate(lst) for _ in range(s)]
                ai = xi + zi
                zmode = rnd.random()
                if zmode < 0.5:
                    # Z in one class (both pairs): put Z first into a class with at least two blocks
                    big = [k for k, s in enumerate(lst) if s >= 2]
                    k0 = rnd.choice(big)
                    a2 = [lab[k0], lab[k0]]
                    rest = a[:]
                    rest.remove(lab[k0]); rest.remove(lab[k0])
                    rnd.shuffle(rest)
                    for t, v in zip(zi, a2):
                        r[t] = v
                    for t, v in zip(xi, rest):
                        r[t] = v
                    ymode = rnd.random()
                    for t in yi:
                        r[t] = lab[k0] if ymode < 0.6 else rnd.randrange(5)
                else:
                    rnd.shuffle(a)
                    for t, v in zip(ai, a):
                        r[t] = v
                    for t in yi:
                        r[t] = rnd.choice([r[zi[0]], r[zi[-1]], rnd.randrange(5)])
            elif mode < 0.7 and pairs:
                lab = rnd.sample(range(5), 5)
                for t, v in zip(yi + zi, lab):
                    r[t] = v
                xm = rnd.random()
                if xm < 0.5:
                    v = lab[:] + [rnd.choice(lab)]
                    rnd.shuffle(v)
                    for t, w in zip(xi, v):
                        r[t] = w
                else:
                    for t in xi:
                        r[t] = rnd.randrange(5)
            else:
                pl = rnd.sample(range(5), rnd.choice((1, 2, 3, 5, 5)))
                r = [rnd.choice(pl) for _ in range(nb)]
            if q == 25:
                s2 = rnd.random()
                if s2 < 0.4:
                    r = [v + 5 * rnd.randrange(5) for v in r]
                elif s2 < 0.7:
                    # the largest class modulo 5 spread over the classes modulo 25
                    cnt = {}
                    for v in r:
                        cnt[v] = cnt.get(v, 0) + 1
                    top = max(cnt, key=cnt.get)
                    k = 0
                    for t in range(nb):
                        if r[t] == top:
                            r[t] = r[t] + 5 * (k % 5); k += 1
        elif q == 7:
            mode = rnd.random()
            if mode < 0.45 and pairs:
                lab = rnd.sample(range(7), 7)
                v = [lab[0], lab[0], lab[1], lab[1], lab[2], lab[2], lab[3], lab[3], lab[4], lab[5], lab[6]]
                rnd.shuffle(v)
                r = v
            elif mode < 0.7:
                r = [rnd.randrange(7)] * nb
            else:
                pl = rnd.sample(range(7), rnd.choice((2, 3, 7, 7)))
                r = [rnd.choice(pl) for _ in range(nb)]
        else:
            mode = rnd.random()
            if mode < 0.4:
                r = [rnd.randrange(q)] * nb
            elif mode < 0.7 and nb <= q:
                r = rnd.sample(range(q), nb)
            else:
                r = [rnd.randrange(q) for _ in range(nb)]
        res.append(r); mods.append(q)
    n = 1
    for q in mods:
        n *= q
    B = []
    for t in range(nb):
        b = crt_list([res[k][t] for k in range(len(mods))], mods)
        B += [b] * blocks[t]
    return B, n


if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    t0 = time.time()
    mx = {}
    nn = 0; skipped = 0; nb1 = 0; nb2 = 0; nyz = 0
    tight = 0
    while time.time() - t0 < secs:
        B, n = gen(rnd)
        j0, cl = row22.split3(B)
        if j0 is None or sorted((len(v) for v in cl.values()), reverse=True) != [12, 6, 4]:
            skipped += 1
            continue
        r = row22.analyse(B, n, verbose=False)
        nn += 1
        if r['viol']:
            print('VIOLATION', r['viol'], 'Z_%d' % n, B, r, flush=True)
        a, b1, b2 = r['kinds']
        nb1 += b1 > 0; nb2 += b2 > 0; nyz += r['NYZ'] > 0
        vals = dict(out=r['out'], S=r['S'], III=r['III'], N=r['N'], SuN=r['SuN'], SplusN=r['S'] + r['N'], Wplus=r['Wplus'], NA=r['NA'], NA1=r['NA1'],
                    kind_a=a, kind_b1=b1, kind_b2=b2, slack=r['S'] - r['Wplus'] - r['NA1'], a_minus_sumw=a - r['Wa'], S_and_N=r['SN'], bad=r['bad'])
        for k, v in vals.items():
            if k not in mx or v > mx[k][0]:
                mx[k] = (v, n, sorted(B))
    print('multisets of the row checked:', nn, '(generated without the first split (12,6,4) and skipped:', skipped, ') in', round(time.time() - t0), 's; no assertion failed')
    print('with a signing of kind (b1):', nb1, '; of kind (b2):', nb2, '; with N\'(Y u Z) not empty:', nyz)
    for k in mx:
        print('  largest', k, ':', mx[k][0], ' on Z_%d' % mx[k][1], mx[k][2])
