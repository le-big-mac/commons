s = open('testr16.py').read()
a = "rng.choice(((4, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, 2), (3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (4, 4, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2))), 7, rng, 16) if True else None)"
b = "rng.choice(((4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (4, 4, 2, 2, 2, 2))), 7, rng, 16))"
assert s.count(a) == 1; s = s.replace(a, b)
a = "Families: few classes modulo each prime\n(half in pairs); one full group of 7 with even sizes ((4,2^6), or (2^7) and two more); 11 with ((6,1^10); 0)."
b = "Families: few classes modulo each prime\n(half in pairs); 7 with (4,2^6), (3,3,2^5), (10,1^6), (8,3,1^5), (6,5,1^5) or (4,4,2^4); 11 with ((6,1^10); 0); 13 with ((4,1^12); 0)."
assert s.count(a) == 1; s = s.replace(a, b)
open('testr16.py', 'w').write(s); print('testr16.py corrected')
