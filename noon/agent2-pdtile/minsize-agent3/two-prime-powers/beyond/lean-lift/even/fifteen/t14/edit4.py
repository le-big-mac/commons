D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
p = D + 'parts/p0.md'; s = open(p).read()
a = "a search of my own (the first ten minutes) found 4044 bad signings on Z_135"; b = "a search of my own, made first as the brief asks, found 4044 bad signings on Z_135"
assert a in s; s = s.replace(a, b)
a = "written by one instance in about @@MINUTES@@ minutes and has been read by nobody"; b = "written by one instance (@@MINUTES@@ minutes from the time stamp of my brief file to the assembling of this text, searches and tests included) and has been read by nobody"
assert a in s; s = s.replace(a, b); open(p, 'w').write(s)
p = D + 'parts/p3.md'; s = open(p).read()
a = "**The statement taken from the proof of T12's Lemma N12**"
b = """**Lemma N14 structure by structure** (`test_cross.py`, on Z_1225 = 25·49: each of the structures of 5 that the lemma lists for N_5, with two forms of the outside elements, and three structures with N_5 empty, laid at level 2 of 5; each structure of 7 of the cases (A), (B), (C) at level 2 of 7; the two matched at random, half of the time so that the single elements of the group of 7 fall into one class of 5; by hash, a failure would be recounted exactly; asserted: |N_5| is the number of the lemma; N′ ≤ 34; if N_5 ≠ ∅ then N′ ≤ |N_5| + 2, with more than |N_5| only if fourteen equal signs are bad at 49; if N_5 = ∅ then N′ ≤ 30). The lines give, for every structure of 7, the largest N′ − |N_5| met beside a non-empty N_5 (0 for the nine structures of (C) in their eleven forms, 2 for (A) and (B)) and the largest N′ met beside an empty N_5:
@@CROSS@@

**The statement taken from the proof of T12's Lemma N12**"""
assert a in s; open(p, 'w').write(s.replace(a, b, 1))
a = D + 'assemble.py'; t = open(a).read()
old = "left = re.findall(r'@@\\w+@@', t)"
new = """t = t.replace('@@CROSS@@', '\\n'.join(block(x) for x in ['test-cross-81.out', 'test-cross-82.out', 'test-cross-83.out']))
for f in ['test-cross-81.out', 'test-cross-82.out', 'test-cross-83.out']: assert 'failures 0' in rd(f) and 'FAILURE' not in rd(f), f
left = re.findall(r'@@\\w+@@', t)"""
assert old in t; open(a, 'w').write(t.replace(old, new))
print('edited')
