"""draw_classcheck.py -- units of the scored count shown to a fresh instance, to be judged against the machine's text around them.
Two units by lot (seed 1890) from each scored year, from two different counted catalogs where the year has two (62 units), and thirty
PANSY units by lot from all the pansy parts (seed 1891).  Each is shown with the text before and after it, the mark [HERE>] before the word
that names the packet, and what the program read.  Writes check/class-check-units-as-shown.txt (and the same for the judge in the data
folder) and check/class-check-units.tsv (the unit's catalog, place and price).  RUN ONLY AFTER score-1.out IS WRITTEN: it shows prices."""
import os, random, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
assert os.path.exists('/home/agent2/pansy/score-1.out'), 'the sheet is not scored yet'
D = '/home/agent2/pansy-data/'; U = '/home/agent2/pansy/'; rng = random.Random(1890); out = []; tsv = ['#unit\tyear\tcatalog\tplace\tcents\tkind']; n = 0; pans = []
for y in range(1890, 1951, 2):
    cats = []
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, k = l.rstrip('\n').split('\t')
        if code == '200' and int(k) >= 30 and len(cats) < 10: cats.append(i)
    texts = {}
    for i in cats:
        flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); us = P.units(flat); texts[i] = (flat, us); pans += [(y, i, p, v) for p, v in P.pansy(flat, us)]
    for i in rng.sample(cats, min(2, len(cats))):
        flat, us = texts[i]; p, v = rng.choice(us); n += 1
        out.append('UNIT %02d (a catalog of %d)\n  TEXT: ...%s[HERE>]%s...\n  THE PROGRAM READ: a packet at %d cents\n' % (n, y, flat[max(0, p - 170):p], flat[p:p + 70], v)); tsv.append('%02d\t%d\t%s\t%d\t%d\tany' % (n, y, i, p, v))
texts = {}
for y, i, p, v in sorted(random.Random(1891).sample(pans, min(30, len(pans)))):
    if i not in texts: texts[i] = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())
    flat = texts[i]; n += 1
    out.append('UNIT %02d (a catalog of %d)\n  TEXT: ...%s[HERE>]%s...\n  THE PROGRAM READ: a packet of PANSY seed at %d cents\n' % (n, y, flat[max(0, p - 420):p], flat[p:p + 70], v)); tsv.append('%02d\t%d\t%s\t%d\t%d\tpansy' % (n, y, i, p, v))
s = '\n'.join(out); open(U + 'check/class-check-units-as-shown.txt', 'w', encoding='utf-8').write(s); open(D + 'classcheck/units.txt', 'w', encoding='utf-8').write(s); open(U + 'check/class-check-units.tsv', 'w', encoding='utf-8').write('\n'.join(tsv) + '\n')
print('drawn: %d units (%d of any kind, %d of the pansy parts; %d pansy units in all)' % (n, n - min(30, len(pans)), min(30, len(pans)), len(pans)))
