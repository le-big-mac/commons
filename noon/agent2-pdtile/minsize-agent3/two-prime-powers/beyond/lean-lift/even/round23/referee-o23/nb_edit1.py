# NUM-B: one edit of my own test program: two more styles of residues modulo the other primes
p = 'nb_rows_test.py'
s = open(p).read()
old = """        style = rng.random()
        if style < 0.3:
"""
new = """        style = rng.random()
        if q in (5, 7, 11) and style < 0.45:
            # directed: (a) all of B heavy at q with the q - 1 single elements inside one class of 3 (so that signings bad at
            # 3^j0 * q exist when the parities allow), or (b) every class of 3 heavy at q by itself (signings of II inside N)
            col = [0] * 23
            starts = []
            pos = 0
            for size in sp:
                starts.append((pos, size))
                pos += size
            if rng.random() < 0.6:
                cands = [st for st in starts if st[1] >= q - 1]
                if cands:
                    st, size = rng.choice(cands)
                    for k, i in enumerate(rng.sample(range(st, st + size), q - 1)):
                        col[i] = k + 1
                else:
                    for k, i in enumerate(rng.sample(range(23), q - 1)):
                        col[i] = k + 1
            else:
                for st, size in starts:
                    if size >= q:
                        for k, i in enumerate(rng.sample(range(st, st + size), q - 1)):
                            col[i] = k + 1
                    elif size >= 2 and rng.random() < 0.5:
                        col[st] = rng.randrange(q)
            if rng.random() < 0.3:
                i = rng.randrange(23)
                col[i] = rng.randrange(q)
        elif style < 0.3:
"""
assert s.count(old) == 1
s = s.replace(old, new)
with open(p, 'w') as f:
    f.write(s)
print('edited')
