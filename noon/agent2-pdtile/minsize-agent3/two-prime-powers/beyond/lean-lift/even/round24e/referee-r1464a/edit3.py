# one edit of refpairs.py: with a class of one element m_X = 0 (b(13) is not in my table)
p = 'refpairs.py'
s = open(p, encoding='utf-8').read()
old = "            mX = 1\n            for r in split:\n                mX *= B[r]\n"
new = "            mX = 1\n            for r in split:\n                mX *= B[r] if 1 not in split else 0\n"
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('edited')
