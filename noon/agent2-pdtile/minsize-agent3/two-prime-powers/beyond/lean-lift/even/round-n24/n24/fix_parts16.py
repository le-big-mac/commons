"""one-off: assemble24.py: the block of rule E is quoted with its first six structures and its last line"""
s = open('assemble24.py').read()
old = "    if key == 'RULEE': return block('rule E (one full group', 15)"
new = "    if key == 'RULEE':\n        b = block('rule E (one full group', 15).split('\\n'); return '\\n'.join(b[:7] + ['   … (the other structures in tab24.out)'] + b[-1:])"
assert s.count(old) == 1; open('assemble24.py', 'w').write(s.replace(old, new)); print('ok')
