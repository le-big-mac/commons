s = open('exc22.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old)); s = s.replace(old, new)
rep("def show(tag, A, n, r):", '''def two5():
    """two live levels of 5: a class D of ten, twelve or fourteen modulo 5 that is one full group with five equal sizes or parities at level 2,
    the other elements in pairs congruent modulo 25; a structure of 7 (often with D and one pair as (4,2^6) or (2^7)) and of 11 or 13 at random"""
    sd = int(rng.choice([10, 12, 14])); cols = []
    mods = [[25, 7], [25, 7, 11], [25, 7, 13], [25, 11], [25, 13], [25, 7, 17], [125, 7]][int(rng.integers(0, 7))]
    for q in mods:
        if q in (25, 125):
            pat = {10: [(2, 2, 2, 2, 2)], 12: [(4, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2)], 14: [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]}[sd]
            pat = pat[int(rng.integers(0, len(pat)))]; col = []
            for t, x in enumerate(pat): col += [5 * (t % 5) + (25 * (t // 5) if q == 125 else 0)] * x
            npair = (M - sd) // 2; cl = {4: [1, 2, 3, 4], 5: [1, 1, 2, 3, 4], 6: [1, 1, 2, 2, 3, 4]}[npair]
            for j in range(npair):
                r = cl[j] + 5 * int(rng.integers(0, 5)); col += [r, r]
            if q == 125: col = [c + 25 * int(rng.integers(0, 5)) * int(rng.random() < 0.2) for c in col]
        elif q == 7:
            r = rng.random()
            if r < 0.4:   # D and the first pair: two elements in each class modulo 7 as far as they go
                col = [e % 7 for e in range(sd)] + [int(rng.integers(0, 7))] * 2
                while len(col) < M:
                    x = int(rng.integers(0, 7)); col += [x, x]
            else: col = col_struct(7, STR[7][int(rng.integers(0, len(STR[7])))], int(rng.integers(0, 4)))
        else: col = col_struct(q, STR[q][int(rng.integers(0, len(STR[q])))], int(rng.integers(0, 4)))
        cols.append(col[:M])
    n = 1
    for q in mods: n *= q
    return perturb(build(cols, mods), n, int(rng.random() < 0.3)), n
def show(tag, A, n, r):''')
rep("'nm': nm, 'p19': p19, 'p1117': p1117}[MODE]", "'nm': nm, 'p19': p19, 'p1117': p1117, 'two5': two5}[MODE]")
rep("elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117'):", "elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117', 'two5'):")
rep("    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, p19, p1117]\n", "    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, p19, p1117, two5]\n")
rep("MODE = named | p17 | p13 | plan | ten | lp | tpp | nm | p19 | p1117 | climb", "MODE = named | p17 | p13 | plan | ten | lp | tpp | nm | p19 | p1117 | two5 | climb")
open('exc22.py', 'w').write(s)
print('patched 2c')
