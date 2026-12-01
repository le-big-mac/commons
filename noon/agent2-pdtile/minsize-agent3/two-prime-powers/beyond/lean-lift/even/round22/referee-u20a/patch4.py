s = open("chk20.py").read()
old = "def gen_blocks(rnd):\n"
new = '''BASE1001 = [
    [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286],
    [x % 1001 for x in [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]],
    [x % 1001 for x in [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]],
    [x % 1001 for x in [3500, 1330, 2573, 2205, 3145, 3860, 2485, 3145, 4165, 2310, 3920, 2065, 285, 2001, 3325, 142, 2275, 1429, 4725, 3290]],
]
AX5 = [x % 5 for x in [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]]
def gen_lift(rnd):
    """a multiset on Z_1001 with many signings of the kinds 11 and 13 (R16a's of Remark E20', A_X with two more elements,
    the author's two with |Exc| = 8), a few residues changed, with residues modulo 5 or 25 beside it: a list of H20 or another
    list, two live levels of 5, or A_X's own residues modulo 5 moved to level 2 with a first digit"""
    b = list(rnd.choice(BASE1001)); wb = BASE1001.index(b) if b in BASE1001 else 0
    for _ in range(rnd.choice([0, 0, 0, 1, 2])):
        i = rnd.randrange(20); q = rnd.choice([7, 11, 13])
        b[i] = crt([rnd.randrange(q) if c == q else b[i] % c for c in (7, 11, 13)], [7, 11, 13])
    u = rnd.random()
    if u < 0.35:
        sizes = list(rnd.choice(H20 + [(10,4,2,2,2), (12,2,2,2,2), (16,1,1,1,1), (14,3,1,1,1), (14,2,2,1,1)])); r5 = []
        for c, sz in enumerate(sizes): r5 += [c] * sz
        rnd.shuffle(r5); n = 5005; mods = [5, 1001]
    elif u < 0.7:
        r5, _ = res5(rnd, 2); rnd.shuffle(r5); n = 25025; mods = [25, 1001]
    else:
        d1 = rnd.choice([[0] * 20, [rnd.randrange(2) for _ in range(20)], [x % 5 for x in range(20)], [rnd.randrange(5) for _ in range(20)]])
        r5 = [a + 5 * c for a, c in zip(d1, AX5)]; n = 25025; mods = [25, 1001]
        if rnd.random() < 0.5: r5 = [c + 5 * a for a, c in zip(d1, AX5)]
    return n, [crt([r5[i], b[i]], mods) for i in range(20)]

def gen_blocks(rnd):
'''
assert old in s; s = s.replace(old, new, 1)
old = '"two5": gen_two5, '
new = '"two5": gen_two5, "lift": gen_lift, '
assert old in s; s = s.replace(old, new)
open("chk20.py", "w").write(s)
