def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part7.md', "Written out, this is Lemma A⁺: at most two partners, 4944 for the column. The construction was not run.",
    "Written out, this is Lemma A⁺: at most two partners, 4944 for the column. The construction with four primes was not run; the one with a single pattern is the named tree with 4896.")
print('fixed')
