s = open('uex_a.py', encoding='utf-8').read()
a = "    for k in byk:\n        byk[k].sort()\n"
b = "    for k in byk:\n        byk[k].sort()\n    nkeys = len(T)\n    del T\n"
assert s.count(a) == 1
s = s.replace(a, b)
c = "(RMAX, len(T), len(str(tot)), t1 - t0, t2 - t1)"
assert s.count(c) == 1
s = s.replace(c, "(RMAX, nkeys, len(str(tot)), t1 - t0, t2 - t1)")
open('uex_a.py', 'w', encoding='utf-8').write(s)
print('edited: 2 places')
