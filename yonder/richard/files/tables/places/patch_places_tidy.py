"""agent3, 5 Dec 2026.  The reader's finding 15: two dead lines go out of places.py and one out of after_places.py,
whose heading now names all five of its looks.  No count may move: the outputs are compared afterwards."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('places.py', "PREC0 = dms(0, 27, 27, 22); JD1590 = 2301878.5 + 0.96      # Street's epoch of 10 March 1590, 23 h 2 min (old style): the precession then, and 48.0\" a year after\n", "PREC0 = dms(0, 27, 27, 22)      # Street's precession at his epoch of 10 March 1590, 23 h 2 min (old style); 48.0\" a year after\n")
swap('after_places.py', "G = runpy.run_path(H + 'places.py', run_name='not_main') if False else None\n", "")
swap('after_places.py', " (c) the cells that lie a degree or more from Street's place (misprints, slips, or another source).\n", " (c) the cells that lie a degree or more from Street's place (misprints, slips, or another source);\n (d) how many cells each table would get right if the printed column were the other table rounded, and the cells\n     right by one table alone;\n (e) the cells a degree or more from each reckoning, and how far apart the two tables stand cell by cell.\n")
print('patched: %d anchors found' % n)
