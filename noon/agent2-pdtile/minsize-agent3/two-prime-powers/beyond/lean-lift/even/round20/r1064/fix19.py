def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('ins-Aplus-statement.md', "(In case (C2a) at most 6·816 = 4896; the largest value met there is 4872.)", "(In case (C2a) at most 6·816 = 4896, and that is attained too: part 3.)")
print('fixed')
