s = open('t_weights.py').read()
old = "def gen(k, rng):\n"
new = '''def gen_built12(rng):
    """twelve elements with N' of 4 or 6 signings, by the structures of Lemma N12's statement:
    (a) on Z_25: the groups (3,1,1,1,1) and (1,1,1,1,1); (b) on Z_25: a group (2,2,2,2,2) and two further elements in
    one subclass of another group; (c) on Z_35: a class of eight modulo 5 that is (2,1,1,1,1,1,1) modulo 7 and four
    single classes modulo 5 in the class of the two modulo 7 (twelve equal signs are bad at 35); about one in three
    with one residue redrawn"""
    kind = rng.choice('abc')
    if kind == 'a':
        m = 25; A = [0 + 5 * t for t in (0, 0, 0, 1, 2, 3, 4)] + [1 + 5 * t for t in (0, 1, 2, 3, 4)]
    elif kind == 'b':
        m = 25; A = [0 + 5 * t for t in (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)] + [1 + 5 * rng.randrange(5)] * 2
    else:
        m = 35; A = []
        for r5, r7 in [(0, 0), (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 0), (2, 0), (3, 0), (4, 0)]:
            A.append(next(x for x in range(35) if x % 5 == r5 and x % 7 == r7))
    if rng.random() < 0.33: A[rng.randrange(12)] = rng.randrange(m)
    u = rng.choice([1, 2, 3, 4]) if m == 25 else 1; c = rng.randrange(m)
    A = [(u * a + c) % m for a in A]
    return m, A, [a % 5 for a in A]


def gen(k, rng):
    if k == 12 and BUILT: return gen_built12(rng)
'''
assert s.count(old) == 1
s = s.replace(old, new)
old = "    k = {'twelve': 12, 'sixteen': 16}[which]\n"
new = "    k = {'twelve': 12, 'sixteen': 16, 'twelve-built': 12}[which]\n    BUILT = which == 'twelve-built'\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "usage: t_weights.py twelve|sixteen seed seconds"
assert s.count(old) == 1
s = s.replace(old, "usage: t_weights.py twelve|sixteen|twelve-built seed seconds   (twelve-built: the structures with |N'| = 4 or 6)")
open('t_weights.py', 'w').write(s)
