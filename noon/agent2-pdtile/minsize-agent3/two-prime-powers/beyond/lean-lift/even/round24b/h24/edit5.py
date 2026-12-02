s = open('testh24.py').read()
a = "        else: raise SystemExit('family?')\n"
b = '''        elif FAM == 'walk':
            # the multiset of Statement 5 (d) (or its like on this modulus) with one to three elements moved
            B = list(B0)
            for _ in range(rng.randint(1, 3)):
                j = rng.randrange(24); r = rng.random(); m5 = 5 ** a5
                if r < 0.25: B[j] = rng.randrange(n)
                elif r < 0.5: B[j] = B[rng.randrange(24)]
                else:
                    x, y, z = B[j] % m5, B[j] % q7, B[j] % q11; r2 = rng.random()
                    if r2 < 0.5: x = rng.randrange(m5) if rng.random() < 0.5 else B[rng.randrange(24)] % m5
                    elif r2 < 0.75: y = rng.randrange(q7)
                    else: z = rng.randrange(q11)
                    B[j] = crt([x], [y], [z])[0]
            return sorted(B), None
        else: raise SystemExit('family?')
'''
assert s.count(a) == 1; s = s.replace(a, b)
a = "def gen():\n"
b = '''def top_multiset():
    while True:
        classes = five_part((((6, 4, 4, 4, 4),), (2,), 1), 2)
        if classes is not None: break
    return crt([x for c in classes for x in c], by_sizes(TOP7, 7), by_sizes(L11, 11))
B0 = top_multiset() if FAM == 'walk' else None
def gen():
'''
assert s.count(a) == 1; s = s.replace(a, b)
a = "print('family %s on Z_%d, seed %d:"
b = "if FAM == 'walk': print('the start of the walk: B0 = %s' % B0)\nprint('family %s on Z_%d, seed %d:"
assert s.count(a) == 1; s = s.replace(a, b)
open('testh24.py', 'w').write(s)
