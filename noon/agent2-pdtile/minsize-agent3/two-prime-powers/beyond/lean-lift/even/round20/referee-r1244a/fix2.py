s = open('row20.py').read()
old = '''def gen_mixed(rng):
    """C = c0 + 3 X', X' a multiset of twelve elements from my own generator with one of the rows with the largest numbers."""
    while True:
'''
new = '''def load_seeds():
    """the multisets of twelve elements with the largest |O*| of each row that my runs of o12.py printed (their last lines)."""
    import glob, re
    seeds = []
    for f in sorted(glob.glob('o12-*.out')):
        for line in open(f):
            m = re.match(r"\\s*largest O\\* for \\((.*?)\\) : (\\d+) on Z_(\\d+) \\[(.*?)\\]", line)
            if m and int(m.group(2)) > 0:
                seeds.append((int(m.group(3)), [int(x) for x in m.group(4).split(',')], int(m.group(2))))
    return seeds


SEEDS = None


def gen_mixed(rng):
    """C = c0 + 3 X', X' a multiset of twelve elements from my own generator with one of the rows with the largest numbers,
    or (half of the time, if there are any) one of the best twelve of a row that my runs of o12.py met."""
    global SEEDS
    if SEEDS is None:
        SEEDS = load_seeds()
        print("seeds from my o12 runs:", len(SEEDS), flush=True)
    while SEEDS and rng.random() < 0.5:
        n1, X, o = rng.choice(SEEDS)
        extra = rng.choice([1, 1, 1, 5, 7]) if n1 < 1000 else 1
        n = 3 * n1 * extra
        if n > 9000:
            continue
        a = rng.randrange(3)
        bz = [r for r in range(3) if r != a]
        rng.shuffle(bz)
        C = [(a + 3 * (x + n1 * rng.randrange(extra))) % n for x in X]
        pool = sorted(set(C))

        def four2(r3):
            style = rng.choice(['const', 'const', 'const', 'pairs', 'loose'])
            def one():
                c = rng.choice(pool)
                t3 = 3 ** L.v3(n)
                other = n // t3
                # residue r3 modulo 3; the higher 3-adic digits like those of an element of C, or random; modulo the rest like C or random
                x3 = r3 + 3 * (((c // 3) % (t3 // 3)) if rng.random() < 0.5 else rng.randrange(t3 // 3))
                if other == 1:
                    return x3
                xo = c % other if rng.random() < 0.8 else rng.randrange(other)
                return L.crt([x3, xo], [t3, other])
            a1 = one()
            if style == 'const':
                return [a1] * 4
            if style == 'pairs':
                b1 = one()
                return [a1, a1, b1, b1]
            return [a1, one(), one(), one()]
        return n, C, four2(bz[0]), four2(bz[1])
    while True:
'''
assert old in s
s = s.replace(old, new)
open('row20.py', 'w').write(s)
