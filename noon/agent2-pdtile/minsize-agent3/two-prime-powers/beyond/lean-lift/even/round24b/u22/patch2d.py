s = open('exc22.py').read()
old = " four lists: |Exc| <= 290, 322, 394, 560 and |N'| + |Exc| <= 7812, 7456, 7636, 7688 for (10,4,4,2,2), (10,6,2,2,2),"
assert s.count(old) == 1
s = s.replace(old, " four lists: |Exc| <= 2, 2, 394, 560 and |N'| + |Exc| <= 7522, 7134, 7636, 7688 for (10,4,4,2,2), (10,6,2,2,2),")
open('exc22.py', 'w').write(s); print('patched 2d')
