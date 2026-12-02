"""H24, after the reports: a family of my own for Statement 4c (b): structures of case C with a live level of 5 below i and
residues modulo 7 made for signings at that lower level."""
s = open('testh24.py').read()
a = "        elif FAM == 'top':\n"
b = '''        elif FAM == 'clow':
            # case C, five groups, among them a group (1^5) and a class of two, at level 2 with the five groups in five classes modulo 5
            # (level 1 is live and has sizes of both parities); residues modulo 7: the group (1^5) in five residues, the other odd full
            # group with all but four of its elements in the first of them and four in the others, the even groups in the two residues left, an odd number of each group in each of the two
            cand = [t for t in BY['C'] if len(t[0]) == 2 and (1, 1, 1, 1, 1) in t[0] and t[2] == 3 and len(t[1]) == 3 and min(t[1]) == 2]
            S = rng.choice(cand); full, lam, g = S
            d1 = rng.sample(range(5), 5); res7 = rng.sample(range(7), 7); r5 = []; r7 = []
            groups = [list(t) for t in full] + [[u] for u in lam]
            for grp, pre in zip(groups, d1):
                for size, dg in zip(grp, rng.sample(range(5), len(grp))):
                    r5 += [pre + 5 * dg + 25 * rng.randrange(5 ** (a5 - 2))] * size
                o = sum(grp)
                if grp == [1, 1, 1, 1, 1]: r7 += res7[:5]
                elif len(grp) == 5: r7 += [res7[0]] * (o - 4) + res7[1:5]
                else:
                    a = o // 2 if (o // 2) % 2 else o // 2 - 1          # an odd number of the group in each of the two residues
                    r7 += [res7[5]] * a + [res7[6]] * (o - a)
            if rng.random() < 0.25: r7[rng.randrange(24)] = rng.choice(res7)
            return crt(r5, r7, by_sizes(L11, 11) if rng.random() < 0.3 else [0] * 24), S
        elif FAM == 'top':
'''
assert s.count(a) == 1; s = s.replace(a, b)
open('testh24.py', 'w').write(s)
print('rev9 made')
