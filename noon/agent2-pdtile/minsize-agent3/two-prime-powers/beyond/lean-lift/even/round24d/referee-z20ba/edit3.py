p = 'ra10d.py'; s = open(p).read()
old = """    npair = rng.choice([0, 0, 1, 1, 2, 3])
    for _ in range(npair):
        x = 1 + 5 * rng.randrange(5) + (25 * rng.randrange(5) if lev == 3 else 0)
        y = x if rng.random() < 0.8 else 1 + 5 * rng.randrange(5)
        r5 += [x, y]
"""
new = """    npair = rng.choice([0, 0, 1, 1, 2, 3])
    # (H10): every class of B modulo 5 other than D has at most four elements: at most two pairs in one class
    # (the first version put up to three pairs into the class 1: its run is kept as ra10d-GENERATOR-BROKE-H10.out)
    cl = [1, 1, 2] if rng.random() < 0.5 else [1, 2, 3]
    for z in range(npair):
        c = cl[z]
        x = c + 5 * rng.randrange(5) + (25 * rng.randrange(5) if lev == 3 else 0)
        y = x if rng.random() < 0.8 else c + 5 * rng.randrange(5)
        r5 += [x, y]
    cnt5 = {}
    for x in r5: cnt5[x % 5] = cnt5.get(x % 5, 0) + 1
    assert cnt5.get(0, 0) == 10 and all(v <= 4 for k, v in cnt5.items() if k != 0) and 4 not in cnt5
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "ra10.gen = gen_dense\nra10.run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), False)\n"
new = "if __name__ == '__main__':\n    ra10.gen = gen_dense\n    ra10.run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), False)\n"
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s)
