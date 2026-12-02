s = open('verify_quotes.py').read()
a = " (E + 'round-n24/n24/tab24.out', \"number of structures under rule E: 22\"),\n]\n"
b = """ (E + 'round-n24/n24/tab24.out', "number of structures under rule E: 22"),
 (E + 'round-n24/n24/result.final.md', "30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 27256, 27144, 27096, 26984, 26696"),
 (E + 'round-n24/n24/result.final.md', "17440 = 15384 + 2056, two multisets"),
 (E + 'round22/u20/result.final.md', "one sign v on the four single elements of the first group, −v on its class of thirteen, one sign on the second group"),
]
for num in (15384, 14400, 14336, 13500, 13440, 12870, 10296, 9240, 8960, 8820, 8640, 8400): Q.append((E + 'round-n24/n24/tab24.out', ': %d' % num))
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "    if not insrc: bad += 1\n"
b = "    if not insrc: bad += 1\n    if not intext and not q.startswith(': ') and 'two multisets' not in q and 'one sign v on' not in q and 'rule E: 22' not in q and '197' not in q: print('   NOTE: not word for word in result.md')\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('verify_quotes.py', 'w').write(s)
print('edit 17 made')
