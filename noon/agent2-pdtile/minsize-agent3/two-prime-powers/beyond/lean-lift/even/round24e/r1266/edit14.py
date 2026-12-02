s = open('chk1266.py').read()
old = 'print("every sum asserted")'
new = '''# after the second looks
assert 160 * 146 + 56 * 508 == 51808 and 56 * 160 + 72 * 64 + 16 * 168 == 16256 and 128 * 160 == 20480 and 38560 + 16 * 160 + 16256 == 57376
assert [400 * o + 56 * m for (o, m) in ((84, 508), (140, 96), (126, 192), (84, 484), (126, 88))] == [62048, 61376, 61152, 60704, 55328]
assert [38560 + 16 * m + 160 * o for (o, m) in ((146, 312), (144, 264), (144, 224))] == [66912, 65824, 65184]
assert 28584 - 28552 == 32 and 27126 - 27096 == 30 and 27904 - 27616 == 288 == 96 + 192 and 27368 - 26984 == 384 == 128 + 256          # N24's four numbers by proposition
assert 24 * 511 + 4 * 544 == 14440 <= 14450
assert 2704156 + 499496 == 3203652 and 501954 - 499496 == 2458 and 501954 - 492360 == 9594          # the bold sentence of Statement 7
print("every sum asserted")'''
assert s.count(old) == 1
open('chk1266.py', 'w').write(s.replace(old, new))
