s = open('tables884.py').read()
old = "# (2)\n"
new = """# added after the report (the referee's E4 and its section 1): the second form of Theorem R884 (ii); what each lemma gives alone; what is missing
second = E + III + S_g + Nb
print('Theorem R884 (ii), second form (given Remark R1 of the table text: |N\\'| <= 2048 outside (4,4,4,4,4)): %d  (%d below 34434; %d in all)' % (second, 34434 - second, F0 + second)); assert second == 34016 and F0 + second == 218772
alone = (E + III + S_rules + N, E + III_old + S_rules + Nc, E + III_old + S_g + N, E + III_old + S_g + Nc - 800 + 976)
print('each lemma alone (with T18\\'s 816, the Rules\\' 1120, Lemma N20): Lemma P88+ %d; Lemma Q %d outside (4,4,4,4,4); Lemma G884 (ii) %d under it; (V4) without Remark N16\\': %d; the table text\\'s Theorem R884: %d' % (alone + (E + III + 1056 + N,))); assert alone == (34466, 34748, 34530, 34604) and E + III + 1056 + N == 34402
need = {(6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808, (10, 4, 2, 2, 2): 1904, (12, 2, 2, 2, 2): 1840}
print('for 33456 to be the number of the row (|S\\'| + |N\\'| <= 2288 outside (4,4,4,4,4)): |S\\'| at most %s under the six other heavy lists (2288 minus the bound for |N\\'|; with 1842 for (12,2,2,2,2): %d); outside the heavy lists |N\\'| <= %d beside |S\\'| <= 800' % ({k: 2288 - v for k, v in need.items()}, 2288 - 1842, 2288 - 800))
assert [2288 - v for v in need.values()] == [240, 360, 368, 480, 384, 448] and 448 + 1840 == 2288 and 72 + 2178 == 2250
# (2)
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "best = {'all': 0, 'X': 0, 'Y': 0, 'Z': 0, 'three sums differ': 0}; nconf = 0; where = None\n"
new = old + "orbit = {}   # added after the report (its change 3): the triples up to the order of the five classes\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "        for k in cnt: best[k] = max(best[k], cnt[k])\n"
new = old + "        orbit[tuple(sorted(zip(kX, kY, kZ)))] = cnt['all']\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "print('Lemma Q (3): %d triples of vectors (kX, kY, kZ), up to the order of the classes; the largest numbers"
new = "print('Lemma Q (3): a list of %d triples of vectors (kX, kY, kZ) that covers every triple (kZ in decreasing order, every kX; triples repeat in it); the largest numbers"
assert s.count(old) == 1; s = s.replace(old, new)
old = "assert best == {'all': 72, 'X': 32, 'Y': 32, 'Z': 8, 'three sums differ': 0}\n"
new = old + """ho = {}
for v in orbit.values(): ho[v] = ho.get(v, 0) + 1
print('Lemma Q (3): up to the order of the five classes the list has %d different triples; the values of the count with the numbers of triples: %s' % (len(orbit), sorted(ho.items())))
assert len(orbit) == 149 and sorted(ho.items()) == [(0, 145), (8, 1), (32, 2), (72, 1)]
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "print('Lemma P88+ by case:', case); assert max(case.values()) == 752 == P88p and case[(5, 3)] == 672\n"
new = old + """e1 = {'a class (7,1) or (5,2,1) at the lower or at the same level': 0, 'O_C empty (only kind (b); M <= 40 for every 3-split)': 8 * 40, 'C of 3-split (4,4) at the lower level (M <= 36)': 8 * 36, 'equal levels, an O empty': 8 * 40}
print('Remark P88++ (the referee\\'s E1) by case:', e1); assert list(e1.values()) == [0, 320, 288, 320]
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('tables884.py', 'w').write(s); print('edited tables884.py')
