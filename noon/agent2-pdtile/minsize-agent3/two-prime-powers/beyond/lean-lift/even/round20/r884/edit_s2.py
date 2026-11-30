s = open('test_s884.py').read()
old = """    # rand: pairs, residues from small palettes
"""
new = """    if fam == 'n7x':   # added for the third run: X u Y with N' of about 70 without the three structures (a full group (10,1^6) of 7 whose
        # class of ten with one single element is (7,1,1,1,1) modulo 5, the single elements in one class modulo 5), X u Z one group (4,2,2,2,2)
        n = 105; T = list(range(16)); rng.shuffle(T); big, sing = T[:10], T[10:]
        l7 = [0] * 20
        for t in big: l7[t] = 0
        for t, r in zip(sing, rng.sample(range(1, 7), 6)): l7[t] = r
        l5 = [0] * 20
        four = rng.sample(big, 4)
        for t, r in zip(four, (1, 2, 3, 4)): l5[t] = r
        for t, r in zip(ZI, (1, 2, 3, 4) if rng.random() < 0.7 else [rng.randrange(5) for _ in range(4)]): l5[t] = r
        for t in ZI: l7[t] = rng.randrange(7)
        # put the four elements with residues 1..4 into one class of eight (X or Y) where possible: exchange positions inside X u Y
        tgt = XI if rng.random() < 0.5 else YI; pos = dict((t, t) for t in range(20)); free = [t for t in tgt if t not in four]
        for t in four:
            if t not in tgt and free and rng.random() < 0.9:
                u = free.pop(); l5[t], l5[u] = l5[u], l5[t]; l7[t], l7[u] = l7[u], l7[t]
        return [crt([(3, R3[t]), (5, l5[t]), (7, l7[t])]) for t in range(20)], n
    # rand: pairs, residues from small palettes
"""
assert old in s; s = s.replace(old, new)
old = """        B, n = gen(rng.choice(['q444', 'three', 'rand'])); s, _ = check(B, n, 'climb'); cnt['climb'] = cnt.get('climb', 0) + 1"""
new = """        B, n = gen(rng.choice(['q444', 'three', 'rand'] if 'n7x' not in FAMS else ['n7x'])); s, _ = check(B, n, 'climb'); cnt['climb'] = cnt.get('climb', 0) + 1"""
assert old in s; s = s.replace(old, new)
open('test_s884.py', 'w').write(s)
print('edited')
