s = open('exc22.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old)); s = s.replace(old, new)
rep("EXCB = {(10, 4, 4, 2, 2): 2, (10, 6, 2, 2, 2): 2, (12, 4, 2, 2, 2): 394, (14, 2, 2, 2, 2): 560}",
    "EXCB = {(10, 4, 4, 2, 2): 2, (10, 6, 2, 2, 2): 2, (12, 4, 2, 2, 2): 4, (14, 2, 2, 2, 2): 560}")
rep("SUMB = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7636, (14, 2, 2, 2, 2): 7688}",
    "SUMB = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7688}")
rep("        if s5[0] == 10:\n", "        if s5[0] in (10, 12):\n")
rep("            st['lists with a class of ten: signings of Exc outside P5'] += 2 * int((two & ~has5).sum())\n",
    "            st['lists with a class of ten or twelve: signings of Exc outside P5'] += 2 * int((two & ~has5).sum())\n"
    "        if s5[0] == 12:   # Statement 3 (V) (b): a signing bad at some 5^i e'' and not at 5^i has one minimal divisor, of primes 5 and 7, and |sum| 4\n"
    "            for r in np.nonzero((Xs[:, ci] == 1).any(axis=1) & ~at5i)[0]:\n"
    "                assert nmins[r] == 1 and int(sm[r]) == 4 and pr[int(np.nonzero(mins[r])[0][0])] == (5, 7), ('(12,4,2,2,2): the signings of T\\'\\'', A, n)\n")
rep("def show(tag, A, n, r):", '''def twelve():
    """(12,4,2,2,2) with the class of twelve as (6,3,1,1,1) at level 2 of 5 (elements 0..2 single, 3..5 the three, 6..11 the six), the seven
    derived elements a full group of 7, and (10,1^12) at 13 with (12,1^10) at 11 placed so that one signing is bad at 25 7 and at 13 11;
    or (variant) the class of twelve as (8,1^4)"""
    var = int(rng.integers(0, 2)); cols = []
    mods = [[25, 7, 13, 11], [25, 7, 13, 11], [25, 7], [25, 7, 13], [25, 7, 11], [25, 7, 17]][int(rng.integers(0, 6))]
    pc = [1, 1, 2, 3, 4]
    for q in mods:
        if q == 25:
            col = [5, 10, 15, 20, 20, 20] + [0] * 6 if var == 0 else [5, 10, 15, 20] + [0] * 8
            for j in range(5):
                r = pc[j] + 5 * int(rng.integers(0, 5)); col += [r, r]
        elif q == 7:
            rho = int(rng.integers(1, 7))
            col = [0, 0, 0, 0, rho, rho] + list(range(1, 7)) if var == 0 else [0, 0, 0, 0] + [0, 0] + list(range(1, 7))
            for j in range(5):
                r = int(rng.integers(0, 7)); col += [r, r]
        elif q == 13:
            # signs: var 0: + on 0..4, - on 5..11; var 1: + on 0..3 and on 4 (one of the eight), - on 5..11; the pairs (+, -)
            col = [0] * 5 + list(range(1, 8))
            for j in range(5): col += [0, 8 + j]
        elif q == 11:
            col = list(range(1, 6)) + [0] * 7
            for j in range(5): col += [6 + j, 0]
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
def show(tag, A, n, r):''')
rep("'p1117': p1117, 'two5': two5}[MODE]", "'p1117': p1117, 'two5': two5, 'twelve': twelve}[MODE]")
rep("elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117', 'two5'):", "elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117', 'two5', 'twelve'):")
rep("    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, p19, p1117, two5]\n", "    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, p19, p1117, two5, twelve]\n")
rep("| two5 | climb", "| two5 | twelve | climb")
rep("(fourth version: as the third, and the structures of 17 and 7 asserted where a signing of kind 17 exists; the third version is exc22.v3.py)",
    "(fourth version: as the third, and: the structures of 17 and 7 asserted where a signing of kind 17 exists; under (12,4,2,2,2): |Exc| <= 4,\n|N'| + |Exc| <= 7242, the pair outside P5 as under a class of ten, and the signings of T'' with one minimal divisor; the family twelve;\nthe third version is exc22.v3.py)")
rep(" four lists: |Exc| <= 2, 2, 394, 560 and |N'| + |Exc| <= 7522, 7134, 7636, 7688 for (10,4,4,2,2), (10,6,2,2,2),",
    " four lists: |Exc| <= 2, 2, 4, 560 and |N'| + |Exc| <= 7522, 7134, 7242, 7688 for (10,4,4,2,2), (10,6,2,2,2),")
open('exc22.py', 'w').write(s); print('patched 6')
