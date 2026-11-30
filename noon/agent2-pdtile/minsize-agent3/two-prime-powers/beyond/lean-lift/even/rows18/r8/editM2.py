p = 'met864.py'; t = open(p).read()
old = 'as returned "and 484 and 456 are not".)'; assert t.count(old) == 1
open(p, 'w').write(t.replace(old, "as returned 'and 484 and 456 are not'.)")); print('ok')
