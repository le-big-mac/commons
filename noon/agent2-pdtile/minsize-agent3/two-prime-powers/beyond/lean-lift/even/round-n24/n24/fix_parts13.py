"""one-off: part0.md: the number of test families (test24.py has six, test24b.py adds one)"""
s = open('part0.md').read()
old = "the clauses asserted on random multisets of six families;"; new = "the clauses asserted on random multisets of seven families, with separate runs for Lemma E24 and Lemma F24;"
assert s.count(old) == 1; open('part0.md', 'w').write(s.replace(old, new)); print('ok')
