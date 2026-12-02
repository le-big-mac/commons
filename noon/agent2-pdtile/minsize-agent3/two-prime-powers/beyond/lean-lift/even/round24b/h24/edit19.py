s = open('testh24.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
rep("def gen():\n", '''def grid_part(S):
    """level 3 on a modulus with 125: the groups in different classes modulo 25, at most four classes in each group of the levels 1 and 2
    (so no lower level is live); no further digits"""
    full, lam, g = S; groups = [list(t) for t in full]
    lamc = list(lam); rng.shuffle(lamc); og = [[u] for u in lamc[:g]]
    for u in lamc[g:]: rng.choice([x for x in og if len(x) < 4]).append(u)
    groups += og; assert len(groups) <= 16 and a5 == 3
    pres = rng.sample([a + 5 * b for a in range(4) for b in range(4)], len(groups))
    classes = []
    for grp, pre in zip(groups, pres):
        for size, dg in zip(grp, rng.sample(range(5), len(grp))): classes.append([pre + 25 * dg] * size)
    return classes
ALLQ = [S for S in sorted(tab.INFO, reverse=True) if tab.INFO[S]['case'] != 'heavy'] if FAM == 'all' else []
PARTP, PARTQ = (int(x) for x in sys.argv[5].split('/')) if len(sys.argv) > 5 else (0, 1)
ALLQ = ALLQ[PARTP::PARTQ]
NALL = len(ALLQ)
def gen():
    if FAM == 'all':
        # every structure of the table that is not heavy, once, at level 3 with no live level below
        S = ALLQ.pop(); classes = grid_part(S); mode = rng.choice(['seven', 'pairs', 'few', 'class'])
        r7 = by_sizes(TOP7, 7) if rng.random() < 0.15 else [x for l in seven_part(classes, mode) for x in l]
        return crt([x for c in classes for x in c], r7, [0] * 24), S
''')
rep("while time.time() - t0 < SEC:\n", "while time.time() - t0 < SEC and (FAM != 'all' or ALLQ):\n")
rep("    B, S = gen(); o = h24lib.check(B, n); k += 1; c = o['case']; seen[c] += 1\n",
    "    B, S = gen(); o = h24lib.check(B, n); k += 1; c = o['case']; seen[c] += 1\n    if FAM == 'all': assert o['struct'] == S and o['i'] == 3 and o['live5'] == [3] and c == tab.INFO[S]['case'], ('all', S, o['struct'], o['i'], o['live5'])\n")
s += '''if FAM == 'all': print('   family all: %d of the %d structures of the table that are not heavy were built, each once, at level 3 of 5 with no other live level; for each the program asserted that level 3 is the lowest level with a pure signing, that its structure is the one built, and its case' % (k, NALL))
'''
open('testh24.py', 'w').write(s)
print('edit 19 made')
