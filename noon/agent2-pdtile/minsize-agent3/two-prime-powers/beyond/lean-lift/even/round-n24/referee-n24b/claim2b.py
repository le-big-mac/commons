# Referee n24b: my own claim (i): for a heavy B that is one full group at the first level of 7 with a class of two
# and classes of at most six elements, every signing bad at 5 e'' (e'' > 1 prime to 15) and not at 5 lies in A(B).
# Multisets laid as in structb.py (part T): D with Q spread over the classes of 7, the others in pairs.
import random, sys
import cntb, buildb
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 31)
MINE = {(12,4,4,2,2): 28552, (12,6,2,2,2): 27096, (14,4,2,2,2): 27768, (16,2,2,2,2): 27200}
ntr = 0; nfull = 0; nt2 = 0; nt2full = 0; best = {}
for trial in range(1600):
    lst = rng.choice(list(MINE))
    first = []
    for k, s in enumerate(lst):
        first += [k] * s
    r25 = buildb.second_digits(first, {0: buildb.SPLIT[lst[0]]}, rng)
    D = [j for j in range(24) if first[j] == 0]
    Q = [j for j in range(24) if first[j] == 4]
    r7 = [0] * 24
    if lst[0] == 12:
        cls = [1,1,2,2,3,3,4,4,5,5,6,6]
    elif lst[0] == 14:
        cls = [0,0,1,1,2,2,3,3,4,4,5,5,6,6]
    else:
        cls = rng.choice([[0,0,1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1,2,2,3,3,4,4,5,5,6,6,1,1]])
    rng.shuffle(cls)
    for j, c in zip(D, cls):
        r7[j] = c
    for k in (1, 2, 3):
        idx = [j for j in range(24) if first[j] == k]
        for a in range(0, len(idx), 2):
            c = rng.randrange(1, 7) if rng.random() < 0.8 else 0
            r7[idx[a]] = c; r7[idx[a + 1]] = c
    r11 = buildb.classes(buildb.R11, 11, rng) if rng.random() < 0.6 else [rng.randrange(rng.choice([1, 2, 3])) for _ in range(24)]
    B, n = buildb.combine([r25, r7, r11], [25, 7, 11])
    sz = sorted([r7.count(c) for c in range(7)], reverse=True)
    full = sz[-1] == 2 and sz[0] <= 6
    r = buildb.parts(B, n, 1)
    ntr += 1
    assert r['Nprime'] <= MINE[lst], (lst, B, r)
    if r['t2'] > 0:
        nt2 += 1
    if full:
        nfull += 1
        if r['t2'] > 0:
            nt2full += 1
        assert r['t2_not_a'] == 0, (lst, sz, B, r)
    best[lst] = max(best.get(lst, 0), r['Nprime'])
print('claim (i):', ntr, 'multisets on Z_1925 laid for T″;', nt2, 'with a signing bad at 5e″ and not at 5;', nfull,
      'of all are one full group at 7 with a class of two and classes of at most six, and', nt2full,
      'of these have such a signing; asserted for these: every such signing lies in A(B); asserted for all: N′ at most 28552, 27096, 27768, 27200: no assertion failed; largest N′ met:',
      {buildb.fmt(k): v for k, v in best.items()})
