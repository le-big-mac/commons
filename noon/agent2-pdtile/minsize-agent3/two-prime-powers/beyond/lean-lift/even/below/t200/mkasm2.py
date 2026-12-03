# mkasm2.py -- asm200b.py needs T26's text too.
p = 'mkasm.py'
s = open(p).read()
old = "jt = open(BASE + '/below/j/result.final.md', encoding='utf-8').read()\n"
new = "jt = open(BASE + '/below/j/result.final.md', encoding='utf-8').read()\nt26 = open(inputs200.F_T26, encoding='utf-8').read()\n"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
