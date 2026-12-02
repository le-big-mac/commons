"""one-off edit of sptest.py and sptest2.py: 'dbl' is reported as the number of signings of S (all, not half) whose eta is taken twice"""
s = open('sptest.py').read()
a = "'dbl' + tag: int(dbl.sum()),"; b = "'dbl' + tag: 2 * int(dbl.sum()),"
assert s.count(a) == 1; s = s.replace(a, b); open('sptest.py', 'w').write(s)
t = open('sptest2.py').read()
a = "print('the referee\\'s numbers are met: |S| = 7202, |N\\'(A)| = 7200, two values of eta taken twice (asserted)')"
b = "print('the referee\\'s numbers are met: |S| = 7202, |N\\'(A)| = 7200, four signings of S share their eta with another (two values of eta taken twice) (asserted)')"
assert t.count(a) == 1; t = t.replace(a, b); open('sptest2.py', 'w').write(t)
print('done')
