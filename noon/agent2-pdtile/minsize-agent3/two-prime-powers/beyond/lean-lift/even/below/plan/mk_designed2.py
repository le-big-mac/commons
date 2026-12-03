# test_designed2.py: the same program with designs that have one odd class and signings in II (for (R6) with X odd)
import re
s = open('test_designed.py').read()
a = s.index("designs = {"); e = s.index("}\n", a) + 2
new = '''designs = {
  "(10,5,2) one odd class": [[1, 1, 1, 1, 1], [2, 0, 0, 0, 0], [2, 2, 2, 2, 2]],
  "(10,7,2) one odd class": [[3, 1, 1, 1, 1], [2, 0, 0, 0, 0], [2, 2, 2, 2, 2]],
  "(10,5,4) one odd class": [[1, 1, 1, 1, 1], [4, 0, 0, 0, 0], [2, 2, 2, 2, 2]],
  "(8,5,4) one odd class": [[1, 1, 1, 1, 1], [4, 0, 0, 0, 0], [0, 2, 2, 2, 2]],
  "(10,10,5) one odd class": [[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [2, 2, 2, 2, 2]],
}
'''
s = s[:a] + new + s[e:]
# b(25) is not an exact input: leave the comparisons with b(m) and with rows out when m > 23
s = s.replace("    if m % 2:\n        chk(\"N, against NU(m)\"", "    if m % 2 and m <= 23:\n        chk(\"N, against NU(m)\"")
assert "m <= 23" in s
open('test_designed2.py', 'w').write(s); print("written")
