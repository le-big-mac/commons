def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part6.md', "(36; 78 or 102 on the second road)", "(36, 78, 102 on the roads U, N, U + N)")
rep('part6.md', "in the tests |O\\*(X)| met 38 for (6,2,2), 32 for (4,4,2), 16 for (8,2), 12 for (6,4) and smaller numbers than the statement's for the 3-splits with a class of odd size.",
    "in the tests |O\\*(X)| met 38 for (6,2,2) and 32 for (4,4,2) (the two 3-splits whose case numbers were met); the programs assert the statement's number for every class of ten they meet, but I did not record the largest |O\\*(X)| met for the other 3-splits.")
print('fixed')
