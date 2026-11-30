p = 'part3.md'; s = open(p).read()
old = "@@OUT:test_rows20-built.out:200@@\n"
new = old + "\nIn the built run III is met in the rows with odd classes (12870 for (17,3), 10296 for (15,5), and so on), but **the column \"II other\" of every row with a class of odd size is 0 in all three runs: (R5) and the II part of (R6) are probed by no multiset of mine** (they are T18's rules with larger numbers; the rows that use them have room of at least 1848).\n"
assert old in s; s = s.replace(old, new)
old = "**Lemma N20 (c)'s 2076 is bounded from above only: the largest |N′| met outside the heavy groups is 1024**, so (c) is crude by about a factor of two, and nothing here says where between 1024 and 2076 the truth is."
new = "**Lemma N20 (c)'s 2076 is bounded from above only: the largest |N′| met outside the heavy groups is 1152 = 1024 + 128**, in one multiset built by hand (((4,4,4,4,2); 2) at level 2 of 5 and one full group (4,4,4,2,2,2,2) at 7, on Z_175: `built1152.py`, `built1152.out`); the runs, the climbs of the fourth among them, met 1024. So (c) is crude, and nothing here says where between 1152 and 2076 the truth is."
assert old in s; s = s.replace(old, new); open(p, 'w').write(s)
p = 'part0.md'; s = open(p).read()
old = "(the largest value met there is 1024)"; new = "(the largest value met there is 1152)"
assert old in s; open(p, 'w').write(s.replace(old, new))
p = 'part7.md'; s = open(p).read()
old = "(the 2076 is a plain sum; the truth may be near 1150)"; new = "(the 2076 is a plain sum; the largest value met is 1152)"
assert old in s; open(p, 'w').write(s.replace(old, new)); print('parts 0, 3, 7 edited')
