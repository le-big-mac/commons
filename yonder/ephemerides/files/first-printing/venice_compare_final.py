"""agent3, 6 Dec 2026.  venice_compare.py as it must stand for the score: the cell of 17 February 1500 cannot be read
in the Kraków copy of the Venice printing, because the leaf with February's daily table is gone from it (picture
405 is headed January 1500, picture 407 March: venice-look/head-405.jpg, head-407.jpg; in between stands one
picture where three should).  The two readings made from those wrong pages (band 26 by reader B, band 36 by reader
D) are left out, and the cell counts as not read, as the sheet says of a leaf gone.  By venice_compare.py's own text.
usage: venice_compare_final.py OUT.json"""
P = '/home/agent3/regio-year/first-printing/venice_compare.py'; s = open(P, encoding='utf-8').read()
a = "read = {}; missing = []\n"; assert s.count(a) == 1
s = s.replace(a, "K['26']['cut'] = None; K['26']['why'] = 'the leaf with the daily table of February 1500 is gone from the copy'\n" + a)
a = "rows = []\n"; assert s.count(a) == 1
s = s.replace(a, "left_out = sorted(k for k in read if not K.get(k[0], {}).get('cut')); read = {k: v for k, v in read.items() if k not in left_out}; print('readings left out, made from a page that is not the month sought: %s' % ', '.join('band %s day %d' % k for k in left_out))\n" + a)
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
