def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3.tpl', "(a) = W(A) met (484 = 492 − 8, 480); (b2) 112 of 136", "(a) = W(A) met (480, a multiset of s1; the brief's has 484 of 492); (b2) 112 of 136")
rep('part3.tpl', "(1) Lemma A on twenty elements for the 3-splits of the class of ten with classes of odd size (met with 0 or not at all): these are probed by `t_pairs.py` only, and there (5,4,1), (6,3,1), (8,1,1) met no pair in case (C2b).",
    "(1) Lemma A on twenty elements for the 3-splits of the class of ten with classes of odd size (met with 0 or not at all): these are probed by `t_pairs.py` only, and there some of them met no pair in case (C2b) (the table); case (C2a) with the 3-split (4,1,1) of the class of six was met only with 0.")
print('fixed')
