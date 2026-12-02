s = open('h24lib.py').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a)); s = s.replace(a, b)
rep("    elif c == 'C':\n", """    elif c == 'C5':
        # Lemma C5: five groups at level i; at most one live level j below, where B is one full group whose classes are the five groups;
        # N' in Pure_i, A(B) and the signings bad at a divisor with 5^j exactly; these number at most 1202 or 420
        below = [k for k in live5 if k < i]
        assert len(below) <= 1, ('C5: two live levels below', B, n)
        assert not HIGH.any(), ('C5: a signing at a higher level', B, n)
        assert out['tpp'] == 0, ('C5: T\\'\\'', B, n)
        MIX = np.zeros_like(F0)
        if below:
            j = below[0]; fullj, lamj, gj = level(B, j)
            assert len(fullj) == 1 and not lamj and fullj[0] in ((13, 5, 2, 2, 2), (10, 5, 5, 2, 2)), ('C5: level j', B, n, fullj, lamj)
            MIX = LEV[j] & nz
        out['mix'] = 2 * int(MIX.sum())
        assert out['mix'] <= info['MIX'], ('C5: the mixed signings', B, n, out['mix'], info['MIX'])
        assert not (NPs & ~A & ~PURE[i] & ~MIX).any(), ('C5: inclusion', B, n)
        assert NP <= info['bound'], ('C5: bound', B, n)
    elif c == 'C':
""")
open('h24lib.py', 'w').write(s)
s = open('testh24.py').read()
rep("        elif FAM == 'top':\n", """        elif FAM == 'c5':
            # the two structures of Lemma C5 at level 2, the five groups in five classes modulo 5 (level 1 is live), residues modulo 7
            # made for the signings at 5.7: the group (1^5) in five residues, every class of two in the two others
            S = rng.choice(BY['C5']); full, lam, g = S
            d1 = rng.sample(range(5), 5); res7 = rng.sample(range(7), 7); r5 = []; r7 = []
            groups = [list(t) for t in full] + [[u] for u in lam]
            for grp, pre in zip(groups, d1):
                for size, dg in zip(grp, rng.sample(range(5), len(grp))):
                    r5 += [pre + 5 * dg + 25 * rng.randrange(5 ** (a5 - 2))] * size
                if grp == [1, 1, 1, 1, 1] and (full[0] == (1, 1, 1, 1, 1) or rng.random() < 0.9): r7 += res7[:5]
                elif grp == [2]: r7 += res7[5:]
                elif grp == [9, 1, 1, 1, 1]:
                    m = rng.random()
                    if m < 0.5: r7 += [res7[0]] * 9 + res7[1:5]                       # with a class of two: (9,1^6) at 7
                    elif m < 0.75: r7 += [res7[5]] * 5 + [res7[6]] * 4 + [rng.choice(res7) for _ in range(4)]
                    else: r7 += [rng.choice(res7[:3]) for _ in range(13)]
                elif grp == [10]:
                    m = rng.random()
                    if m < 0.5: r7 += [res7[5]] * 5 + [res7[6]] * 5
                    elif m < 0.75: r7 += [res7[5]] * 3 + [res7[6]] * 3 + [rng.choice(res7[:5])] * 2 + [rng.choice(res7[:5])] * 2
                    else: r7 += [rng.choice(res7[4:]) for _ in range(10)]
                else: r7 += [rng.choice(res7) for _ in range(sum(grp))]
            if rng.random() < 0.15: r7 = [rng.choice(res7[:3]) for _ in range(24)]
            return crt(r5, r7, by_sizes(L11, 11) if rng.random() < 0.3 else [0] * 24), S
        elif FAM == 'top':
""")
rep("tppseen = defaultdict(int); tpponly = defaultdict(int); smx = defaultdict(int)\n", "tppseen = defaultdict(int); tpponly = defaultdict(int); smx = defaultdict(int); mixseen = defaultdict(int)\n")
rep("    if 'beyond' in o: beyond[c] = max(beyond[c], o['beyond'])\n", "    if 'beyond' in o: beyond[c] = max(beyond[c], o['beyond'])\n    if 'mix' in o: mixseen[o['struct']] = max(mixseen[o['struct']], o['mix'])\n")
rep("if FAM == 'top':\n    for S in sorted(smx", "for S in mixseen: print('   structure %s: the largest number of signings outside F_0 at divisors with the lower live level of 5 met %d (allowed: %d)' % (tab.name(*S), mixseen[S], tab.INFO[S]['MIX']))\nif FAM == 'top':\n    for S in sorted(smx")
open('testh24.py', 'w').write(s)
print('edit 11 made')
