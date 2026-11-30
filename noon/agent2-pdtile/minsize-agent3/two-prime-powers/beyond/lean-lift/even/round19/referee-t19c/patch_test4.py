s = open('test19.py').read()
a = '''    fixed_ex = None
    if kind == "g":'''
b = '''    fixed_ex = None
    if kind == "h":      # two full groups of 7 at one level: two classes at one level, each split into seven at the next
        k = rng.choice([12, 11, 10, 9, 8, 7])
        inner = rng.choice([s for s in [(k - 6, 1, 1, 1, 1, 1, 1), (k - 8, 3, 1, 1, 1, 1, 1) if k >= 11 else None,
                                        (k - 7, 2, 1, 1, 1, 1, 1) if k >= 9 else None] if s and s[0] >= s[1]])
        forced[7] = [(19 - k, k) if 19 - k >= k else (k, 19 - k), inner] if 19 - k < k else [(19 - k, k)]
        if rng.random() < 0.6:
            forced[3] = [(17, 1, 1)]
        if rng.random() < 0.5:
            forced[5] = [rng.choice([(15, 1, 1, 1, 1), (13, 3, 1, 1, 1)])]
        style[7] = "big"
    if kind == "g":'''
assert a in s
s = s.replace(a, b)
open('test19.py', 'w').write(s)
