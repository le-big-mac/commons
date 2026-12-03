# edit6.py -- the estimate of (f')2b in fprime_test.py is the refined one of p3-circ.out
p = 'fprime_test.py'
s = open(p).read()
old = '''"(f')2b": Fr(244136, 10**6)}'''
new = '''"(f')2b": Fr(76865, 10**6)}'''
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print('edited fprime_test.py')
