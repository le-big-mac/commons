s = open('test_s866.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
# family 's12' (Remark S1): B one full group (12,2,2,2,2) at a level of 5, X the four classes of two, Y and Z in the class of twelve
rep("    else: B = build(m, kX, kY, kZ, mode)\n    n = 3 * m; nB += 1\n",
'''    elif fam == 's12':
        m = rng.choice([35, 35, 175, 5, 25, 385, 245]); m5 = 5 ** v5part(m); rest = m // m5; c12 = rng.randrange(5); oth = [c for c in range(5) if c != c12]
        c5 = [oth[q // 2] for q in range(8)] + [c12] * 12; r3 = [0] * 8 + [1] * 6 + [2] * 6
        kind7 = rng.choice(['c7', 'c7', 'c7near', 'rand', 'one'])
        if kind7 in ('c7', 'c7near'):       # modulo 7: X twice in four classes, Y and Z twice in the three others: the constant signings of both unions are bad at 7
            x7 = [0, 0, 1, 1, 2, 2, 3, 3]; rng.shuffle(x7); r7 = x7 + [4, 4, 5, 5, 6, 6] * 2
            if kind7 == 'c7near':
                for _ in range(rng.choice([1, 2])): r7[rng.randrange(20)] = rng.randrange(7)
        elif kind7 == 'rand': r7 = [rng.randrange(7) for _ in range(20)]
        else: r7 = [0] * 20
        deep = [rng.randrange(max(1, m5 // 5)) for _ in range(20)] if rng.random() < 0.5 else [0] * 20
        if rng.random() < 0.5: deep = [deep[q // 2 * 2] for q in range(20)]
        B = []
        for q in range(20):
            res = [(r3[q], 3), ((c5[q] + 5 * deep[q]) % m5, m5)]
            if rest % 7 == 0: res.append(((r7[q] + 7 * rng.choice([0, 0, 1, 3])) % 49 if rest % 49 == 0 else r7[q], 49 if rest % 49 == 0 else 7))
            if rest % 11 == 0: res.append((rng.choice([0, 0, 0, rng.randrange(11)]), 11))
            b = 0
            for ai, mi in res: M = 3 * m // mi; b += ai * M * pow(M, -1, mi)
            B.append(b % (3 * m))
    else: B = build(m, kX, kY, kZ, mode)
    n = 3 * m; nB += 1
''')
rep("    assert sp <= 468 and sp + Np <= 2524, ('E4b fails', B, n, sp, Np)\n",
'''    assert sp <= 468 and sp + Np <= 2524, ('E4b fails', B, n, sp, Np)
    assert sp <= 452, ('Remark S1 fails: S\\' above 452', B, n, sp)
    if heavy == (12, 2, 2, 2, 2):
        st['(12,2,2,2,2)'] += 1; mx['(12,2,2,2,2): S\\''] = max(mx['(12,2,2,2,2): S\\''], sp); mx['(12,2,2,2,2): S\\' + N\\''] = max(mx['(12,2,2,2,2): S\\' + N\\''], sp + Np)
        assert Np <= 1840, ('T20 Remark R2 fails', B, n, Np); mx['(12,2,2,2,2): N\\''] = max(mx['(12,2,2,2,2): N\\''], Np)
        if iv:
            assert tY == 0 and tZ == 0 and sp == tX, ('Remark S1 fails: T_Y or T_Z not empty', B, n, tY, tZ)
            st['(12,2,2,2,2), both unions large: T_Y and T_Z empty (asserted)'] += 1; st['(12,2,2,2,2), both large: S\\' = 452'] += sp == 452; st['(12,2,2,2,2), both large: S\\' = 450'] += sp == 450
    elif heavy != (4, 4, 4, 4, 4): assert Np <= 2048, ('T20 Remark R1 (i) fails', B, n, Np)
''')
open('test_s866.py', 'w').write(s)
print('edits done')
