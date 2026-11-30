# makes srchcold2.py from srchcold.py: every accepted state is sorted by its structure of 5, the largest test count of each
# structure is kept, and a state above the bound of its structure (34434 for (4,4,4,4,4); 34376 for the four other lists
# (Theorem R20 (iii)); 34232 and 34170 for (10,4,2,2,2) and (12,2,2,2,2), 34404 for every other, given T20's Lemma N20)
# is counted again exactly and printed.
s = open('srchcold.py').read()
old = "import famtest\n"
new = "import famtest\nimport row20\nLIM = {(4, 4, 4, 4, 4): 34434, (6, 4, 4, 4, 2): 34376, (6, 6, 4, 2, 2): 34376, (8, 4, 4, 2, 2): 34376, (8, 6, 2, 2, 2): 34376, (10, 4, 2, 2, 2): 34232, (12, 2, 2, 2, 2): 34170}\nBYKIND = {}\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "                if c > best: best = c\n"
new = '''                if c > best: best = c
                Bc = to_B(R); fg5 = row20.one_full_group(Bc, n, 5)
                k5 = fg5[1] if fg5 is not None else 'not one full group'
                if k5 not in LIM and k5 != 'not one full group': k5 = 'one full group, another list'
                if c > BYKIND.get(k5, 0): BYKIND[k5] = c
                if c > LIM.get(k5, 34404):
                    ex = rc.count_all(Bc, n)[0] - 184756
                    print("ABOVE THE BOUND OF ITS STRUCTURE OF 5 (%s): test %d, EXACT %d on Z_%d: %s" % (k5, c, ex, n, sorted(Bc)), flush=True)
'''
assert s.count(old) == 1; s = s.replace(old, new)
old = '''    ex_vals = sorted(set(seen_best.values()), reverse=True)
'''
new = '''    ex_vals = sorted(set(seen_best.values()), reverse=True)
    print("largest test count of an accepted state by the structure of 5:", sorted(BYKIND.items(), key=lambda t: -t[1]))
'''
assert s.count(old) == 1; s = s.replace(old, new)
s = s.replace("# srchcold.py -- srch20.py with a low temperature", "# srchcold2.py -- srchcold.py with the largest count by the structure of 5 (made by mk_cold2.py)\n# srchcold.py -- srch20.py with a low temperature")
open('srchcold2.py', 'w').write(s)
print("srchcold2.py written")
