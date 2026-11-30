def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part1.md', "*Given: Lemma T; Fact Q; (8.2), (8.4), (8.6); Lemma N;", "*Given: Lemma T; Fact Q; (G); (8.2), (8.3), (8.4), (8.6), (8.8); Lemma N;")
print('fixed')
