s = open('assemble.py').read()
a = "            if '|' in key:\n"
b = "            if '|' in key and key.split('|', 1)[0].endswith('.out'):\n"
assert s.count(a) == 1; open('assemble.py', 'w').write(s.replace(a, b)); print('assemble.py corrected')
