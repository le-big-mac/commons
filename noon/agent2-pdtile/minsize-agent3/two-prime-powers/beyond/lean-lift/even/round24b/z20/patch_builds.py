"""one-off edit: adds Fact 8 (b) to builds.py: the record's class of twenty (residues modulo 81 and modulo 5 of the planner's
climb25.py) with the residues modulo 7 of the multiset 'seven31850', on Z_2835; expected before the run: 31778."""
p = 'builds.py'; s = open(p).read()
old = "if __name__ == '__main__':\n"
new = ("# (6) the record's class (residues modulo 81 and 5 of (2)) with the residues modulo 7 of (2): no 25 in the modulus\n"
       "M['seven31778'] = ([zcnt.crt([x % 81, x % 5, x % 7], [81, 5, 7]) for x in M['seven31850'][0]], 2835, 31778)\n") + old
assert s.count(old) == 1; open(p, 'w').write(s.replace(old, new)); print('patched')
