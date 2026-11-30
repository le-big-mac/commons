def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('st9.md', "(The brief's multiset of this row has 33966 = 26334 + 5184 + 512 + 1936 by my count: part 3.)", "(The brief's multiset of this row has 33966 = 26334 + 5184 + 544 + 1904 by my count, with |O\\*(X)| = 144 and W(A) = 544: part 3.)")
print('fixed')
