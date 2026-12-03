# edit3fix.py -- edit3.py named a quotation in its expanded form; the source has the placeholder.
p = 'edit3.py'
s = open(p, encoding='utf-8').read()
old = 'The plan closes \\"With sa\'s Theorem B as returned: yes, at every even size up to 400\\": its column NP",\n'
new = 'The plan closes \\"@@QPLAN2@@\\": its column NP",\n'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
old = 'In the plan\'s words its table closes \\"With sa\'s Theorem B as returned: yes, at every even size up to 400\\": its column NP"),\n'
new = 'In the plan\'s words its table closes \\"@@QPLAN2@@\\": its column NP"),\n'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('done')
