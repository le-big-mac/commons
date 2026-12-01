"""adds the mode named8 to test22b.py: the record's eleven pairs on Z_93555 with the residues modulo 243, 7 and 11 kept
and one pair of the class of eighteen moved, modulo 5, from a class of four into the class of six (list (8,4,4,4,2)) or
into another class of four (list (6,6,4,4,2)); P u P' stays a class of four of 5 and of 7.  Changes nothing else."""
p = 'test22b.py'
src = open(p, encoding='utf-8').read()
old = "    if MODE == 'named':\n"
assert src.count(old) == 1
new = '''    if MODE == 'named8':
        from collections import Counter as _C
        mods = (243, 5, 7, 11)
        res = [[b % m for m in mods] for b in REC_PAIRS]
        c3 = _C(r[0] % 3 for r in res)
        small = [k for k, r in enumerate(res) if c3[r[0] % 3] == 1]
        big = [k for k, r in enumerate(res) if c3[r[0] % 3] == 9]
        assert len(small) == 2 and len(big) == 9
        r_pp = res[small[0]][1]
        assert res[small[1]][1] == r_pp
        c5 = _C(r[1] for r in res)
        r_six = [r for r, v in c5.items() if v == 3][0]
        fours = [r for r, v in c5.items() if v == 2 and r != r_pp]
        best = {}
        for k in big:
            if res[k][1] not in fours:
                continue
            for target in [r_six] + [f for f in fours if f != res[k][1]]:
                new = [list(r) for r in res]
                new[k][1] = target
                pairs = [crt(r, list(mods))[0] for r in new]
                order = big + small
                B = []
                for kk in order:
                    B += [pairs[kk], pairs[kk]]
                pc = analyse(B, 93555, 'named8')
                i5, cls5, s5 = one_full_group(B, 93555, 5)
                if s5 not in best or pc['BAD'] > best[s5][0]:
                    best[s5] = (pc['BAD'], pc['T'], pc['S'], pc['W'], pc['NP'], pairs)
        for s5 in sorted(best):
            b = best[s5]
            print('NAMED8 list %s: the largest Bad minus F_0 among the variants: %d = %d + %d + %d + %d (T + S + W + N\\'); in all %d bad signings; pairs %s' % (s5, b[0], b[1], b[2], b[3], b[4], b[0] + 705432, b[5]))
            assert b[0] == b[1] + b[2] + b[3] + b[4]
    elif MODE == 'named':
'''
src = src.replace(old, new)
open(p, 'w', encoding='utf-8').write(src)
print('mode named8 added')
