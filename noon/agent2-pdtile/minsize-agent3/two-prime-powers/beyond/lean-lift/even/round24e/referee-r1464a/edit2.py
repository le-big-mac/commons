# one edit of refconst.py: a class of one element gives m_X = 0 (b(13) is not needed)
p = 'refconst.py'
s = open(p, encoding='utf-8').read()
old = "    m = 1\n    for r in split:\n        m *= b[r]\n    plain[split]"
new = "    m = 1\n    for r in split:\n        m *= b[r] if 1 not in split else 0\n    plain[split]"
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
