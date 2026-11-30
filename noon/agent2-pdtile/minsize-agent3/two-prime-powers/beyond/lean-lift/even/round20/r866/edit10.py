s = open('test_s866.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]; s = s.replace(old, new)
rep("import lib20, fast20, caseiv, pieces\n", "import lib20, fast20, caseiv, pieces, list2\n")
# family 'one': X u Z large (4,4,2,2,2), Y u Z an order of (4,2,2,2,2), X u Y not large
rep("TRI = caseiv.all_triples(); HEAVY = list(caseiv.HEAVY)\n", '''TRI = caseiv.all_triples(); HEAVY = list(caseiv.HEAVY)
ONE = []
if fam == 'one':
    import itertools
    P4 = sorted(set(itertools.permutations((4, 2, 2, 2, 2)))); LARGE = set(caseiv.P)
    for pi in caseiv.P:
        for kZ in caseiv.vecs(6, pi):
            kX = tuple(a - b for a, b in zip(pi, kZ))
            for pj in P4:
                kY = tuple(a - b for a, b in zip(pj, kZ))
                if min(kY) >= 0 and tuple(a + b for a, b in zip(kX, kY)) not in LARGE: ONE.append((kX, kY, kZ))
''')
rep("    if fam == 'iv': kX, kY, kZ = rng.choice(TRI)\n", "    if fam == 'iv': kX, kY, kZ = rng.choice(TRI)\n    elif fam == 'one': kX, kY, kZ = rng.choice(ONE)\n")
rep("        bound = caseiv.TXbound(vx, vy, vz); assert tX <= bound, ('case (IV): TX above its bound', B, n, tX, bound)\n",
'''        bound = caseiv.TXbound(vx, vy, vz); assert tX <= bound, ('case (IV): TX above its bound', B, n, tX, bound)
        ff = caseiv.FF(vx, vy, vz); assert tX <= ff + 2, ('E2b fails: TX above FF + 2', B, n, tX, ff)
        b2 = ff + 2 + min(4 * nXY, 8 * list2.part(vx, vy)) + min(4 * nXZ, 8 * list2.part(vx, vz))
        assert tY <= 8 * list2.part(vx, vy) and tZ <= 8 * list2.part(vx, vz) and sp <= b2, ('E2b fails: the count by a part', B, n)
        st['case (IV): TX = FF + 2'] += tX == ff + 2; st['case (IV): TX = FF'] += tX == ff; st['case (IV): TX above FF'] += tX > ff
''')
rep("        assert sp <= 576, ('S\\' above 576 outside case (IV)', B, n, sp)\n",
'''        assert sp <= 576, ('S\\' above 576 outside case (IV)', B, n, sp)
        if (info['XY'][1] > 20) != (info['XZ'][1] > 20):
            assert sp <= 448, ('E1b fails: S\\' above 448 with exactly one large union', B, n, sp)
            st['exactly one large'] += 1; mx['exactly one large: S\\''] = max(mx['exactly one large: S\\''], sp)
            if sp == mx['exactly one large: S\\'']: best1 = (sp, r['Np'], n, sorted(B))
''')
rep("    assert sp + Np <= 2652, ('the trade fails', B, n, sp, Np)\n",
'''    assert sp + Np <= 2652, ('the trade fails', B, n, sp, Np)
    assert sp <= 468 and sp + Np <= 2524, ('E4b fails', B, n, sp, Np)
    if heavy == (4, 4, 4, 4, 4):
        i5 = next(i for i in range(1, 9) if len(set(b % 5 ** i for b in B)) > 1); res5 = sorted(set(b % 5 ** i5 for b in B))
        wx, wy, wz = [tuple(sum(1 for b in K if b % 5 ** i5 == c) for c in res5) for K in (X, Y, Z)]
        b66 = caseiv.FF(wx, wy, wz) + 2 + caseiv.FF(wy, wx, wz) + caseiv.FF(wz, wx, wy)
        assert sp <= b66 <= 66, ('E3b fails', B, n, sp, b66)
        st['(4,4,4,4,4)'] += 1; st['(4,4,4,4,4): S\\' = 66'] += sp == 66; mx['(4,4,4,4,4): S\\''] = max(mx['(4,4,4,4,4): S\\''], sp)
        st['(4,4,4,4,4): S\\' equal to FF_X + 2 + FF_Y + FF_Z'] += sp == b66
''')
rep("st = Counter(); t0 = time.time(); mx = Counter(); nB = 0\n", "st = Counter(); t0 = time.time(); mx = Counter(); nB = 0; best1 = None\n")
rep("print('   a multiset with the largest S\\' + N\\': S\\' %d, N\\' %d on Z_%d: %s' % bestB)\n",
    "print('   a multiset with the largest S\\' + N\\': S\\' %d, N\\' %d on Z_%d: %s' % bestB)\nif best1: print('   exactly one large, a multiset with the largest S\\': S\\' %d, N\\' %d on Z_%d: %s' % best1)\n")
open('test_s866.py', 'w').write(s)
print('edits done')
