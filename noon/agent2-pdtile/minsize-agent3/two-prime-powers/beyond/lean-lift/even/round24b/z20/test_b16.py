"""Z20, test of Lemma B: sixteen elements under H (i = 1) with three classes modulo 3 of sizes (6,6,4), on Z_(3*pk*other):
no signing of S'(C) has a witness at the split level.  Since 9 does not divide the modulus, that is |Z(C)| = 1872 (the
signings with three equal class sums, not 0).  The sixteen are drawn from two classes of at most six and two of at most
four modulo 5 (the fifth is not met), residues modulo 25 or 125 with the patterns (2,1,1,1,1) and (1,1,1,1,1) in the
classes of six, residues modulo 7, 11 or 13 in several styles.  Exact (zcnt); the program ASSERTS |Z(C)| = 1872.
Planted control (H broken): sixteen elements that meet five classes modulo 5; there |Z(C)| > 1872: the assertion can fail.
usage: test_b16.py SEED NUMBER"""
import sys, random
import zcnt
seed = int(sys.argv[1]); NUM = int(sys.argv[2]); rng = random.Random(seed)
S = zcnt.Signings(16)
def one(broken=False):
    pk = rng.choice((25, 25, 125)); other = rng.choice((1, 7, 7, 11, 13))
    sizes = rng.choice(((6, 6, 4, 0), (6, 6, 2, 2), (6, 5, 4, 1), (5, 5, 4, 2), (6, 4, 4, 2), (4, 4, 4, 4), (6, 6, 3, 1), (5, 5, 3, 3)))
    if broken: sizes = (8, 6, 2, 0)
    r5 = []
    for c, k in enumerate(sizes):
        if k >= 5 or (broken and c == 0):
            st = [0, 1, 2, 3, 4] + [0] * (k - 5) if rng.random() < 0.7 or broken else [rng.randrange(5) for _ in range(k)]
            if broken and c == 0: st = [1, 2, 3, 4, 0, 0, 0, 0]
        else:
            w = rng.choice(('same', 'pairs', 'random'))
            st = [rng.randrange(5)] * k if w == 'same' else ([0, 0, 1, 1])[:k] if w == 'pairs' else [rng.randrange(5) for _ in range(k)]
        r5 += [c + 5 * s for s in st]
    cls3 = [0] * 6 + [1] * 6 + [2] * 4
    if broken:      # the four single elements of the class of eight in the class of four; its four others two and two
        cls3 = [2, 2, 2, 2, 0, 0, 1, 1] + [0, 0, 0, 0, 1, 1, 1, 1]
    else: rng.shuffle(cls3)
    ro = [0] * 16 if other == 1 else [rng.randrange(other) for _ in range(16)] if rng.random() < 0.5 else [(t // 2) % other for t in rng.sample(range(16), 16)]
    C = [zcnt.crt([a, b, c], [3, pk, other]) for a, b, c in zip(cls3, r5, ro)]
    return C, 3 * pk * other
worst = 0
for it in range(NUM):
    C, n = one(); z = zcnt.analyse(C, n, S)['Z']; worst = max(worst, z)
    assert z == 1872, (C, n, z)
print('seed %d: %d multisets of sixteen elements under H with classes (6,6,4) modulo 3: |Z(C)| = 1872 for every one (asserted)' % (seed, NUM))
# planted control, H broken (the sixteen meet five classes modulo 5): each class of six (2,1,1,1,1), the class of four (0,1,1,1,1)
cls3 = [0] * 6 + [1] * 6 + [2] * 4; r5 = [0, 0, 1, 2, 3, 4, 0, 0, 1, 2, 3, 4, 1, 2, 3, 4]
C = [zcnt.crt([a, b], [3, 5]) for a, b in zip(cls3, r5)]; z = zcnt.analyse(C, 15, S)['Z']
print('planted control, H broken (five classes modulo 5 are met), %s on Z_15: |Z(C)| = %d (1872 + %d)' % (sorted(C), z, z - 1872))
assert z > 1872
