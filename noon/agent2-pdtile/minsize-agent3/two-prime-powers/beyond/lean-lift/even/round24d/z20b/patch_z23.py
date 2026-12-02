"""one-off edit of t_z23.py: a second family ('fam'), built so that Y(C) is often not empty"""
s = open('t_z23.py').read()
fam = r'''
def fam_ms(rng):
    """structured: the small classes modulo 5 are cut over the classes of C in chosen ways (a class of three: one element in
    each; a class of four: whole or two and two; ...), D mostly inside one class of C; residues modulo 25 (125) and 7 in styles
    that make the class slices equal (congruent elements), with noise; or a union of two classes one full group at 7."""
    while True:
        lst = rng.choice(((10, 4, 3, 3),) * 4 + ((10, 4, 4, 2),) * 2 + ((8, 4, 4, 4),) * 2 + ((9, 4, 4, 3),))
        def parts(z):
            if z == 3: p = rng.choice(((1, 1, 1),) * 5 + ((3, 0, 0), (2, 1, 0)))
            elif z == 4: p = rng.choice(((4, 0, 0), (4, 0, 0), (2, 2, 0), (2, 2, 0), (2, 1, 1), (3, 1, 0)))
            else: p = rng.choice(((2, 0, 0), (2, 0, 0), (1, 1, 0)))
            p = list(p); rng.shuffle(p); return p
        nD = lst[0]
        dp = [0, 0, nD] if rng.random() < 0.85 else list(rng.choice(((2, 0, nD - 2), (1, 1, nD - 2), (0, 4, nD - 4))))
        pl = [dp] + [parts(z) for z in lst[1:]]
        K = [sum(p[t] for p in pl) for t in range(3)]
        if all(k % 2 == 0 and k >= 2 for k in K) and tuple(sorted(K, reverse=True)) in EROW: break
    n3 = rng.choice((3, 3, 9)); styleD = rng.choice(('b', 'b', 'c', 'c', 'a', 'same', 'noise'))
    p5 = 125 if styleD == 'a' else rng.choice((25, 25, 25, 125)); n = n3 * p5 * 7
    el = []                                   # (class of C, class modulo 5, index inside the class modulo 5)
    for c, p in enumerate(pl):
        pos = 0
        for t in range(3):
            for _ in range(p[t]): el.append((t, c, pos)); pos += 1
    # D: put its elements of K_3 in a random order of positions
    hi = {}; r7 = {}
    Dx = [x for x in range(20) if el[x][1] == 0]; rng.shuffle(Dx)
    for pos, x in enumerate(Dx):
        if styleD in ('b', 'noise'): hi[x] = pos % 5
        elif styleD == 'c': hi[x] = 0 if pos < 6 else pos - 5
        elif styleD == 'a': hi[x] = (pos // 5) + 5 * (pos % 5)
        else: hi[x] = 0
        if styleD == 'c': r7[x] = pos + 1 if pos < 6 else 0
    if styleD == 'noise': hi[Dx[0]] = rng.randrange(p5 // 5)
    mode7 = 'c' if styleD == 'c' else rng.choice(('const', 'class', 'E', 'E'))
    for c in range(1, len(lst)):
        xs = [x for x in range(20) if el[x][1] == c]
        h = rng.randrange(p5 // 5); v7 = rng.randrange(7)
        for x in xs:
            hi[x] = h if rng.random() < 0.93 else rng.randrange(p5 // 5)
            if mode7 in ('c', 'class'): r7[x] = v7 if rng.random() < 0.93 else rng.randrange(7)
            elif mode7 == 'const': r7[x] = 0
    if mode7 == 'const':
        for x in Dx: r7[x] = 0
    if mode7 == 'class':
        for x in Dx: r7[x] = 3
    if mode7 == 'E':
        prs = [(a, b) for a in range(3) for b in range(a + 1, 3) if K[a] + K[b] in (14, 16, 18)]
        if prs:
            a, b = rng.choice(prs); r = 3 - a - b
            if K[a] < K[b]: a, b = b, a
            U = [x for x in range(20) if el[x][0] in (a, b)]; rng.shuffle(U)
            for pos, x in enumerate(U): r7[x] = pos % 7
            small = [x for x in range(20) if el[x][0] == b]; third = [x for x in range(20) if el[x][0] == r]; rng.shuffle(third)
            for pos, x in enumerate(third):
                if pos < len(small): r7[x] = r7[small[pos]]
                else: r7[x] = (pos - len(small)) // 2 % 7
        else:
            for x in range(20): r7[x] = 0
    C = []
    for x in range(20):
        t, c, _ = el[x]
        r3 = t + 3 * (rng.randrange(n3 // 3) if rng.random() < 0.5 else 0)
        C.append(crt([r3, (c + 5 * hi[x]) % p5, r7[x]], [n3, p5, 7]))
    return C, n
'''
s = s.replace("\nif __name__ == '__main__':", fam + "\nif __name__ == '__main__':")
old = "            C, n = rand_ms(rng)\n"
new = "            C, n = fam_ms(rng) if sys.argv[1] == 'fam' else rand_ms(rng)\n"
assert old in s
s = s.replace(old, new)
s = s.replace("usage: t_z23.py fixed | t_z23.py rand NUMBER SEED", "usage: t_z23.py fixed | t_z23.py rand NUMBER SEED | t_z23.py fam NUMBER SEED")
open('t_z23.py', 'w').write(s)
