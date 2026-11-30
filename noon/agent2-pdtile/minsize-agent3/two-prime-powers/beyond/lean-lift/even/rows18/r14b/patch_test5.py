s = open('test_r14b.py').read()
a = "    if nN <= 288: assert tot <= 6006 + 2976, ('Theorem 3', tot)\n"
b = '''    if nN <= 288: assert tot <= 6006 + 2976, ('Theorem 3', tot)
    assert nS <= 272, 'T18 (R4): |S\\'| <= 272'
    if splitC not in ((10, 2, 2), (9, 5)):
        assert nV <= 570
        if Kc2: assert tot <= 8966, ("Addendum 2'", tot)
        if nN <= 426: assert tot <= 8984, ('Theorem 3 (3)', tot)
        if Kc2: mx('bad outside F_0 under (K0)(ii), 3-split of C neither (10,2,2) nor (9,5)', tot)
'''
assert a in s; s = s.replace(a, b, 1)
open('test_r14b.py', 'w').write(s); print('patched 5')
