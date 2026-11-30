def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3.tpl', "(5) Lemma A⁺ (U10 by padding) is tested only through the bounds 4944 and 6·816; no program looks for a signing of ten elements without a least divisor.",
    "(5) Lemma A⁺ is tested through the bounds 4944 and 6·816, and its (U10) by one short run of `t_u10.py`, written last (ten elements on Z_35, Z_385, Z_455, Z_175, Z_245, Z_5005, Z_715, Z_1925: five pairs in the five classes modulo 5, or a full group (4,1^6) at 7 over (1,1,1,1,1) at 5; ASSERTED: for every signing of N′ the gcd of the divisors at which it is bad is one of them): @U10LINE@")
rep('part3.tpl', "`t_iii.py`, `t_pairs.py` (Lemmas A, A⁺ and the facts on the classes);", "`t_iii.py`, `t_pairs.py` (Lemmas A, A⁺ and the facts on the classes); `t_u10.py` ((U10) of Lemma A⁺);")
print('fixed')
