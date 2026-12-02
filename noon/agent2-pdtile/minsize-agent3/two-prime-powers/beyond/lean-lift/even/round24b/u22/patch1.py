import re
s = open('exc22.py').read()
# --- sharper bounds for the lists with a class of ten, and for (6,4,4,4,4)
s = s.replace("EXCB = {(10, 4, 4, 2, 2): 290, (10, 6, 2, 2, 2): 322, (12, 4, 2, 2, 2): 394, (14, 2, 2, 2, 2): 560}",
              "EXCB = {(10, 4, 4, 2, 2): 4, (10, 6, 2, 2, 2): 4, (12, 4, 2, 2, 2): 394, (14, 2, 2, 2, 2): 560}")
s = s.replace("SUMB = {(10, 4, 4, 2, 2): 7812, (10, 6, 2, 2, 2): 7456, (12, 4, 2, 2, 2): 7636, (14, 2, 2, 2, 2): 7688}",
              "SUMB = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7636, (14, 2, 2, 2, 2): 7688}")
s = s.replace("        else: assert nexc <= 14, ('(6,4,4,4,4): Exc', A, n, nexc)",
              "        else: assert nexc <= 10, ('(6,4,4,4,4): Exc', A, n, nexc)")
old = "    a15 = 2 * int(has15.sum()); res['a'] = a15\n"
new = old + """    # the numbers of signings by the form of g (every multiset): kind 17 at most 2, kind 13 with |sum| 20 at most 8, kind 13 11 at most 2
    if len(d15):
        pgs = np.array([str(primes(d15[w])) if h else '' for w, h in zip(gidx, has15)])
        n17 = 2 * int((pgs == '(7, 17)').sum()); n1320 = 2 * int(((pgs == '(7, 13)') & (sm == 20)).sum()); n1311 = 2 * int((pgs == '(11, 13)').sum())
        assert n17 <= 2 and n1320 <= 8 and n1311 <= 2, ('the numbers by form', A, n, n17, n1320, n1311)
        st['largest number of signings of kind 13 with |sum| 20 in one multiset'] = max(st['largest number of signings of kind 13 with |sum| 20 in one multiset'], n1320)
    assert 2 * int((two & has5).sum()) <= 10, ('Exc in P5: at most 10', A, n)
"""
assert old in s; s = s.replace(old, new)
old = "        assert nexc <= EXCB[s5], ('four lists: |Exc|', A, n, nexc)\n"
new = """        if s5[0] == 10:
            for r in np.nonzero(two & ~has5)[0]:
                kind = (tuple(sorted(pr[i] for i in np.nonzero(mins[r])[0])), int(sm[r]))
                assert kind == (((5, 7), (11, 13)), 2), ('lists with a class of ten: the pair outside P5', A, n, kind)
            st['lists with a class of ten: signings of Exc outside P5'] += 2 * int((two & ~has5).sum())
""" + old
assert old in s; s = s.replace(old, new)
# --- new families
old = "def show(tag, A, n, r):"
new = '''def ten():
    """a list with a class D of ten at 5; D is (6,1^4) at level 2 of 5 and (4,1^6) at 7; (10,1^12) at 13 and (12,1^10) at 11 placed so that
    the signing bad at 25 7 is the signing bad at 13 11.  Elements: 0..3 the single elements of D, 4..9 its six, 10..21 six pairs (+, -)."""
    lst = [(10, 4, 4, 2, 2), (10, 6, 2, 2, 2)][int(rng.integers(0, 2))]
    mods = [[25, 7, 13, 11], [25, 7, 13, 11], [25, 7], [25, 7, 13], [25, 7, 11], [25, 7, 17]][int(rng.integers(0, 6))]; cols = []
    pc = [1, 1, 2, 2, 3, 4] if lst[1] == 4 else [1, 1, 1, 2, 3, 4]
    for q in mods:
        if q == 25:
            col = [5 * (e + 1) for e in range(4)] + [0] * 6
            for j in range(6):
                r = pc[j] + 5 * int(rng.integers(0, 5)); col += [r, r]
        elif q == 7:
            col = [0] * 4 + list(range(1, 7))
            for j in range(6):
                r = int(rng.integers(0, 7)); col += [r, r]
        elif q == 13:
            col = [0] * 4 + list(range(1, 7))
            for j in range(6): col += [0, 7 + j]
        elif q == 11:
            col = list(range(1, 5)) + [0] * 6
            for j in range(6): col += [5 + j, 0]
        else:
            col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    A = build(cols, mods)
    if rng.random() < 0.3:
        fac = cnt22.ppfac(n); e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A, n
def lp():
    """N22's two structures with a second live level of 7: (10,2^6) with the ten as (4,1^6) at level 2, or (7,5,2^5) with the seven as (1^7) at level 2"""
    var = int(rng.integers(0, 2))
    mods = [[49, 5], [49, 25], [49, 5, 11], [49, 5, 13], [49, 5, 17]][int(rng.integers(0, 5))]; cols = []
    for q in mods:
        if q == 49:
            if var == 0: col = [7 * (e + 1) for e in range(6)] + [0] * 4
            else: col = [7 * e for e in range(7)] + [1] * 5
            for j in range(22 - len(col) >> 1):
                r = (j + 1 + var) % 7 + 7 * int(rng.integers(0, 7)); col += [r, r]
        elif q in (5, 25):
            if var == 0: col = [0] * 6 + [1, 2, 3, 4]
            else: col = [0] * 7 + [0, 1, 2, 3, 4]
            for j in range(22 - len(col) >> 1):
                r = int(rng.integers(0, 5)); col += [r, r]
            if q == 25: col = refine(col, 5)
        else:
            col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    A = build(cols, mods)
    if rng.random() < 0.3:
        fac = cnt22.ppfac(n); e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A, n
def tpp():
    """(12,4,2,2,2) at 5 with the signings of N22's T'': the twelve are (2^6) at 7, the three pairs in the seventh class, two of the four with them"""
    mods = [[5, 7], [5, 7, 11], [5, 7, 13], [25, 7], [5, 7, 17], [5, 49]][int(rng.integers(0, 6))]; cols = []
    for q in mods:
        if q in (5, 25):
            col = [0] * 12 + [1, 1, 2, 2, 3, 3] + [4] * 4
            if q == 25: col = refine(col, 5)
        elif q in (7, 49):
            rho = int(rng.integers(0, 7)); col = [e % 6 for e in range(12)] + [6] * 6 + [6, 6, rho, rho]
            if q == 49: col = refine(col, 7)
        else:
            col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    A = build(cols, mods)
    if rng.random() < 0.3:
        fac = cnt22.ppfac(n); e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A, n
def show(tag, A, n, r):'''
assert old in s; s = s.replace(old, new)
s = s.replace("elif MODE in ('p17', 'p13', 'plan'):\n    gen = {'p17': p17, 'p13': p13, 'plan': plan}[MODE]",
              "elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp'):\n    gen = {'p17': p17, 'p13': p13, 'plan': plan, 'ten': ten, 'lp': lp, 'tpp': tpp}[MODE]")
s = s.replace("    gens = [p17, p13, plan]\n", "    gens = [p17, p13, plan, ten, lp, tpp]\n")
s = s.replace("A, n = gens[int(rng.integers(0, 3))]()", "A, n = gens[int(rng.integers(0, len(gens)))]()")
s = s.replace("usage: exc22.py SEED SECONDS MODE     MODE = named | p17 | p13 | plan | climb",
              "usage: exc22.py SEED SECONDS MODE     MODE = named | p17 | p13 | plan | ten | lp | tpp | climb\n(second version: |Exc| <= 10 under (6,4,4,4,4); <= 4 and |N'| + |Exc| <= 7522, 7134 under the two lists with a class of ten, the pair\noutside P5 there being {5^k 7^j, 13^c 11^a} with |sum| 2; in every multiset at most 2 signings of kind 17, 8 of kind 13 with |sum| 20,\n2 of kind 13 11, and at most 10 signings of Exc bad at a power of 5.  The first version is exc22.v1.py.)")
s = s.replace("""      four lists: |Exc| <= 290, 322, 394, 560 and |N'| + |Exc| <= 7812, 7456, 7636, 7688 for (10,4,4,2,2), (10,6,2,2,2),""",
              """      four lists: |Exc| <= 4, 4, 394, 560 and |N'| + |Exc| <= 7522, 7134, 7636, 7688 for (10,4,4,2,2), (10,6,2,2,2),""")
s = s.replace("|Exc| <= 2 for the five lists with a class of two, <= 14 for (6,4,4,4,4)", "|Exc| <= 2 for the five lists with a class of two, <= 10 for (6,4,4,4,4)")
open('exc22.py', 'w').write(s)
print('patched')
