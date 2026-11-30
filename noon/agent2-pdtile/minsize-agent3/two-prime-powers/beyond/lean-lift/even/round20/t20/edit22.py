p = 'test_n20.py'; s = open(p).read()
old = "print('no assertion failed; multisets with |N\\'| = 2178: %d' % ATT.get('2178', 0))"
assert s.count(old) == 1
s = s.replace(old, old + "\nprint('counts of the kinds met (added after the reports): %s' % dict(sorted(ATT.items())))")
open(p, 'w').write(s); print('the counts of kinds are printed now')
