s = open('mk_test15r.py').read()
old = """    cols[3] = place(3, f[3], [[11, 3, 1]], rng.sample(range(m), m))
    others(cols, f, S5, S7)
    return assemble(cols, n, m)
def gen_s2(n):"""
new = """    if rng.random() < 0.5:   # the class of three inside T_7 and outside S_5 (then the twelve elements C_11 + u can have six signings of N')
        five = [i for i in range(m) if i not in S5 and i not in S7]; c3 = rng.sample(five, 3) if len(five) >= 3 else rng.sample(range(m), 3)
        u = rng.choice([i for i in range(m) if i not in c3]); c11 = [i for i in range(m) if i not in c3 and i != u]
        cols[3] = place(3, f[3], [[11, 3, 1]], c11 + c3 + [u])
    else: cols[3] = place(3, f[3], [[11, 3, 1]], rng.sample(range(m), m))
    others(cols, f, S5, S7)
    return assemble(cols, n, m)
def gen_s2(n):"""
assert s.count(old) == 1; s = s.replace(old, new)
open('mk_test15r.py', 'w').write(s)
