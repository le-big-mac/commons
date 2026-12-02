s = open('exc22.py').read()
old = "    return out\nSTR = {"
new = '''    # (5) a signing with minimal divisors 7 and 95: (4,1^18) at 19, (18,1,1,1,1) at 5, (4,4,4,4,2,2,2) at 7; elements 0..3 the four of 19
    c19 = [0] * 4 + list(range(1, 19)); c5 = [1, 2, 3, 4] + [0] * 18
    c7b = [0, 1, 2, 3] + [0] * 3 + [1] * 3 + [2] * 3 + [3] * 3 + [4] * 2 + [5] * 2 + [6] * 2
    A = build([c5, c7b, c19], [5, 7, 19]); out.append(('minimal divisors 7 and 95 (kind 19), Z_665', A, 665))
    # (6) twenty-two equal signs with minimal divisors 11 and 85: (6,1^16) at 17, (18,1,1,1,1) at 5, (2^11) at 11; elements 0..5 the six of 17
    c5 = [0, 0, 1, 2, 3, 4] + [0] * 16
    A = build([c5, [e % 11 for e in range(M)], col17()], [5, 11, 17]); out.append(('minimal divisors 11 and 85 (twenty-two equal signs), Z_935', A, 935))
    # (7) U20's multiset of twenty elements with |Exc| = 12 on Z_5005 (its Statement 3 (IV)), with two equal elements added
    A20 = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]
    out.append(('U20\\'s twenty elements with |Exc| = 12, and the element 0 twice, Z_5005', A20 + [0, 0], 5005))
    out.append(('U20\\'s twenty elements with |Exc| = 12, and its element 3430 twice more, Z_5005', A20 + [3430, 3430], 5005))
    # (8) U20's (4,4,4,4,4) with |N'| = 2074 and |Exc| = 2 on Z_5005 (its Statement 4 (1)), with one of its elements twice more: (6,4,4,4,4)
    B20 = [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288]
    out.append(('U20\\'s (4,4,4,4,4) with |Exc| = 2, and its element 1001 twice more, Z_5005', B20 + [1001, 1001], 5005))
    # (9) (10,4,4,2,2) with a signing of minimal divisors 175 and 143 (the family ten without random choices)
    c25 = [5, 10, 15, 20] + [0] * 6 + [1, 1, 6, 6, 2, 2, 7, 7, 3, 3, 4, 4]
    c7c = [0] * 4 + list(range(1, 7)) + [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
    c13b = [0] * 4 + list(range(1, 7)) + [0, 7, 0, 8, 0, 9, 0, 10, 0, 11, 0, 12]
    c11b = list(range(1, 5)) + [0] * 6 + [5, 0, 6, 0, 7, 0, 8, 0, 9, 0, 10, 0]
    A = build([c25, c7c, c13b, c11b], [25, 7, 13, 11]); out.append(('minimal divisors 175 and 143 under (10,4,4,2,2), Z_25025', A, 25025))
    return out
def perturb(A, n, times):
    fac = cnt22.ppfac(n); A = list(A)
    for _ in range(times):
        e = int(rng.integers(0, M)); p_, q_ = fac[int(rng.integers(0, len(fac)))]; m_ = n // q_
        A[e] = (A[e] + (int(rng.integers(0, q_)) - A[e] % q_) * m_ * pow(m_, -1, q_)) % n
    return A
_NAMED = []
def nm():
    """a named multiset with 0, 1 or 2 residues changed at random"""
    if not _NAMED: _NAMED.extend(named())
    tag, A, n = _NAMED[int(rng.integers(0, len(_NAMED)))]
    return perturb(A, n, int(rng.integers(0, 3))), n
def p19():
    """(4,1^18) at 19 with (18,1,1,1,1) at 5 (the signings of N_19), a structure of 7 at random or (4,4,4,4,2,2,2) placed for seven equal sums"""
    mods = [[5, 7, 19], [5, 7, 19], [25, 7, 19], [5, 49, 19], [5, 7, 19, 11], [5, 19, 11], [5, 19, 13]][int(rng.integers(0, 7))]; cols = []
    for q in mods:
        if q == 19: col = [0] * 4 + list(range(1, 19))
        elif q in (5, 25):
            col = [1, 2, 3, 4] + [0] * 18
            if q == 25: col = refine(col, 5)
        elif q in (7, 49):
            if rng.random() < 0.5: col = [0, 1, 2, 3] + [0] * 3 + [1] * 3 + [2] * 3 + [3] * 3 + [4] * 2 + [5] * 2 + [6] * 2
            else: col = col_struct(7, STR[7][int(rng.integers(0, len(STR[7])))], int(rng.integers(0, 4)))
            if q == 49: col = refine(col, 7)
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
def p1117():
    """(6,1^16) at 17 with the seven derived elements a group (3,1^4) at 5 (twenty-two equal signs bad at 17 5), a structure of 11 or of 7"""
    mods = [[5, 11, 17], [5, 11, 17], [25, 11, 17], [5, 7, 17], [5, 11, 17, 7], [5, 13, 17]][int(rng.integers(0, 6))]; cols = []
    for q in mods:
        if q == 17: col = col17()
        elif q in (5, 25):
            col = [0, 0, 1, 2, 3, 4] + [0] * 16
            if q == 25: col = refine(col, 5)
        elif q == 11: col = [e % 11 for e in range(M)] if rng.random() < 0.5 else col_struct(11, STR[11][int(rng.integers(0, len(STR[11])))], int(rng.integers(0, 4)))
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col)
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
STR = {'''
assert old in s; s = s.replace(old, new, 1)
s = s.replace("elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp'):\n    gen = {'p17': p17, 'p13': p13, 'plan': plan, 'ten': ten, 'lp': lp, 'tpp': tpp}[MODE]",
              "elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117'):\n    gen = {'p17': p17, 'p13': p13, 'plan': plan, 'ten': ten, 'lp': lp, 'tpp': tpp, 'nm': nm, 'p19': p19, 'p1117': p1117}[MODE]")
s = s.replace("    gens = [p17, p13, plan, ten, lp, tpp]\n", "    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, p19, p1117]\n")
s = s.replace("usage: exc22.py SEED SECONDS MODE     MODE = named | p17 | p13 | plan | ten | lp | tpp | climb",
              "usage: exc22.py SEED SECONDS MODE     MODE = named | p17 | p13 | plan | ten | lp | tpp | nm | p19 | p1117 | climb\n(third version: the same assertions as the second; more named multisets and the families nm, p19, p1117; the second version is exc22.v2.py)")
open('exc22.py', 'w').write(s)
print('patched 2')
