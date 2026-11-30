# one-off edit of t_s.py: two more named multisets (met by the run heavy-31)
t = open('t_s.py').read()
old = "                         ('search s1', 525, [100, 100, 160, 160, 174, 174, 205, 205, 215, 215, 312, 312, 348, 348, 351, 351, 395, 395, 399, 399])]:\n"
new = "                         ('search s1', 525, [100, 100, 160, 160, 174, 174, 205, 205, 215, 215, 312, 312, 348, 348, 351, 351, 395, 395, 399, 399]),\n                         ('run heavy-31: the largest kind (b2)', 735, [49, 49, 98, 98, 147, 147, 196, 196, 392, 392, 490, 490, 588, 588, 588, 588, 588, 588, 588, 588]),\n                         ('run heavy-31: the largest S\\' under (4,4,4,4,4)', 1155, HV4)]:\n"
assert t.count(old) == 1; t = t.replace(old, new)
import re
m = re.search(r"largest S'             met, \(4, 4, 4, 4, 4\)\s+:\s+\d+\s+on Z_1155 (\[[^\]]+\])", open('t_s-heavy-31.out').read())
old = "    if kind == 'named':\n"
new = "    if kind == 'named':\n        HV4 = %s\n" % m.group(1)
assert t.count(old) == 1; t = t.replace(old, new)
open('t_s.py', 'w').write(t); print('edit made', m.group(1))
