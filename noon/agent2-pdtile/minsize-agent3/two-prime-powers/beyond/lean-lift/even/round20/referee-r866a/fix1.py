p = 'chk.py'
s = open(p).read()
old = "            met('(6,2) sum 0 at some v with j_C <= v < b', a['zge'](j) - 0 if b > j else 0)\n"
new = "            met('(6,2) sum 0 at some v with j_C <= v < b', int(((a['sums'] == 0) & (((a['vmask'] >> j) & ((1 << (b - j)) - 1)) != 0)).sum()) if b > j else 0)\n"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print("replaced 1")
