"""tables-run.py LIST OUT : the lemma's test, table by table, on the graphs of a list (lines "file <tab> line <tab> layers ...").
For each graph: symmetries are found from the graph (tables.py); for a symmetry rho of prime order p that fixes no point, the needed
numbers that the lemma asks of the table B_1 of rho are looked for among B_1's eigenvalues:
   3 layers, n = 23 m, p = 23 (if 23 does not divide m): -1, -1 + sqrt 2, -1 - sqrt 2;
   4 layers, n = 29 m, p = 29 (if 29 does not divide m): the four numbers -1 - 2 cos(i pi/5);
   5 layers, n = 110 m: p = 11: -1, -1 + sqrt 3, -1 - sqrt 3;  p = 5 (if 5 does not divide m): -1  [the form for five layers is new
   and nobody has read it; see mult.py].
Several symmetries of each order are tried (powers of products of generators drawn at random; different ones may give different
tables).  A graph is EXCLUDED when some table lacks a number that the lemma asks of it.  Writes the graphs not excluded to OUT."""
import math, random, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6, tables as T
DATA = '/home/agent2/cayley-census-data/s6/'; LIST, OUT = sys.argv[1], sys.argv[2]; rng = random.Random(20261215)
def asks(n, h):
    if h == 3: m = n // 23; return [(23, [-1.0, -1 + 2 ** 0.5, -1 - 2 ** 0.5])] if m % 23 else []
    if h == 4: m = n // 29; return [(29, [-1 - 2 * math.cos(i * math.pi / 5) for i in range(1, 5)])] if m % 29 else []
    m = n // 110; return [(11, [-1.0, -1 + 3 ** 0.5, -1 - 3 ** 0.5])] + ([(5, [-1.0])] if m % 5 else [])
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; byfile = {}
for r in rows: byfile.setdefault(r[0], {}).setdefault(int(r[1]), []).append(int(r[2]))
left = []; t0 = time.time(); excluded = 0
for f in sorted(byfile, key=lambda x: int(x[len('quarticcay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            nbr = s6.neighbours(line); n = len(nbr); gens = T.generators(nbr); assert all(g is not None for g in gens), 'no symmetry found that takes point 0 to a neighbour'
            for h in byfile[f][no]:
                notes = []; out = False
                for p, numbers in asks(n, h):
                    seen = set()
                    for trial in range(6):
                        rho, lens = T.element_of_order(gens, p, rng)
                        if rho is None: notes.append('no symmetry of order %d found' % p); break
                        assert lens == {p}, 'a symmetry of order %d that fixes a point' % p
                        key = tuple(rho[:12])
                        if key in seen: continue
                        seen.add(key); res = T.in_table(T.table(nbr, rho, p), numbers)
                        if not all(res): out = True; notes.append('a table of order %d lacks %s' % (p, [round(x, 3) for x, ok in zip(numbers, res) if not ok])); break
                    else: notes.append('%d tables of order %d have what is asked' % (len(seen), p))
                    if out: break
                excluded += out
                if not out: left.append((f, no, h))
                print('%s line %d, %d points, %d layers: %s (%s)' % (f, no, n, h, 'EXCLUDED' if out else 'not excluded', '; '.join(notes)), flush=True)
open(OUT, 'w', encoding='utf-8').write(''.join('%s\t%d\t%d\n' % t for t in left))
print('%s: %d graphs; excluded by a table: %d; not excluded: %d (%.0f s)' % (LIST.split('/')[-1], len(rows), excluded, len(left), time.time() - t0), flush=True)
