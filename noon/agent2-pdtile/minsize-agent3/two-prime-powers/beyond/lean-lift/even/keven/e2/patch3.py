s = open('counts_e2.py').read()
old = '        if m and "=" not in line: cnt'
new = '        if m and " on Z_" not in line: cnt'
assert old in s; open('counts_e2.py', 'w').write(s.replace(old, new))
s = open('extras_e2.py').read()
old = "             ([1, 1, 3, 3, 6, 6, 9, 9, 18, 18], 27), ([47, 145], 405)]:"
new = "             ([1, 1, 3, 3, 6, 6, 9, 9, 18, 18], 27), ([47, 145], 405), ([35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90], 105), ([1, 2], 3)]:"
assert old in s; open('extras_e2.py', 'w').write(s.replace(old, new)); print("ok")
