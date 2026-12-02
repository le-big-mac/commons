"""one-off: test24.py: one list of the family 'eleven' had twelve classes (a slip of typing: (6,6,3,1^9)); it is (7,6,3,1^8) now.  No run had used it."""
s = open('test24.py').read()
old = "(6, 6, 3) + (1,) * 8 + (1,)]"; new = "(7, 6, 3) + (1,) * 8]"
assert s.count(old) == 1; open('test24.py', 'w').write(s.replace(old, new))
