# edit5.py -- asm200.py: assert X°(m) > X*(m) at each of the 88 sizes (a sentence of the text says so).
p = 'asm200.py'
a = open(p).read()
old = "R['DIFFX'] = "
new = "assert all(int(C[m][3]) > int(S[m][3]) for m in EV) and all(S[r][2] == C[r][2] for r in range(19, 200, 2))\nR['DIFFX'] = "
assert a.count(old) == 1
open(p, 'w').write(a.replace(old, new))
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
old = "`edit1.py` to `edit4.py` (with `edit3fix.py`), `showdef.py`;"
new = "`edit1.py` to `edit5.py` (with `edit3fix.py`), `showdef.py`; `hashes.txt`;"
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('done')
