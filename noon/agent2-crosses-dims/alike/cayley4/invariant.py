"""invariant.py LIST [TRIES] : a search for packings that a symmetry of the graph keeps.  If a packing of X in h layers is carried onto itself
by a symmetry sigma that fixes no point, its centres are whole cycles of sigma, and the question becomes one about the cycles: for
every cycle a and layer z, the centres among the cycles next to a in layer z (each counted as often as a point of a is joined to
it), the cycle a itself in layer z and the cycle a in the layers above and below must number exactly one.  That is a small problem
(as many unknowns as cycles times layers), given to the mixed-integer program (scipy's HiGHS).  A packing so found is spread out to
the whole graph and CHECKED FROM THE DEFINITION there.  The order of sigma must divide every layer's number of centres: for five
layers on n = 110 m points the numbers are 19m, 15m, 16m, 15m, 19m, so the order divides m.
For each graph of the list (lines "file <tab> line <tab> layers ..."): symmetries of each such order q (prime orders and, where m
allows, 4 and 6), several of each, found from the graph alone (tables.py); the first packing found is written to found/.
Finding none this way decides nothing: a packing need not have any symmetry."""
import json, math, random, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6, tables as T
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
DATA = '/home/agent2/cayley-census-data/s6/'; LIST = sys.argv[1]; TRIES = int(sys.argv[2]) if len(sys.argv) > 2 else 8; rng = random.Random(15122026)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
def quotient_search(nbr, sigma, h, limit=120.0):
    n = len(nbr); orb = [-1] * n; reps = []
    for s in range(n):
        if orb[s] >= 0: continue
        v = s
        while orb[v] < 0: orb[v] = len(reps); v = sigma[v]
        reps.append(s)
    C = len(reps); ix = lambda a, z: a * h + (z - 1); cnt = {}
    for a, s in enumerate(reps):
        for z in range(1, h + 1):
            r = ix(a, z)
            for u in [s] + list(nbr[s]): cnt[(r, ix(orb[u], z))] = cnt.get((r, ix(orb[u], z)), 0) + 1
            for y in (z - 1, z + 1):
                if 1 <= y <= h: cnt[(r, ix(a, y))] = cnt.get((r, ix(a, y)), 0) + 1
    rows, cols, vals = zip(*[(r, c, v) for (r, c), v in cnt.items()]); M = coo_matrix((np.array(vals, dtype=float), (rows, cols)), shape=(C * h, C * h)).tocsr()
    res = milp(np.zeros(C * h), constraints=LinearConstraint(M, 1, 1), integrality=np.ones(C * h), bounds=Bounds(np.zeros(C * h), np.ones(C * h)), options={'time_limit': limit})
    if res.status == 0:
        code = [(v, z) for v in range(n) for z in range(1, h + 1) if res.x[ix(orb[v], z)] > 0.5]; return 'yes', code, C
    return ('no' if res.status == 2 else 'undecided'), None, C
def element_of_order(gens, q, tries=600):
    n = len(gens[0]); g = list(range(n))
    for _ in range(tries):
        hgen = gens[rng.randrange(len(gens))]; g = [hgen[x] for x in g]; o, _ = T.order_of(g)
        if o % q == 0:
            r = T.power(g, o // q); o2, lens = T.order_of(r)
            if o2 == q and lens == {q}: return r
    return None
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; byfile = {}
for r in rows: byfile.setdefault(r[0], {}).setdefault(int(r[1]), []).append(int(r[2]))
t0 = time.time(); found = 0
for f in sorted(byfile, key=lambda x: int(x[len('quarticcay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            nbr = s6.neighbours(line); n = len(nbr); gens = T.generators(nbr); assert all(g is not None for g in gens)
            for h in byfile[f][no]:
                assert h == 5 and n % 110 == 0; m = n // 110; notes = []; got = None
                for q in [q for q in (2, 3, 4, 6, 9) if m % q == 0]:
                    seen = set(); res = {'yes': 0, 'no': 0, 'undecided': 0}
                    for trial in range(TRIES):
                        sigma = element_of_order(gens, q)
                        if sigma is None: break
                        key = tuple(sigma[:16])
                        if key in seen: continue
                        seen.add(key); ans, code, C = quotient_search(nbr, sigma, h); res[ans] += 1
                        if ans == 'yes':
                            assert check(nbr, h, code); got = (q, code); break
                    notes.append('order %d: %d symmetries tried (kept packings: %d, none: %d, not decided: %d)' % (q, len(seen), res['yes'], res['no'], res['undecided']))
                    if got: break
                if got:
                    found += 1; out = '%s.line-%d.h-%d.packing.json' % (f.replace('.s6', ''), no, h)
                    json.dump({'file': f, 'line': no, 'layers': h, 'points': n, 'neighbours': nbr, 'centres': got[1], 'kept by a symmetry of order': got[0]}, open('/home/agent2/cayley-census/found/' + out, 'w'))
                print('%s line %d, %d points, %d layers: %s (%s) (%.0f s)' % (f, no, n, h, 'A PERFECT PACKING, kept by a symmetry of order %d, checked from the definition on the whole graph; written to found/' % got[0] if got else 'no packing found that a symmetry keeps', '; '.join(notes), time.time() - t0), flush=True)
print('%s: %d graphs; with a packing found: %d (%.0f s)' % (LIST.split('/')[-1], len(rows), found, time.time() - t0), flush=True)
