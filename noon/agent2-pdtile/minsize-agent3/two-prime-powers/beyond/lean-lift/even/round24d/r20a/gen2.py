"""R20a: two more families for frame24.py, with the 3-tree, the residues modulo 7 and 11 and the pairs dealt at random
(family D: one full group (6,6,4,4,4) at 5 in each case; family E: other sizes at 5).
usage: gen2.py     (writes fam-d.txt, fam-e.txt)"""
import random
import rlib


def crt(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x

rnd = random.Random(2026120201)


def tree(k, base, lev, top, rnd, psplit=0.8):
    """k residues modulo 3^top congruent to base modulo 3^(lev-1); many pairs of equal elements"""
    if k == 0:
        return []
    if lev > top:
        return [base] * k
    if k <= 2 or rnd.random() > psplit:
        return tree(k, base + rnd.randrange(3) * 3 ** (lev - 1), lev + 1, top, rnd, psplit)
    while True:
        a = rnd.choice([2, 2, 4, 4, 6, 6, 8, 1, 3]); b = rnd.choice([0, 2, 2, 2, 4, 6, 1])
        c = k - a - b
        if c >= 0 and max(a, b, c) < k:
            break
    out = []
    for t, s in enumerate(rnd.sample([a, b, c], 3)):
        out += tree(s, base + t * 3 ** (lev - 1), lev + 1, top, rnd, psplit)
    return out


def pool_res(m, k, rnd, shape=None):
    """k residues modulo m: with the class sizes shape (a list) if given, else from a small pool"""
    if shape is not None:
        cls = rnd.sample(range(m), len(shape)); out = []
        for c, s in zip(cls, shape): out += [c] * s
        rnd.shuffle(out)
        return out
    pool = rnd.sample(range(m), rnd.choice([2, 3, 4, m]))
    return [rnd.choice(pool) for _ in range(k)]


def make(n5, sizes_c, cp, cq, rnd, pairs_equal, shape7=None, top=4):
    """24 elements on Z_(3^top * n5 * 7 * 11): C with sizes_c modulo 5, P with classes cp, P' with cq"""
    r3 = tree(20, 0, 2, top, rnd)
    rnd.shuffle(r3)
    r5c = []
    for c, s in sizes_c.items(): r5c += [c] * s
    rnd.shuffle(r5c)
    def lift5(c):
        return c if n5 == 5 else c + 5 * rnd.choice([0, 0, 1, 2, 3, 4])
    r7 = pool_res(7, 24, rnd, shape7); r11 = pool_res(11, 24, rnd)
    mods = [3 ** top, n5, 7, 11]
    C = [crt([r3[k], lift5(r5c[k]), r7[k], r11[k]], mods) for k in range(20)]
    out = C
    for c3, cls, k0 in ((1, cp, 20), (2, cq, 22)):
        hi = rnd.randrange(3 ** (top - 1))
        x = crt([c3 + 3 * hi, lift5(cls[0]), r7[k0], r11[k0]], mods)
        if cls[0] == cls[1] and pairs_equal:
            y = x
        else:
            same = rnd.random() < 0.7
            y = crt([c3 + 3 * (hi if same else rnd.randrange(3 ** (top - 1))), lift5(cls[1]), r7[k0] if same else r7[k0 + 1], r11[k0] if rnd.random() < 0.8 else r11[k0 + 1]], mods)
        out = out + [x, y]
    return 3 ** top * n5 * 7 * 11, out


CASES = [
    ('alpha', {0: 6, 1: 6, 2: 0, 3: 4, 4: 4}, [2, 2], [2, 2]),
    ('beta', {0: 2, 1: 6, 2: 4, 3: 4, 4: 4}, [0, 0], [0, 0]),
    ("beta'", {0: 4, 1: 6, 2: 2, 3: 4, 4: 4}, [0, 0], [2, 2]),
    ('gamma fours', {0: 6, 1: 6, 2: 2, 3: 2, 4: 4}, [2, 2], [3, 3]),
    ('gamma sixes', {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}, [0, 0], [1, 1]),
    ('delta one pair', {0: 5, 1: 5, 2: 2, 3: 4, 4: 4}, [0, 1], [2, 2]),
    ('delta two pairs', {0: 5, 1: 5, 2: 3, 3: 3, 4: 4}, [0, 1], [2, 3]),
    ('delta= sixes', {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}, [0, 1], [0, 1]),
    ('delta= six four', {0: 4, 1: 6, 2: 2, 3: 4, 4: 4}, [0, 2], [0, 2]),
]
lines_d = []
for name, sizes_c, cp, cq in CASES:
    for rep in range(3):
        n5 = 5 if rep < 2 else 25
        shape7 = [4, 4, 4, 4, 4, 2, 2] if rep == 0 else None
        while True:
            n, B = make(n5, sizes_c, cp, cq, rnd, pairs_equal=(rep != 1), shape7=shape7)
            j0, cl = rlib.split3(B, n)
            if j0 == 1 and [len(c) for c in cl] == [20, 2, 2]:
                break
        lines_d.append('D %s, %d | %d | %s' % (name, rep, n, ' '.join(str(x) for x in B)))

OTHER = [
    ('(8,4,4,4,4), a class of four', {0: 8, 1: 4, 2: 0, 3: 4, 4: 4}, [2, 2], [2, 2]),
    ('(8,4,4,4,4), both in the eight', {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}, [0, 0], [0, 0]),
    ('(8,4,4,4,4), two classes', {0: 6, 1: 2, 2: 4, 3: 4, 4: 4}, [0, 0], [1, 1]),
    ('(6,6,6,4,2), a six', {0: 2, 1: 6, 2: 6, 3: 4, 4: 2}, [0, 0], [0, 0]),
    ('(6,6,6,4,2), pairs split alike', {0: 4, 1: 4, 2: 6, 3: 4, 4: 2}, [0, 1], [0, 1]),
    ('(10,4,4,4,2), the class of two and a four', {0: 10, 1: 4, 2: 4, 3: 2, 4: 0}, [3, 3], [4, 4]),
    ('(5,5,5,5,4), not heavy', {0: 5, 1: 5, 2: 5, 3: 3, 4: 2}, [3, 3], [4, 4]),
    ('(7,5,4,4,4), not heavy, pairs alike', {0: 5, 1: 3, 2: 4, 3: 4, 4: 4}, [0, 1], [0, 1]),
    ('six classes, not one full group', {0: 20, 1: 0, 2: 0, 3: 0, 4: 0}, [0, 0], [0, 0]),
]
lines_e = []
for name, sizes_c, cp, cq in OTHER:
    for rep in range(2):
        while True:
            n, B = make(5, sizes_c, cp, cq, rnd, pairs_equal=(rep == 0), shape7=([4, 4, 4, 4, 4, 2, 2] if rep == 0 else None))
            j0, cl = rlib.split3(B, n)
            if j0 == 1 and [len(c) for c in cl] == [20, 2, 2]:
                break
        lines_e.append('E %s, %d | %d | %s' % (name, rep, n, ' '.join(str(x) for x in B)))
for fn, lines in (('fam-d.txt', lines_d), ('fam-e.txt', lines_e)):
    with open(fn, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    print('RESULT: %s written with %d multisets' % (fn, len(lines)))
