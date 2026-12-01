"""one-off: add the mode 25:G<sizes of twenty> to fam22.py (a full group of twenty elements at the second level of 5 and one
pair outside it: multisets that are not heavy, the structure of Lemma NH (a))"""
s = open('fam22.py').read()
old = """        if q in (25, 49):
            p = 5 if q == 25 else 7
"""
new = """        if q == 25 and mode[0] == 'G':
            sizes = parse_sizes(mode[1:]); assert sum(sizes) == 20
            out_pair = rng.choice([9, 10, 10, rng.randrange(9)])      # P, P' (twice as often) or a pair of C lies outside the group
            rs = list(range(5)); rng.shuffle(rs)
            slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz // 2)]
            rng.shuffle(slots)
            d = []
            it2 = iter(slots)
            for pr in range(11):
                if pr == out_pair:
                    x = 1 + 5 * rng.randrange(5); d += [x, x]
                else:
                    y = 5 * next(it2); d += [y, y]
        elif q in (25, 49):
            p = 5 if q == 25 else 7
"""
assert s.count(old) == 1
s = s.replace(old, new)
old = """ TREE: 3-split of C"""
new = """        25:G<five sizes of twenty> = twenty elements in the class 0 modulo 5 with these sizes modulo 25 (pairs dealt), one pair
        in the class 1 modulo 5 (a multiset that is not heavy)
 TREE: 3-split of C"""
assert s.count(old) == 1
s = s.replace(old, new)
open('fam22.py', 'w').write(s)
print('patched')
