# edit11.py : two corrections of formc26.py (run once)
p = 'formc26.py'
s = open(p, encoding='utf-8').read()
old = "rows23 = [(m, t['split']) for m in range(25, 39) for t in II_[m]['rows'] if ('b', 23) in t['takes']]\n"
new = ("rows23all = [(m, t['split']) for m in range(25, 39) for t in II_[m]['rows'] if ('b', 23) in t['takes']]\n"
       "rows23 = [(m, s) for m, s in rows23all if 1 not in s]      # with a class of one element b(23) stands only in a product with b(1) = 0\n"
       "print('rows in which my functions ask for b(23): %d; of these with a class of one element (the product is 0): %d: %s' % (\n"
       "    len(rows23all), len(rows23all) - len(rows23), [(m, sp(s)) for m, s in rows23all if 1 in s]))\n")
assert s.count(old) == 1
s = s.replace(old, new)
old = "rowsC23 = [(m, t['split']) for m in range(25, 39) for t in C[m]['rows'] if ('b', 23) in t['takes']]\n"
new = "rowsC23 = [(m, t['split']) for m in range(25, 39) for t in C[m]['rows'] if ('b', 23) in t['takes'] and 1 not in t['split']]\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "print('\\n=== form C: each lemma number at divisors prime to 3"
new = ("for nm, rr in (('R U(r) for every odd r from 5 to 23', range(5, 24, 2)), ('R U(r) for r = 15, ..., 23', range(15, 24, 2)), ('R U(17), ..., U(23)', range(17, 24, 2))):\n"
       "    v, e = build(inp, upto=38, start=18, osvariant='given13', keep_rows=False, check_exact=False, nu_over={r: inp['U'][r] for r in rr})\n"
       "    print('%s in the place of NU(r): shares %s; do not close: %s; X(m) as in form C: %s' % (\n"
       "        nm, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']], all(v[m]['X'] == C[m]['X'] for m in EV)))\n"
       "for r in (18, 20, 22, 24):\n"
       "    v, e = build(inp, upto=38, start=18, osvariant='given13', keep_rows=False, check_exact=False, np_over={r: jf[r]})\n"
       "    print('J formula for NP(%d) alone: shares %s; do not close: %s' % (r, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']]))\n"
       "print('\\n=== form C: each lemma number at divisors prime to 3")
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
