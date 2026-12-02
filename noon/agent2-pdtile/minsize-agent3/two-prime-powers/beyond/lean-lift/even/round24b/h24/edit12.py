s = open('h24lib.py').read()
a = "    if NP > 16588: assert S == (((6, 4, 4, 4, 4),), (2,), 1), ('more than 16588', B, n)\n"
b = "    if NP > 16456: assert S == (((6, 4, 4, 4, 4),), (2,), 1), ('more than 16456', B, n)\n    if NP > 16252: assert S in ((((6, 4, 4, 4, 4),), (2,), 1), (((6, 6, 4, 4, 2),), (2,), 1), (((8, 4, 4, 4, 2),), (2,), 1)), ('more than 16252', B, n)\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('h24lib.py', 'w').write(s)
print('edit 12 made')
