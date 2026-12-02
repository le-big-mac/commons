s = open("run888.py").read()
old = """    else:
        k = [rng.choice(ROWS) for _ in range(3)]
    rows = list(k)
"""
new = """    elif kind == "twogroups":
        return draw_two(rng)
    else:
        k = [rng.choice(ROWS) for _ in range(3)]
    rows = list(k)
"""
assert old in s
s = s.replace(old, new)
old2 = "def battery(seed, secs, kinds):"
new2 = '''TWO = [  # residues modulo 25 of the three classes: B in two classes modulo 5, unions with N_5 not empty that are not large
    ([0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 6 + [1, 1], [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 5 + [5] * 3, [0] * 5 + [5] * 3, [10, 15, 20, 1, 6, 11, 16, 21]),
    ([0] * 5 + [1] * 3, [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 3 + [5] * 3 + [10, 1], [0] * 3 + [5] * 3 + [10, 1], [10, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 4 + [5] * 2 + [1, 1], [0] * 4 + [5] * 2 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 4 + [1] * 4, [0] * 4 + [1] * 4, [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 7 + [1], [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 8, [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21], [0] * 3 + [1] * 5),
]

def draw_two(rng):
    n7 = rng.choice((1, 1, 7, 7))
    n3 = rng.choice((3, 3, 9))
    n = n3 * 25 * n7
    t = rng.choice(TWO)
    r5 = [list(x) for x in t]
    rng.shuffle(r5)
    for _ in range(rng.choice((0, 0, 1, 1, 2))):
        j = rng.randrange(3); a = rng.randrange(8)
        r5[j][a] = rng.choice((0, 1)) + 5 * rng.randrange(5)
    r7 = [[0] * 8 for _ in range(3)]
    if n7 == 7:
        mode = rng.choice(("a", "b", "b", "pool"))
        if mode in T7:
            rows7 = list(T7[mode]); rng.shuffle(rows7)
            r7 = digits_from_way(rng, rows7)
        else:
            pl = rng.sample(range(7), 3)
            r7 = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
    if n3 == 3:
        r3 = [[j] * 8 for j in range(3)]
    else:
        r3 = [[j + 3 * rng.randrange(3) for _ in range(8)] for j in range(3)]
    X = [build(n, r3[j], r5[j], r7[j]) for j in range(3)]
    return X, n

def battery(seed, secs, kinds):'''
assert old2 in s
s = s.replace(old2, new2)
open("run888.py", "w").write(s)
