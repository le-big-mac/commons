s = open('s44.py').read()
old = '''        if rng.random() < 0.7:
            lab = dict(zip(units7, [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]))
        else:
            lab = {u: rng.randrange(7) for u in range(10)}
'''
new = '''        shape = rng.choice(SHAPES7)
        if shape is not None:
            lab = dict(zip(units7, shape))
        else:
            lab = {u: rng.randrange(7) for u in range(10)}
'''
assert old in s
s = s.replace(old, new)
old = '''def positions(V):'''
new = '''# shapes at 7 over the ten units: (4,4,4,2,2,2,2), (8,2^6), (6,4,2^5), or random residues (None)
SHAPES7 = [[0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6],
           [0, 0, 0, 1, 1, 2, 3, 4, 5, 6], None]


def positions(V):'''
assert old in s
s = s.replace(old, new)
open('s44b.py', 'w').write(s)
