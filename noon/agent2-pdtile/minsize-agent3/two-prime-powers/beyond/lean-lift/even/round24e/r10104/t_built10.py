"""R10104: built pairs of classes of ten for Lemma A1010, each analysed exactly (a1010.analyse: every assertion of
t_pairs10.py), and small walks from the two best of them (the residues modulo 5 and 7 move, the 3-trees stay): a walk
keeps a move if |Pi| does not fall.  A WALK FROM ONE START BOUNDS NOTHING.
EXPECTED, written before the runs: b1 10868 = 38*252 + 38*32 + 2*38; b2 10792; b4 9576; b10 10916 = 30*252 + 8*32 +
30*80 + 8*80 + 2*30 (the structure of a pair of the random run tp-forced5-11.out with 10856, its second class given
the pairs in five classes modulo 5); b11 10856; b12 10856 + 2 * (the largest number of signings of the first class that
are bad at 3*5 and not at 5, by t_np.best; by hand 40, at the residues (a, b, b, b, b, b), (a, b), (a, b)) = 10936.
usage: t_built10.py [seed seconds]"""
import sys, random, time
import r10lib as L
import a1010 as A

T622 = [0, 0, 3, 3, 6, 6, 1, 1, 2, 2]            # (6,2,2) at level 1, the class of six (2,2,2) at level 2
PAIRS5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]          # the five pairs in five classes modulo 5
U3 = [0, 0, 81, 81, 162, 162, 1, 1, 2, 2]        # (6,2,2) at level 1, the class of six (2,2,2) at level 5
V3 = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6]            # (6,2,2) at level 2, the class of six (2,2,2) at level 3


def mk(t3, r5, mods):
    return [L.crt([a, b], mods) for a, b in zip(t3, r5)]


def show(name, n, X, Y, expected=None):
    case, P, bound, info = A.analyse(n, X, Y)
    print('%s: Z_%d, X = %s, Y = %s: |Pi| = %d%s (type A %d, B %d, C %d, the class that splits first written first); case %s, its number %d; |O*| = %d, %d; |N\'| = %d, %d' % (
        name, n, X, Y, P, '' if expected is None else ' (EXPECTED %d: %s)' % (expected, 'MET' if P == expected else 'NOT MET'),
        info['tA'], info['tB'], info['tC'], case, bound, info['oU'], info['oV'], info['nU'], info['nV']), flush=True)
    return P


if __name__ == '__main__':
    n = 405; mods = [81, 5]
    X0 = mk(T622, [0] * 10, mods)
    Y9 = [(9 * t) % 81 for t in T622]                 # the same tree two levels down: j_Y = 3, its class of six parts at level 4
    P = show('b1 (6,2,2) at levels 1, 2 with all residues 0 modulo 5; (6,2,2) at levels 3, 4 with the pairs in five classes modulo 5', n, X0, mk(Y9, PAIRS5, mods), 10868)
    assert P == 38 * 252 + 38 * 32 + 2 * 38 == 10868
    P = show('b2 as b1, both with all residues 0 modulo 5', n, X0, mk(Y9, [0] * 10, mods), 10792)
    assert P == 38 * 252 + 38 * 32 == 10792
    P = show('b3 as b1, both with the pairs in five classes modulo 5', n, mk(T622, PAIRS5, mods), mk(Y9, PAIRS5, mods))
    P = show('b4 as b1 with ten equal elements for the second class', n, X0, [7] * 10, 9576)
    assert P == 38 * 252
    Y3 = [(3 * t) % 81 for t in T622]                 # j_Y = 2 = v_6 of X: sub-case (iii)
    P = show('b5 (6,2,2) at levels 1, 2 and (6,2,2) at levels 2, 3 (sub-case (iii)), residues 0 modulo 5 and pairs in five classes', n, X0, mk(Y3, PAIRS5, mods))
    Y27 = [(27 * t) % 81 for t in [0, 0, 1, 1, 2, 2, 0, 0, 0, 0]]
    P = show('b6 (6,2,2) at levels 1, 2 and a class that splits at level 4 as (6,2,2) with six equal elements', n, X0, mk(Y27, PAIRS5, mods))
    X73 = [0, 0, 0, 0, 0, 9, 18, 1, 10, 19]           # (7,3) at level 1; at level 3 the seven part as (5,1,1) and the three as (1,1,1)
    P = show('b7 (7,3) first, ten equal elements second', n, mk(X73, [0] * 10, mods), [5] * 10)
    P = show('b8 (7,3) first (its classes part at level 3), (6,2,2) at levels 3, 4 second', n, mk(X73, [0] * 10, mods), mk(Y9, PAIRS5, mods))
    X442 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2]
    P = show('b9 (4,4,2) first, (6,2,2) at levels 3, 4 second', n, mk(X442, [0] * 10, mods), mk(Y9, PAIRS5, mods))
    n = 1215; mods = [243, 5]
    P = show('b10 (6,2,2) at levels 1, 5 with all residues 0 modulo 5; (6,2,2) at levels 2, 3 with the pairs in five classes modulo 5 (sub-case (iii))', n, mk(U3, [0] * 10, mods), mk(V3, PAIRS5, mods), 10916)
    P = show('b11 as b10, both with all residues 0 modulo 5', n, mk(U3, [0] * 10, mods), mk(V3, [0] * 10, mods), 10856)
    # b12: as b10, the residues modulo 5 of the first class chosen so that as many of its signings as possible are bad at
    # 3*5 and not at 5 (t_np.best: exhaustive over the residues of the three classes); EXPECTED 10856 + 2 * that number
    import t_np
    top, const, cnt = t_np.best((6, 2, 2)); R12 = [x for part in top[1] for x in part]
    assert const == 30
    P = show('b12 as b10 with the residues %s modulo 5 for the first class (its class of six first), which has %d signings bad at 15 and not at 5 (30 with equal residues)' % (R12, top[0]), n, mk(U3, R12, mods), mk(V3, PAIRS5, mods), 10856 + 2 * top[0])
    if len(sys.argv) > 2:
        seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
        Z10 = [0] * 10
        confs = [('b1', T622, Y9, 81, [5], Z10), ('b1', T622, Y9, 81, [5, 7], Z10), ('b10', U3, V3, 243, [5], Z10), ('b12', U3, V3, 243, [5], R12)]
        for name, tx, ty, p3, qs, rx0 in confs:
            mods = [p3] + qs; n = p3
            for q in qs: n *= q
            rx = [list(rx0) if qq == 5 else [0] * 10 for qq in qs]; ry = [list(PAIRS5) if qq == 5 else [0] * 10 for qq in qs]
            def build():
                return ([L.crt([tx[i]] + [r[i] for r in rx], mods) for i in range(10)],
                        [L.crt([ty[i]] + [r[i] for r in ry], mods) for i in range(10)])
            X, Y = build(); best = A.analyse(n, X, Y)[1]; start = best; steps = 0; top = best; t1 = time.time()
            while time.time() - t1 < secs / len(confs):
                which = rng.randrange(len(qs)); r = (rx, ry)[rng.randrange(2)][which]; old = list(r)
                kind = rng.random()
                if kind < 0.4: r[rng.randrange(10)] = rng.randrange(qs[which])
                elif kind < 0.8:
                    i = 2 * rng.randrange(5); c = rng.randrange(qs[which]); r[i] = c; r[i + 1] = c
                else:
                    i, k = rng.sample(range(10), 2); r[i], r[k] = r[k], r[i]
                X, Y = build(); P = A.analyse(n, X, Y)[1]; steps += 1
                if P >= best: best = P
                else: r[:] = old
                top = max(top, P)
            X, Y = build()
            print('walk from the 3-trees of %s on Z_%d, seed %d: %d pairs analysed exactly (every assertion of a1010.analyse held); start %d, end %d, largest met %d; the end: X = %s, Y = %s' % (name, n, seed, steps + 1, start, best, top, X, Y), flush=True)
