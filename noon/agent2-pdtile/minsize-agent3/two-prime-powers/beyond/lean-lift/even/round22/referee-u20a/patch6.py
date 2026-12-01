s = open("chk20.py").read()
old = "def gen_blocks(rnd):\n"
new = '''def gen_17(rnd):
    """the one structure of 17: (4,1^16), the class of four with one single element a full group (1^5) at 5, the sixteen
    single elements congruent modulo 5 (a signing of sum 12 bad at 85); the other primes structured or constant; a few residues changed"""
    n = rnd.choice([595, 1105, 935, 7735, 12155, 85])
    idx = list(range(20)); rnd.shuffle(idx); T = idx[:4]; S = idx[4:]
    r17 = [0] * 20; r5 = [0] * 20
    for j, i in enumerate(S): r17[i] = 1 + j
    c = rnd.randrange(5); oth = [x for x in range(5) if x != c]
    for i in S: r5[i] = c
    for j, i in enumerate(T): r5[i] = oth[j]
    mods = [5, 17]; res = [r5, r17]
    for q in (7, 11, 13):
        if n % q == 0:
            mods.append(q); res.append(resq(rnd, q, [T, S]) if rnd.random() < 0.7 else [rnd.randrange(q)] * 20)
    for _ in range(rnd.choice([0, 0, 1, 2])):
        t = rnd.randrange(len(mods)); i = rnd.randrange(20); res[t][i] = rnd.randrange(mods[t])
    return n, [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]

def gen_blocks(rnd):
'''
assert old in s; s = s.replace(old, new, 1)
old = '"two5": gen_two5, '
new = '"two5": gen_two5, "p17": gen_17, '
assert old in s; s = s.replace(old, new)
open("chk20.py", "w").write(s)
