s = open('assemble.py').read()
a = "    l = [x for x in text.split('\\n') if x.startswith('family ')]; assert len(l) == 1, l\n    return l[0]\n"
b = "    l = [x for x in text.split('\\n') if x.startswith('family ')]; assert len(l) == 1, l\n    return l[0].split('; with the structure aimed at')[0]\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
s = open('part3.md').read()
a = "(the line of each output that begins with \"family\", the program's own: the family, the modulus, the number of multisets and the cases found;"
b = "(the line of each output that begins with \"family\", the program's own, up to the cases found: the family, the modulus, the number of multisets and the cases, where `no5` stands for \"no pure signing at any level\";"
assert s.count(a) == 1; s = s.replace(a, b)
open('part3.md', 'w').write(s)
print('edit 22 made')
