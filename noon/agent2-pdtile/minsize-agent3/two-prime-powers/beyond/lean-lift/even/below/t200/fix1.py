# fix1.py -- two repairs of my own files: the log of what is taken of the "Given" (os(15) of the rule was listed), and a line of test 2.
p = 'core200.py'
s = open(p).read()
old = "        res[('os', r)] = bestos\n        took_given |= took\n"
new = "        res[('os', r)] = bestos\n        took_given |= {(k, t) for k, t in took if not (k == 'os' and t > 13)}\n"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
p = 'tests200.py'
s = open(p).read()
old = "print('test 2: largest row at 24 by the Rules with T24\\'s \"Given\":', max((tab[sp][0][4], sp) for sp in tab))\n"
new = "print('test 2: largest row at 24 with (R6\\'\\') beside (R6) and T24\\'s \"Given\":', max((Bf.even_pieces(sp, H, Sw(opt))[5], sp) for sp in tab))\n"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print('done')
