import re
s = open('edit8.py', encoding='utf-8').read()
for m in re.finditer(r'"\*\*', s): print(m.start(), repr(s[m.start()-30:m.start()+50]))
