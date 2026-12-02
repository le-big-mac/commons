s = open('chk1266.py').read()
old = 'print("every sum asserted")'
new = '''assert 20 * 428 + 4 * 544 + 4 * 428 == 12448                                    # with T18's Remark N18' (ii), which the text does not use
assert 12576 + 28584 == 41160 and 13072 + 27368 == 40440 and 12208 + 27904 == 40112 and 11886 + 27126 == 39012          # N24 (b) without its two propositions
assert (28584 - 28552, 27904 - 27616, 27368 - 26984, 27126 - 27096) == (32, 288, 384, 30)
assert 52000 + 8640 + 3456 == 64096 and 25344 + 2048 + 8 + 1152 == 28552 and 7200 + 32 == 7232          # the pieces of the multiset of Remark B by first divisor
print("every sum asserted")'''
assert s.count(old) == 1
open('chk1266.py', 'w').write(s.replace(old, new))
