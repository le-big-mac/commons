s = open('exc22.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old)); s = s.replace(old, new)
rep("        assert n17 <= 2 and n1320 <= 8 and n1311 <= 2, ('the numbers by form', A, n, n17, n1320, n1311)\n",
    "        assert n17 <= 2 and n1320 <= 8 and n1311 <= 2, ('the numbers by form', A, n, n17, n1320, n1311)\n"
    "        if n17:   # Statement 2 (P), q = 17: the structures ((6,1^16); 0) of 17 and (16,1^6) of 7 (fourth version)\n"
    "            assert cnt22.structure(A, 17, live[17][0]) == (((6,) + (1,) * 16,), 0), ('kind 17: the structure of 17', A, n)\n"
    "            assert cnt22.structure(A, 7, live[7][0]) == (((16, 1, 1, 1, 1, 1, 1),), 0), ('kind 17: the structure of 7', A, n)\n"
    "            st['multisets with signings of kind 17 (structures of 17 and 7 asserted)'] += 1\n")
rep("(third version: as the second, and:", "(fourth version: as the third, and the structures of 17 and 7 asserted where a signing of kind 17 exists; the third version is exc22.v3.py)\n(third version: as the second, and:")
open('exc22.py', 'w').write(s); print('patched 5')
