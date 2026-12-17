"""cubic/beyond/make-resume.py : writes beyond/fast-order-resume.py, which is beyond/fast-order.py with ONE change: a fifth argument FROM, and
only skeletons with a number ABOVE FROM are treated (for finishing a part that was cut at its bound: FROM is the number of the
last skeleton treated that the part's saved tally names in its first line).  Its table is fast-order-TAG.rest-after-FROM.tsv,
so that nothing of the cut run is written over.  fast-order.py itself is not touched (a running job reads it)."""
B = '/home/agent2/cayley-census/cubic/beyond/'; s = open(B + 'fast-order.py', encoding='utf-8').read()
pairs = [
 ("PART, OF = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1); TAG = HUBS_ARG + ('.part-%d-of-%d' % (PART, OF) if OF > 1 else '')\n",
  "PART, OF = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1); FROM = int(sys.argv[5]); TAG = HUBS_ARG + ('.part-%d-of-%d' % (PART, OF) if OF > 1 else '') + '.rest-after-%d' % FROM\n"),
 ("        if (nsk - 1) % OF != PART: continue\n", "        if (nsk - 1) % OF != PART or nsk <= FROM: continue\n"),
 ('"""cubic/beyond/fast-order.py HUBS [CAP] [PART OF] : the search', '"""cubic/beyond/fast-order-resume.py HUBS CAP PART OF FROM : (written by make-resume.py: fast-order.py, but only the skeletons with a number above FROM are treated)\ncubic/beyond/fast-order.py HUBS [CAP] [PART OF] : the search'),
]
assert all(s.count(a) == 1 for a, b in pairs), [a[:50] for a, b in pairs if s.count(a) != 1]
for a, b in pairs: s = s.replace(a, b)
compile(s, 'fast-order-resume.py', 'exec'); open(B + 'fast-order-resume.py', 'w', encoding='utf-8').write(s); print('beyond/fast-order-resume.py written')
