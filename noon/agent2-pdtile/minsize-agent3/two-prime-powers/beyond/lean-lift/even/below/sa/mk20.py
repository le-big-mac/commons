s = open('satest.py').read()
s = s.replace("# satest.py -- exact counts", "# satest20.py -- made from satest.py by mk20.py: the same checks at 20 and 22 elements on small moduli (pairs), where a two-prime divisor with NS holding first has a signing.\n# satest.py -- exact counts")
old = '''for p in (5, 7, 11, 13, 17):
    Xint, Aint = L.cell_tables(p, 18)
    if p == 5:
        Xint = [L.x_exact(5, R)[0] if R >= 5 else 0 for R in range(19)]
    DIR[p] = L.direct_tables(Xint, Aint, 18, 9)[0]'''
new = '''for p in (5, 7, 11, 13, 17):
    Xint, Aint = L.cell_tables(p, 22)
    if p == 5:
        Xint = [L.x_exact(5, R)[0] if R >= 5 else 0 for R in range(23)]
    DIR[p] = L.direct_tables(Xint, Aint, 22, 11)[0]'''
assert old in s
s = s.replace(old, new)
a = s.index('plan = []')
b = s.index('count = 0\nfam = {}')
newplan = '''def fam_pairs_cross(m):
    h = m - 20
    B = [0] * h
    for i in range(1, 5):
        B += [7 * i] * 2
    for j in range(1, 7):
        B += [5 * j] * 2
    return B


def fam_pairs_rowcol(m):
    """pairs at the ten places (4, x), x != 6, and (i, 6), i != 4, of Z_5 x Z_7; the rest at the corner"""
    def el(i, x):
        return [y for y in range(35) if y % 5 == i and y % 7 == x][0]
    B = []
    for x in range(6):
        B += [el(4, x)] * 2
    for i in range(4):
        B += [el(i, 6)] * 2
    B += [el(4, 6)] * (m - 20)
    return B


def fam_chain22(m):
    h = m - 16
    B = [0] * h
    for i in range(1, 5):
        B += [i] * 2
        B += [5 * i] * 2
    return B


plan = []
for m in MS:
    plan.append(('pairs: cross 5,7 on Z_35', m, 35, lambda m=m: fam_pairs_cross(m)))
    plan.append(('pairs: row and column without the corner on Z_35', m, 35, lambda m=m: fam_pairs_rowcol(m)))
    plan.append(('pairs: chain for 5 on two levels on Z_25', m, 25, lambda m=m: fam_chain22(m)))
    plan.append(('lists mod 5, clean', m, 5, lambda m=m: fam_lists(m, 5, 5, True)))
    plan.append(('lists mod 5, random lifts', m, 25, lambda m=m: fam_lists(m, 25, 5, False)))
    plan.append(('lists mod 5, random lifts', m, 35, lambda m=m: fam_lists(m, 35, 5, False)))
    plan.append(('lists mod 7', m, 7, lambda m=m: fam_lists(m, 7, 7, True)))
    plan.append(('lists mod 7', m, 35, lambda m=m: fam_lists(m, 35, 7, False)))
    plan.append(('two cells at the first live level of 5', m, 25, lambda m=m: fam_twocells(m, 25, 5)))
    plan.append(('random doubled', m, 35, lambda m=m: fam_random(m, 35, True)))
    plan.append(('random doubled', m, 25, lambda m=m: fam_random(m, 25, True)))

'''
s = s[:a] + newplan + s[b:]
old = '''    reps = percase if m <= 16 else max(1, percase // 4)
    if n >= 175 and m >= 16:
        reps = max(1, reps // 2)'''
new = '''    reps = percase'''
assert old in s
s = s.replace(old, new)
old = '''        if rep % 3 == 2 and 'random' not in name:
            variants.append(perturb(B, n))'''
new = '''        if rep % 3 != 0 and 'random' not in name:
            variants.append(perturb(B, n))
            variants.append(perturb(shift(B, n), n))'''
assert old in s
s = s.replace(old, new)
open('satest20.py', 'w').write(s)
