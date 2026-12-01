p = 'cb_n22c.py'
s = open(p).read()
old = "            note('7: one level, any sum', nall_, (n, D, gs))\n"
assert s.count(old) == 1
s = s.replace(old, old + "            if a != live[7][0]:\n                note('7: a level ABOVE the first live level, outside sum 0', nx, (n, D, gs))\n"
              "                note('7: a level ABOVE the first live level, any sum', nall_, (n, D, gs))\n")
f = open(p, 'w'); f.write(s); f.close()
print("edited 2")
