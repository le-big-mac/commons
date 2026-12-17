"""cubic/high/mult-list.py LIST OUT [PART OF] : for the graphs of a list, the multiplicities of the three needed numbers -1 - sqrt 2, -1 and
-1 + sqrt 2 among the eigenvalues (floating point, within 1e-6).  OUT gets a line a graph: file, line, the three multiplicities."""
import math, sys
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
DATA = '/home/agent2/cayley-census-data/s6-cubic/'; LIST, OUT = sys.argv[1], sys.argv[2]; PART, OF = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1)
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; rows = [r for k, r in enumerate(rows) if k % OF == PART]; byfile = {}
for r in rows: byfile.setdefault(r[0], set()).add(int(r[1]))
out = open(OUT, 'w', encoding='utf-8')
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            ev = np.linalg.eigvalsh(s6.adjacency(line)); m = [int(np.sum(np.abs(ev - x) < 1e-6)) for x in (-1 - math.sqrt(2), -1.0, -1 + math.sqrt(2))]
            out.write('%s\t%d\t%d\t%d\t%d\n' % (f, no, m[0], m[1], m[2])); out.flush()
out.close()
