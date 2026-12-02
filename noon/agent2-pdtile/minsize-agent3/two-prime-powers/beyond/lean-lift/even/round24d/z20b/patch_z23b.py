"""one-off edit of t_z23.py: in the family 'fam', a 'tight' choice (chance 0.55): the list (10,4,3,3), the classes of three
one element in each class of C, D inside one class, D in one of the three structures, congruent small classes; then with
chance 0.35 ONE element is moved (its residue modulo 25/125 or modulo 7), to test the edges."""
s = open('t_z23.py').read()
a = s.index("def fam_ms(rng):"); b = s.index("\nif __name__ == '__main__':")
f = s[a:b]
f = f.replace('''    while True:
        lst = rng.choice(((10, 4, 3, 3),) * 4 + ((10, 4, 4, 2),) * 2 + ((8, 4, 4, 4),) * 2 + ((9, 4, 4, 3),))''',
'''    tight = rng.random() < 0.55
    while True:
        lst = (10, 4, 3, 3) if tight else rng.choice(((10, 4, 3, 3),) * 4 + ((10, 4, 4, 2),) * 2 + ((8, 4, 4, 4),) * 2 + ((9, 4, 4, 3),))''')
f = f.replace("            if z == 3: p = rng.choice(((1, 1, 1),) * 5 + ((3, 0, 0), (2, 1, 0)))",
              "            if z == 3: p = (1, 1, 1) if tight else rng.choice(((1, 1, 1),) * 5 + ((3, 0, 0), (2, 1, 0)))")
f = f.replace("            elif z == 4: p = rng.choice(((4, 0, 0), (4, 0, 0), (2, 2, 0), (2, 2, 0), (2, 1, 1), (3, 1, 0)))",
              "            elif z == 4: p = rng.choice(((4, 0, 0), (2, 2, 0))) if tight else rng.choice(((4, 0, 0), (4, 0, 0), (2, 2, 0), (2, 2, 0), (2, 1, 1), (3, 1, 0)))")
f = f.replace("        dp = [0, 0, nD] if rng.random() < 0.85 else", "        dp = [0, 0, nD] if (tight or rng.random() < 0.85) else")
f = f.replace("    n3 = rng.choice((3, 3, 9)); styleD = rng.choice(('b', 'b', 'c', 'c', 'a', 'same', 'noise'))",
              "    n3 = rng.choice((3, 3, 9)); styleD = rng.choice(('b', 'c', 'a')) if tight else rng.choice(('b', 'b', 'c', 'c', 'a', 'same', 'noise'))")
f = f.replace("    mode7 = 'c' if styleD == 'c' else rng.choice(('const', 'class', 'E', 'E'))",
              "    mode7 = 'c' if styleD == 'c' else rng.choice(('const', 'class')) if tight else rng.choice(('const', 'class', 'E', 'E'))\n    keep = 2.0 if tight else 0.93")
f = f.replace("            hi[x] = h if rng.random() < 0.93 else rng.randrange(p5 // 5)", "            hi[x] = h if rng.random() < keep else rng.randrange(p5 // 5)")
f = f.replace("            if mode7 in ('c', 'class'): r7[x] = v7 if rng.random() < 0.93 else rng.randrange(7)", "            if mode7 in ('c', 'class'): r7[x] = v7 if rng.random() < keep else rng.randrange(7)")
f = f.replace("    C = []\n    for x in range(20):", "    if tight and rng.random() < 0.35:\n        x = rng.randrange(20)\n        if rng.random() < 0.5: hi[x] = rng.randrange(p5 // 5)\n        else: r7[x] = rng.randrange(7)\n    C = []\n    for x in range(20):")
assert f.count('tight') >= 9, f.count('tight')
open('t_z23.py', 'w').write(s[:a] + f + s[b:])
