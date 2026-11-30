s = open('test_x14.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]; s = s.replace(old, new)
rep("            st['the count 16: subsets of eight tried'] += 1; mx16[n5] = max(mx16.get(n5, 0), mult)\n",
'''            st['the count 16: subsets of eight tried'] += 1; mx16[n5] = max(mx16.get(n5, 0), mult)
            if n5 == 30:      # the second referee's E1: the counts by a part, by the number w of elements of the six others in the class of six
                c6 = max(byc.values(), key=len); Yi = [q for q in range(14) if q not in X]; w = len(set(Yi) & set(c6))
                multY = int(np.unique(R[:, Yi], axis=0, return_counts=True)[1].max()); MW = [1, 1, 2, 3, 6, 10, 15]
                assert mult <= MW[w] + 1 and multY <= (MW[6 - w] + 1 if w <= 5 else 1), ('the count by a part fails', A, m, X)
                st['the counts by a part for (6,2,2,2,2) (asserted)'] += 1; mxw[w] = (max(mxw.get(w, (0, 0))[0], mult), max(mxw.get(w, (0, 0))[1], multY))
''')
rep("mx16 = {}; st = Counter()", "mx16 = {}; mxw = {}; st = Counter()")
rep("        assert len(g) == 1 and sorted(list(g.values())[0].values()) in ([2, 2, 2, 4, 4], [2, 2, 2, 2, 6]), ('more than 20 without one group', A, m); st['|N_5| > 20'] += 1\n",
'''        assert len(g) == 1 and sorted(list(g.values())[0].values()) in ([2, 2, 2, 4, 4], [2, 2, 2, 2, 6]), ('more than 20 without one group', A, m); st['|N_5| > 20'] += 1
        for d, sd in bs.items():      # the second referee's Claims K and K' for a large A
            if d == 1: continue
            if d % 5 ** i1 == 0: assert not np.any(sd & const), ('Claim K fails', A, m, d)
            else: assert not np.any(sd & N & ~const), ('Claim K\\' fails', A, m, d)
        st['large: Claims K and K\\' (asserted)'] += 1; st['large with a constant signing in N\\''] += bool(np.any(N & const))
''')
rep("    A = gen(m); assert len(A) == 14; nA += 1\n",
'''    A = gen(m); assert len(A) == 14; nA += 1
    if rng.random() < 0.12:          # a large multiset with a structure of 7 that makes the constant signings bad
        m = rng.choice([35, 35, 175, 245, 385]); pi = rng.choice([[4, 4, 2, 2, 2], [6, 2, 2, 2, 2]]); c5 = []
        for t, r in enumerate(pi): c5 += [t] * r
        rng.shuffle(c5); k7 = rng.choice(['pairs', 'pairs', 'rand', 'one']); r7 = [q // 2 for q in range(14)] if k7 == 'pairs' else ([rng.randrange(7) for _ in range(14)] if k7 == 'rand' else [0] * 14)
        rng.shuffle(r7); A = []
        for q in range(14):
            mods = [(c5[q], 5), (r7[q], 7)]; rest = m // 35
            if rest > 1: mods.append((rng.choice([0, 0, rng.randrange(rest)]) , rest)) if rest in (11,) else None
            if rest == 5: mods[0] = (c5[q] + 5 * rng.choice([0, 0, 1, 2]), 25)
            if rest == 7: mods[1] = (r7[q] + 7 * rng.choice([0, 0, 1]), 49)
            b = 0
            for ai, mi in mods: M = m // mi; b += ai * M * pow(M, -1, mi)
            A.append(b % m)
''')
rep("print('   |N\\'| when N_5 is empty", "print('   the counts by a part for (6,2,2,2,2): w: (largest with one part on the eight, largest with one part on the six):', sorted(mxw.items()))\nprint('   |N\\'| when N_5 is empty")
open('test_x14.py', 'w').write(s)
print('edits done')
