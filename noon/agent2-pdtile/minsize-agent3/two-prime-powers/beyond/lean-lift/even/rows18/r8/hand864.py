"""Role R8: targeted multisets for the rare cases of Lemma E864, each put through test864.check18 (every assertion of
test864.py, G1 to G5, H1 to H4, K1 to K4, M1, M2).  Kinds:
 h1  (6,4,4,2,2) with k_X = (0,3,3,1,1): Y u Z = the class of six and one element of each other class; modulo 7 the six
     elements of c_1 in six classes and the four others in the seventh (so that N'(Y u Z) is not empty: ((6,1,1,1,1); 0)
     at 5 with (4,1^6) at 7); the ten dealt to Y and Z at random; X at random or by pairs modulo 7.      on Z_105
 h2  (4,4,4,4,2) with k_Y = 0 at c_5 and one class of four, k_Z = 2 at two classes of four (n_Y = 8, n_Z > 2 possible);
     modulo 7: X u Y in seven pairs, or a structure, or random.                                            on Z_105
 h3  (6,4,4,2,2) with k = ((4,2,2,0,0), (2,2,2,0,0), (0,0,0,2,2)) (the case (C')); second digits modulo 25 so that the
     class of six is (2,1,1,1,1) or (1^5) + 1 or random at level 2; modulo 7 random or a structure.      on Z_75, Z_525
 h5  one of h1 to h4 at random, then every element b replaced by 3b + 1 on the modulus 3n: the same multiset with
     split level 2 (the classes X, Y, Z are then classes modulo 9)
 h6  (6,4,4,2,2) with k_Y = (0,1,3,1,1): X u Z = the class of six and (3,1,1,1) in the others; modulo 7 the six of c_1
     in six classes and the six others in the seventh (so that N'(X u Z) has signings with largest prime 7: n_Y = 6);
     the twelve dealt to X and Z at random; Y at random modulo 7.                                         on Z_105
 h4  the middle case: a structure of level 2 of 5 with a first-tool number in (168, 256] (T18's list in Lemma N18 (d)),
     dealt to X, Y, Z at random or by pairs; modulo 7 random or a structure.                              on Z_75, Z_525
usage: hand864.py KIND SEED SECONDS"""
import sys, random, time
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
sys.argv = ['test864.py', 'none', str(seed), str(secs)]
import test864 as T
import r8lib
rng = random.Random(seed); t0 = time.time()
CL = [0] * 8 + [1] * 6 + [2] * 4
def seven(kindof, pairs_of=None):
    if kindof == 'rand': return [rng.randrange(7) for _ in range(18)]
    return T.res7('struct')
MID = [((4, 4, 4, 2, 2), (2,)), ((6, 4, 2, 2, 2), (2,)), ((8, 2, 2, 2, 2), (2,)), ((4, 4, 2, 2, 2), (4,)), ((4, 4, 2, 2, 2), (2, 2)), ((6, 2, 2, 2, 2), (4,)),
       ((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((7, 3, 1, 1, 1), (1, 1, 1, 1, 1)), ((5, 5, 1, 1, 1), (1, 1, 1, 1, 1)), ((7, 1, 1, 1, 1), (3, 1, 1, 1, 1)),
       ((5, 1, 1, 1, 1), (5, 1, 1, 1, 1)), ((5, 3, 3, 1, 1), (1, 1, 1, 1, 1)), ((5, 3, 1, 1, 1), (3, 1, 1, 1, 1)), ((3, 3, 1, 1, 1), (5, 1, 1, 1, 1))]
while time.time() - t0 < secs:
    base = kind if kind != 'h5' else rng.choice(['h1', 'h2', 'h3', 'h4'])
    if base == 'h1':
        # positions: X = 0..7, Y = 8..13, Z = 14..17
        ten = [(0, r) for r in range(6)] + [(t, 6) for t in (1, 2, 3, 4)]       # (class of 5, residue modulo 7)
        if rng.random() < 0.7: rng.shuffle(ten)
        x5 = [1, 1, 1, 2, 2, 2, 3, 4]; u = rng.random()
        x7 = [rng.randrange(7) for _ in range(8)] if u < 0.4 else ([rng.choice([0, 6]) for _ in range(8)] if u < 0.6 else [r for r in rng.sample(range(7), 4) for _ in range(2)])
        rng.shuffle(x7)
        els = list(zip(x5, x7)) + ten
        B = [r8lib.crt([c, a, b], [3, 5, 7]) for c, (a, b) in zip(CL, els)]; n = 105
    elif base == 'h6':
        twelve = [(0, r) for r in range(6)] + [(1, 6), (1, 6), (1, 6), (2, 6), (3, 6), (4, 6)]
        if rng.random() < 0.8: rng.shuffle(twelve)
        y5 = [1, 2, 2, 2, 3, 4]; u = rng.random()
        y7 = [rng.randrange(7) for _ in range(6)] if u < 0.5 else ([rng.choice([0, 6]) for _ in range(6)] if u < 0.7 else [r for r in rng.sample(range(7), 3) for _ in range(2)])
        els = twelve[:8] + list(zip(y5, y7)) + twelve[8:]
        B = [r8lib.crt([c, a, b], [3, 5, 7]) for c, (a, b) in zip(CL, els)]; n = 105
    elif base == 'h2':
        perm = list(range(4)); rng.shuffle(perm); p = perm[0]
        if rng.random() < 0.5: a, b = perm[0], perm[1]
        else: a, b = perm[1], perm[2]
        kY = [0 if t == p else 2 for t in range(4)] + [0]; kZ = [2 if t in (a, b) else 0 for t in range(4)] + [0]
        kX = [(4, 4, 4, 4, 2)[t] - kY[t] - kZ[t] for t in range(5)]
        d5 = [t for t in range(5) for _ in range(kX[t])] + [t for t in range(5) for _ in range(kY[t])] + [t for t in range(5) for _ in range(kZ[t])]
        u = rng.random()
        if u < 0.5:
            r = [t for t in range(7) for _ in range(2)]
            if rng.random() < 0.5: rng.shuffle(r)
            else:
                pr = [r[i:i + 2] for i in range(0, 14, 2)]; rng.shuffle(pr); r = [x for q in pr for x in q]
            v = rng.random()
            d7 = r + ([rng.randrange(7) for _ in range(4)] if v < 0.5 else [x for x in rng.sample(range(7), 2) for _ in range(2)])
        elif u < 0.8: d7 = T.res7('struct')
        else: d7 = [rng.randrange(7) for _ in range(18)]
        B = [r8lib.crt([c, x, y], [3, 5, 7]) for c, x, y in zip(CL, d5, d7)]; n = 105
    elif base == 'h3':
        kX, kY, kZ = (4, 2, 2, 0, 0), (2, 2, 2, 0, 0), (0, 0, 0, 2, 2)
        d5 = [t for k in (kX, kY, kZ) for t in range(5) for _ in range(k[t])]
        u = rng.random(); six = [k for k in range(18) if d5[k] == 0]
        d2 = [rng.randrange(5) if u < 0.3 else 0 for _ in range(18)]
        if u >= 0.3:
            sec = [0, 1, 2, 3, 4, rng.choice([0, 0, 1])] if u < 0.8 else [0, 0, 1, 1, 2, 2]
            rng.shuffle(sec)
            for k, x in zip(six, sec): d2[k] = x
            if rng.random() < 0.5:
                for k in range(18):
                    if d5[k] != 0: d2[k] = rng.randrange(5)
        withseven = rng.random() < 0.6
        d7 = T.res7(rng.choice(['struct', 'rand', 'pairsXY'])) if withseven else None
        if withseven: B = [r8lib.crt([c, x + 5 * y, z], [3, 25, 7]) for c, x, y, z in zip(CL, d5, d2, d7)]; n = 525
        else: B = [r8lib.crt([c, x + 5 * y], [3, 25]) for c, x, y in zip(CL, d5, d2)]; n = 75
    elif base == 'h4':
        g1, g2 = rng.choice(MID)
        first = [0] * sum(g1) + [1] * sum(g2); second = [t for t in range(5) for _ in range(g1[t])]
        if len(g2) == 5: second += [t for t in range(5) for _ in range(g2[t])]
        elif len(g2) == 2: second += [0, 0, 1, 1]
        else: second += [rng.randrange(5)] * g2[0]
        idx = list(range(18))
        if rng.random() < 0.5 and all(x % 2 == 0 for x in g1 + g2):
            pr = [idx[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pr); idx = [x for q in pr for x in q]
        else: rng.shuffle(idx)
        withseven = rng.random() < 0.6
        d7 = T.res7(rng.choice(['struct', 'rand'])) if withseven else None
        if withseven: B = [r8lib.crt([c, first[idx[k]] + 5 * second[idx[k]], d7[k]], [3, 25, 7]) for k, c in enumerate(CL)]; n = 525
        else: B = [r8lib.crt([c, first[idx[k]] + 5 * second[idx[k]]], [3, 25]) for k, c in enumerate(CL)]; n = 75
    if kind == 'h5': B = [(3 * b + 1) % (3 * n) for b in B]; n = 3 * n      # the same multiset one level of 3 deeper: split level 2
    out = T.check18(B, n, 'built by hand864.py, kind %s' % kind, do14=(kind != 'h5'))
    if kind == 'h5': assert out['j0'] == 2; T.stat['eighteen with split level 2'] += 1
    v = (out['S'] + out['N'], out['S'], out['N'])
    if v[1] >= T.mx['hand: largest S\'']: T.mx['hand: largest S\''] = v[1]; bestS = (v, n, sorted(B))
T.summary('hand864.py, kind %s, seed %d' % (kind, seed))
print('   a multiset with the largest |S\'| met: (|S\'| + |N\'|, |S\'|, |N\'|) = %s on Z_%d %s' % bestS)
