def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part3.tmpl.md', "{5^(k′)·7^j, 13^c·11^a} (±2): Statement 3 (IV); U20's (β)", "{5^(k′)·7^j, 13^c·11^a} (±2): Statement 3 (IV), (V); U20's (β)")
rep('part3.tmpl.md', "the exclusion of the two kinds in (IV) (c) (no multiset of mine has the structures of both);", "the exclusion of the two kinds in (IV) (c) and (V) (c) (no multiset of mine has the structures of both);")
rep('part4.md', "the head and the first hundred lines of `round22/u20/exc20.py`", "the head and the first part of `round22/u20/exc20.py`, to the place where the forms of the minimal divisors are asserted")
rep('part7.md', "(twelve seconds each by their argument, one after another: the files `trial-ten`, `trial-lp`, `trial-tpp`) ran beside two background runs,", "(twelve seconds each by their argument, one after another: the files `trial-ten`, `trial-lp`, `trial-tpp`), and one patch script before them, ran beside two background runs,")
print('text patched 16')
