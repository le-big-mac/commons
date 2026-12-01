p = 'rtest20.py'
s = open(p, encoding='utf-8').read()
a = "                elif mode == 'zq':\n                    A, n = zq(rnd); check20(A, n)\n"
assert s.count(a) == 1
b = a + """                elif mode == 'seed12':
                    # climbs for |Exc| from the first referee's multiset with |Exc| = 12 (from the text, part 3) and from its 2074
                    seeds = [(5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]),
                             (5005, [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288])]
                    n, A = seeds[0] if rnd.random() < 0.8 else seeds[1]
                    r0 = check20(A, n); top('seed: |Exc| of the seed', r0['exc'], (n, A, r0['np']))
                    bump('climbs'); climb(rnd, A, n, 120, OBJ['exc'])
"""
s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('edited 23')
