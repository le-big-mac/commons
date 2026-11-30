import re
s = open('test19.py').read()
# 1. gen_prime: option that the parts other than the first never split again
s = s.replace('def gen_prime(p, a, order, forced, style):', 'def gen_prime(p, a, order, forced, style, others_skip=False):')
s = s.replace('            rec(part, level + 1, forced if k == 0 else None)',
              '            rec(part, level + 1, forced if k == 0 else (["skip"] * a if others_skip else None))')
# 2. kind e: sometimes a second split inside the largest 3-class, the other classes kept together
s = s.replace('''        style[3] = rng.choice(["big", "rand", "pairs"])
''', '''        style[3] = rng.choice(["big", "rand", "pairs"])
        if len(s) > 1 and s[0] >= 4 and rng.random() < 0.6:
            k = s[0]
            forced[3] = [s, rng.choice([(k - 2, 1, 1), (k - 2, 1, 1), (k - 2, 2), (k - 4, 2, 2) if k > 6 else (k - 2, 1, 1)])]
            keep3[0] = True
''')
# 3. kind f: the family with the largest N(B) that is not heavy at 5
s = s.replace('''    for p in PR:
        if forced[p]:
            need.append((p, len(forced[p])))
    ex = pick_exponents(need=need)
''', '''    fixed_ex = None
    if kind == "f":
        forced[3] = [(17, 1, 1)]
        forced[5] = [rng.choice([(13, 3, 1, 1, 1), (13, 3, 1, 1, 1), (11, 5, 1, 1, 1), (14, 2, 1, 1, 1), (12, 4, 1, 1, 1)])]
        forced[7] = [rng.choice([(13, 1, 1, 1, 1, 1, 1), (13, 1, 1, 1, 1, 1, 1), (12, 2, 1, 1, 1, 1, 1)])]
        forced[11] = [(9,) + (1,) * 10]
        forced[13] = [(7,) + (1,) * 12]
        forced[17] = [(3,) + (1,) * 16]
        fixed_ex = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: rng.choice([0, 1])}
    for p in PR:
        if forced[p]:
            need.append((p, len(forced[p])))
    ex = fixed_ex if fixed_ex else pick_exponents(need=need)
''')
s = s.replace('''    if kind in "abde" and rng.random() < 0.6:''', '''    if kind in "abde" and rng.random() < 0.6:''')
s = s.replace('''        res = gen_prime(p, a, order, forced[p], style[p])''',
              '''        res = gen_prime(p, a, order, forced[p], style[p], others_skip=(p == 3 and keep3[0]))''')
s = s.replace('''def build(kind):
    m = 19
''', '''keep3 = [False]


def build(kind):
    m = 19
    keep3[0] = False
''')
s = s.replace('''    mode = rng.choice(["disjoint", "disjoint", "random", "nested"])''',
              '''    mode = rng.choice(["disjoint", "disjoint", "random", "nested"]) if kind != "f" else rng.choice(["disjoint", "random"])''')
open('test19.py', 'w').write(s)
