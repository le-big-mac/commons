s = open('tables20.py').read()
old = "[((3, 3, 6) + (1,) * 8, 0)]"; assert s.count(old) == 1
s = s.replace(old, "[((6, 3, 3) + (1,) * 8, 0)]"); open('tables20.py', 'w').write(s)
