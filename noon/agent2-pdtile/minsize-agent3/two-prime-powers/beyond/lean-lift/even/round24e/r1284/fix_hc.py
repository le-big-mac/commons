s = open('hc.py').read()
old = "print('all assertions hold')"
assert s.count(old) == 1
new = """# the sums of Remark L and of part 6
assert 3187820 - 3186660 == 1160 and 3206110 - 3187820 == 18290 and 3187820 - F0 == 483664 and 3187812 - F0 == 483656 and 3186660 - F0 == 482504
assert 382536 + 65376 + 7200 + 27392 == 482504 and 382536 + 65376 + 7200 + 28552 == 483664
assert 7200 + 28552 == 35752 and 16400 + 30928 == 47328 and 16400 + 28552 == 44952 and 14608 + 28552 == 43160 and 8 * 144 == 1152
assert 382536 + 6 * 11180 + 16400 + 30928 == 496944 and 6 * 11180 == 67080 and 10988 + 192 == 11180
assert 382536 + 66912 + 16400 + 28552 == 494400 and 496776 - 483664 == 13112 and 66912 - 65376 == 1536
assert 7392 + 64 + 3504 + 48 == 11008 and 7392 + 64 + 3504 == 10960 and 7840 + 140 + 768 + 2240 == 10988 and 8400 + 576 + 1920 == 10896
print('all assertions hold')"""
open('hc.py', 'w').write(s.replace(old, new))
