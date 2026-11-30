# Referee: multisets outside the setting M built to press the case bounds on the squarefree modulus
# 3*5*7*11*13*17*19 (or without 17, 19): single structures wherever the case allows, one structure spoiled.
# usage: rc_press.py SEED SECONDS
import sys, time, random
import rc_test as R
import rc_count as C

M = 21


def res_from(p, classes, rng):
    digs = rng.sample(range(p), len(classes))
    res = {}
    for c, dg in zip(classes, digs):
        for i in c:
            res[i] = dg
    assert len(res) == M, (p, classes)
    return res


def make(rng):
    kind = rng.choice(['case3', 'case3', 'case3', 'case2', 'split'])
    fac = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1}
    if rng.random() < 0.6:
        fac[17] = 1
        fac[19] = 1
    allx = list(range(M))
    S3, S5 = [0, 1], [2, 3, 4, 5]
    rest = [i for i in allx if i > 5]
    rng.shuffle(rest)
    resd = {}
    if kind == 'split':
        sp = rng.choice([(15, 3, 3), (15, 3, 3), (17, 3, 1), (13, 5, 3), (11, 7, 3), (9, 9, 3)])
        perm = allx[:]
        rng.shuffle(perm)
        cl, pos = [], 0
        for s in sp:
            cl.append(perm[pos:pos + s])
            pos += s
        resd[3] = res_from(3, cl, rng)
    else:
        resd[3] = res_from(3, [[i for i in allx if i not in S3], [0], [1]], rng)
    if kind == 'case2':
        v = rng.choice([(15, 3), (15, 3), (13, 5), (16, 2)])
        small = rest[:v[1]] if rng.random() < 0.7 else rng.sample(allx[5:], v[1])
        sing = [2, 3, 4]
        small = [i for i in small if i not in sing]
        big = [i for i in allx if i not in sing and i not in small]
        resd[5] = res_from(5, [big, small] + [[i] for i in sing], rng)
    else:
        resd[5] = res_from(5, [[i for i in allx if i not in S5]] + [[i] for i in S5], rng)
    if kind == 'case3':
        v = rng.choice([(13, 3, 1, 1, 1, 1, 1), (13, 3, 1, 1, 1, 1, 1), (13, 3, 1, 1, 1, 1, 1), (11, 5, 1, 1, 1, 1, 1),
                        (9, 7, 1, 1, 1, 1, 1), (11, 3, 3, 1, 1, 1, 1), (14, 2, 1, 1, 1, 1, 1), (12, 4, 1, 1, 1, 1, 1)])
        pool = rest[:] if rng.random() < 0.7 else rng.sample(allx, M)
        pool = pool + [i for i in allx if i not in pool]
        cl, pos = [], 0
        for s in v[::-1]:
            cl.append(pool[pos:pos + s])
            pos += s
        resd[7] = res_from(7, cl, rng)
    else:
        s7 = rest[:6] if rng.random() < 0.7 else rng.sample(allx, 6)
        resd[7] = res_from(7, [[i for i in allx if i not in s7]] + [[i] for i in s7], rng)
    # 11: class of eleven with S3, S5; 13: class of nine with S3, S5 and three others outside the class of eleven
    others = [i for i in allx if i > 5]
    rng.shuffle(others)
    T11 = S3 + S5 + others[:5]
    if rng.random() < 0.15:
        T11 = rng.sample(allx, 11)
    resd[11] = res_from(11, [T11] + [[i] for i in allx if i not in T11], rng)
    out11 = [i for i in others if i not in T11]
    rng.shuffle(out11)
    T13 = S3 + S5 + (out11[:3] if rng.random() < 0.8 else others[:3])
    T13 = list(dict.fromkeys(T13))
    while len(T13) < 9:
        x = rng.choice(allx)
        if x not in T13:
            T13.append(x)
    resd[13] = res_from(13, [T13] + [[i] for i in allx if i not in T13], rng)
    if 17 in fac:
        T17 = rng.sample(allx, 5)
        resd[17] = res_from(17, [T17] + [[i] for i in allx if i not in T17], rng)
        cand = [i for i in allx if i not in T11 or i < 6]
        T19 = rng.sample(cand, 3) if rng.random() < 0.8 else rng.sample(allx, 3)
        resd[19] = res_from(19, [T19] + [[i] for i in allx if i not in T19], rng)
    return R.crt(resd, fac), fac, kind


if __name__ == "__main__":
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    done = {}
    best = {}
    while time.time() - t0 < secs:
        B, fac, kind = make(rng)
        c = R.check(B, fac, 'press-' + kind)
        done[kind] = done.get(kind, 0) + 1
        if kind not in best or c > best[kind][0]:
            best[kind] = (c, B, C.dval(fac))
    print("seed", seed, "; seconds %.0f" % (time.time() - t0), "; multisets by kind:", sorted(done.items()), "; total", sum(done.values()))
    print("failures:", len(R.FAILS))
    for k in sorted(best):
        print("  best", k, ":", best[k])
    for kk in sorted(R.STAT, key=str):
        if not kk.startswith('split ') and not kk.startswith('|III|'):
            print("  ", kk, ":", R.STAT[kk])
