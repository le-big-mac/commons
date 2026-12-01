s = open('assemble.py').read()
a = "    if not text.endswith('\\n'): text += '\\n'\n"
b = "    text = text.rstrip('\\n') + '\\n\\n'          # one empty line between the parts\n"
assert s.count(a) == 1, s.count(a); open('assemble.py', 'w').write(s.replace(a, b)); print('assemble.py: an empty line between the parts')
