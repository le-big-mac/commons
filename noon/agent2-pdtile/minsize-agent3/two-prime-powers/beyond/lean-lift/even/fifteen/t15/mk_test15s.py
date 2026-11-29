"""makes test15s.py from test15r.py: the one assertion "not heavy at 5: |N| <= 1036" tightened to 1034
(the first referee's offered replacement 2 at its second look), with a record of the largest |N| met there"""
s = open('test15r.py').read()
old = "(heavy5 or Ncnt <= 1036), (\"Proposition B'\", B, n, Ncnt)\n"
assert s.count(old) == 1
s = s.replace(old, "(heavy5 or Ncnt <= 1034), (\"Proposition B' with 1034\", B, n, Ncnt)\n    if not heavy5: bump('not_heavy5'); mx('max_N_not_heavy5', Ncnt); bump('N_1034_not_heavy5', Ncnt == 1034)\n")
open('test15s.py', 'w').write(s)
print('test15s.py written')
