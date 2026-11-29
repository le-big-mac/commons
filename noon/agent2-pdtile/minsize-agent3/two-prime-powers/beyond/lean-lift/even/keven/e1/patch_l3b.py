src = open('test_l3.py').read()
old = "        if share > bound or share > bound5: stat['fail'] += 1; print(\"FAIL bound\", L, D, d, share, bound)\n"
new = old + ("        cellsF = {b % d0 for b in F} | {0}; e = k - len(cellsF); pF = Fr(int((newF & ((vF - rF) % 2 == 0)).sum()), 1 << r)\n"
             "        stat['i_checked'] = stat.get('i_checked', 0) + 1; stat['i_e_pos'] = stat.get('i_e_pos', 0) + (e > 0 and pF > 0); stat['i_eq'] = stat.get('i_eq', 0) + (share > 0 and share == pF / 4 / 2**e)\n"
             "        if share > pF / 4 / 2**e: stat['fail'] += 1; print(\"FAIL (i)-inequality\", L, D, d, share, pF, e)\n")
assert old in src
open('test_l3.py', 'w').write(src.replace(old, new, 1))
