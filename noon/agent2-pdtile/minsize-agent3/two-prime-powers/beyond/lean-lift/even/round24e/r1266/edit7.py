s = open('chk1266.py').read()
old = 'print("every sum asserted")'
new = '''assert 56 * 584 + 400 * 84 == 66304 and 56 * 508 + 400 * 84 == 62048          # (10,2) with 292 and with 254 for the class of ten
assert 24 * 511 + 4 * 544 <= 14450 < 24 * 512 + 4 * 544                          # what the two top lists need of a union that is not large
assert 20 * 128 + 4 * 968 == 6432 and 64096 + 1330 == 65426 and 501954 - 492360 == 9594
print("every sum asserted")'''
assert s.count(old) == 1
open('chk1266.py', 'w').write(s.replace(old, new))
