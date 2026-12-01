"""adds the mode nbr to test22b.py: neighbours of the record on Z_93555 (one or two of its eleven pairs get a new residue
modulo 243 (in the same class modulo 3), 5, 7 or 11; in one case of five one pair is broken: one of its two elements
gets a new residue modulo 5 or 7).  Changes nothing else."""
p = 'test22b.py'
src = open(p, encoding='utf-8').read()
old = "    if MODE == 'named8':\n"
assert src.count(old) == 1
new = '''    if MODE == 'nbr':
        from collections import Counter as _C
        mods = (243, 5, 7, 11)
        res = [[b % m for m in mods] for b in REC_PAIRS]
        c3 = _C(r[0] % 3 for r in res)
        small = [k for k, r in enumerate(res) if c3[r[0] % 3] == 1]
        big = [k for k, r in enumerate(res) if c3[r[0] % 3] == 9]
        order = big + small
        while time.time() - T0 < SECS:
            new = [list(r) for r in res]
            for _ in range(rng.choice([1, 1, 2])):
                k = rng.randrange(11)
                j = rng.randrange(4)
                if j == 0:
                    new[k][0] = (new[k][0] % 3) + 3 * rng.randrange(81)
                else:
                    new[k][j] = rng.randrange(mods[j])
            el = []
            for kk in order:
                el += [list(new[kk]), list(new[kk])]
            tag = 'nbr'
            if rng.random() < 0.2:
                e_ = rng.randrange(22)
                j = rng.choice([1, 2])
                el[e_][j] = rng.randrange(mods[j])
                tag = 'nbr/broken'
            B = [crt(r, list(mods))[0] for r in el]
            j0, parts = lib22.split3(B, 93555)
            if j0 != 1 or [len(q) for q in parts] != [18, 2, 2]:
                STAT['skipped (not first split (18,2,2))'] += 1
                continue
            analyse(B, 93555, tag)
    elif MODE == 'named8':
'''
src = src.replace(old, new)
open(p, 'w', encoding='utf-8').write(src)
print('mode nbr added')
