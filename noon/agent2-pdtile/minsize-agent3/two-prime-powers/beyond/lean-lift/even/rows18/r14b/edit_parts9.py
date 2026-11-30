s = open('part1.md').read()
a = "by Lemma N18 (c), (d) the latter means |N_5(B) \\ F_0| > 256"
b = "by Lemma N18 (c), (d), |N′(B)| > 288 means |N_5(B) \\ F_0| > 256"
assert a in s; s = s.replace(a, b, 1); open('part1.md', 'w').write(s)
t = open('part2.md').read()
a = "*A step used three times.*"; assert a in t; t = t.replace(a, "*A step used below.*", 1); open('part2.md', 'w').write(t)
p = open('part3.md').read()
a = "NOT asserted by any program: Lemma U (2), (3) for a class of fourteen that never splits on the modulus or has 3-split (13,1), (12,1,1) (not built; see the list of 3-splits in the outputs);"
b = "NOT asserted by any program: Lemma U (2), (3) for a class of fourteen that never splits on the modulus or has 3-split (13,1) (none was built; the 3-splits of the classes of fourteen that were built are listed, with their numbers, in the third line of each output);"
assert a in p; p = p.replace(a, b, 1)
a = "the moduli, thirty of them from Z_135 to Z_110565, are in the third and fourth lines of the files)"
b = "the moduli, thirty of them from Z_135 to Z_110565, are in the fourth line of each file)"
assert a in p; p = p.replace(a, b, 1)
open('part3.md', 'w').write(p); print('ok')
