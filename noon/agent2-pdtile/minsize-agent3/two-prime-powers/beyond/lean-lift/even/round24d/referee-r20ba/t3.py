"""named and built multisets.  usage: t3.py WHAT   (record | kind17 | built | delta2 SEED SECONDS)"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf, build

t0 = time.time()
what = sys.argv[1]


def order_row(B):
    j0 = rf.split_level(B)
    cl = rf.classes5(B, 3 ** j0)
    groups = sorted(cl.values(), key=lambda v: -len(v))
    assert [len(g) for g in groups] == [20, 2, 2], [len(g) for g in groups]
    return [B[k] for k in groups[0]], [B[k] for k in groups[1]], [B[k] for k in groups[2]]


def sizes(X, q):
    return sorted((len(v) for v in rf.classes5(X, q).values()), reverse=True)


if what == 'record':
    n = 467775
    B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
    C, P, Pp = order_row(B)
    r = rf.analyse(C, P, Pp, n, lev5=1)
    print('record on Z_467775:', rf.line(r))
    print('B mod 5', sizes(B, 5), 'mod 7', sizes(B, 7), 'mod 11', sizes(B, 11), 'P', P, 'P\'', Pp)
    assert (r['total'], r['out'], r['T'], r['S'], r['W'], r['Np'], r['XW']) == (3206110, 501954, 335920, 7714, 127392, 30928, 31848)
    assert r['placement'] == 'alpha' and r['NA'] == 7714 and r['overlap'] == 0
    print('ASSERTED: 3206110 bad, 501954 outside sum 0 = 335920 + 7714 + 127392 + 30928, X_W = 31848, |N\'(A)| = 7714; all clauses hold; %.0f s' % (time.time() - t0))

if what == 'kind17':
    n = 1785
    A = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49]
    for tag, r5 in (('P\' inside the class of four that holds 84 and 49 (delta1)', (4, 4)), ('U22 referee\'s own P\' (B not of the list)', (0, 4)),
                    ('P\' = P modulo 5 crossed against 119 changed to uncrossed', None)):
        if r5 is None:
            q = rc.crt([2, 85 % 5, 85 % 119], [3, 5, 119]); qq = rc.crt([2, 49 % 5, 49 % 119], [3, 5, 119])
        else:
            q = rc.crt([2, r5[0], 49], [3, 5, 119]); qq = rc.crt([2, r5[1], 85], [3, 5, 119])
        C, P, Pp = A[:20], A[20:], [q, qq]
        B = C + P + Pp
        s5 = sizes(B, 5)
        r = rf.analyse(C, P, Pp, n, lev5=(1 if s5 == [6, 6, 4, 4, 4] else None))
        print('kind 17, %s: P\' = %s, B mod 5 %s: %s' % (tag, Pp, s5, rf.line(r)))
        X = r['_']
        # S_1 against S_5 by hand: signings of S with eta bad at 5
        S = X['S']
        badA5 = X['sets']['A']['bad'][5]
        s1 = int(badA5[X['sets']['A']['map'](S)].sum())
        s5n = int(X['SMask'][X['badII'][5]].sum()) if 5 in X['badII'] else 0
        print('   signings of S with eta(eps) bad at 5 (S_1): %d ; signings of S bad at 3*5*m (S_5 has at least those at 15): %d ; S_5 = %s' % (s1, s5n, r.get('S5')))
    print('ALL ASSERTIONS HELD; %.0f s' % (time.time() - t0))

if what == 'delta2':
    seed, secs = int(sys.argv[2]), float(sys.argv[3])
    rng = np.random.default_rng(seed)
    best = 0
    cnt = 0
    while time.time() - t0 < secs:
        kind = ['host7', 'host7', 'hostsplit', 'host7x', 'hostli'][cnt % 5]
        with11 = bool(rng.integers(2))
        # slots: C 0..19 ; p1 20, p2 21 ; q 22, q' 23.  classes mod 5: 0: slots 0..3, 20, 22 ; 1: slots 4..7, 21, 23 ; 2: 8..11 ; 3: 12..15 ; 4: 16..19
        lab5 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [0, 1, 0, 1]
        dig = [0, 1, 2, 3] + [0, 1, 2, 3] + [0] * 12 + [4, 4, 4, 4]
        if kind == 'host7x':   # classes of four as two pairs modulo 25
            dig = [0, 1, 2, 3] + [0, 1, 2, 3] + [0, 0, 1, 1] * 3 + [4, 4, 4, 4]
        r5 = [l + 5 * d for l, d in zip(lab5, dig)]
        if kind in ('host7', 'host7x'):
            lab7 = build.spread(rng, [4, 4, 4, 4, 4, 2, 2], (0, 0, 0, 0))
        elif kind == 'hostsplit':
            lab7 = build.spread(rng, [4, 4, 4, 4, 4, 2, 2], (0, 1, 0, 1))
        else:   # hostli: classes of five of A = residues 0..4, each class of four 5, 6, r, r
            lab7 = [None] * 24
            for cl in range(5):
                memA = [s for s in range(22) if lab5[s] == cl]
                if len(memA) == 5:
                    for s, v in zip(memA, rng.permutation(5)):
                        lab7[s] = int(v)
                else:
                    rr = int(rng.integers(7))
                    for s, v in zip(memA, rng.permutation([5, 6, rr, rr])):
                        lab7[s] = int(v)
            lab7[22] = lab7[20]; lab7[23] = lab7[21]
        r3 = [0] * 20 + [1, 1, 2, 2]
        mods = [3, 25, 7]; res = [r3, r5, lab7]
        if with11:
            perm11 = [int(x) for x in rng.permutation(11)]
            res.append([perm11[l] for l in build.spread(rng, [4] + [2] * 10, (0, 0, 0, 0))]); mods.append(11)
        n = int(np.prod(mods))
        B = [rc.crt([x[s] for x in res], mods) for s in range(24)]
        r = rf.analyse(B[:20], B[20:22], B[22:], n, lev5=1)
        assert r['placement'] == 'delta2'
        cnt += 1
        best = max(best, r['S'])
        print('%s 11:%s n=%d | %s | B=%s' % (kind, with11, n, rf.line(r), B), flush=True)
    print('ALL ASSERTIONS HELD on %d multisets of case delta2; largest |S| = %d (bound 2248); %.0f s' % (cnt, best, time.time() - t0))
