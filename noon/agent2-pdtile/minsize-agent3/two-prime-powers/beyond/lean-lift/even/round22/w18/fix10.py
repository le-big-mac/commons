s = open('edit8.py', encoding='utf-8').read()
old = 'by whose word "it fails" stood here as revised'
assert s.count(old) == 1
s = s.replace(old, 'by whose word \\"it fails\\" stood here as revised')
open('edit8.py', 'w', encoding='utf-8').write(s)
print('ok')
