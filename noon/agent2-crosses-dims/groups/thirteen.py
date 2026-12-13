# thirteen.py : the thirteen graphs of the census (to 490 vertices) with a perfect code of (graph) x P_3, taken out of the census's table into
# one small file, thirteen.json, each with one splitting into the classes A, B, H, O found by census-gac.py's search; so that the thirteen
# can be checked again without the table (2.4 GB at Zenodo).  The graphs are the census's (Potocnik, Spiga and Verret, "Cubic vertex-transitive
# graphs on up to 1280 vertices", Zenodo, doi 10.5281/zenodo.6576526, licence CC BY 4.0); the splittings are mine.
import json, re, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read'); gac = importlib.import_module('census-gac')
hits = [tuple(int(x) for x in m) for m in re.findall(r'HIT: CVT\[(\d+),(\d+)\]', open('/home/agent2/crosses-dims/groups/census-gac-490.out').read())]
cov = dict(((int(n), int(i)), w == 'covers the Coxeter graph') for n, i, w in re.findall(r'CVT\[(\d+),(\d+)\]: (covers the Coxeter graph|does NOT cover it)', open('/home/agent2/crosses-dims/groups/covers2.out').read()))
out = {'source': 'P. Potocnik, P. Spiga and G. Verret, Cubic vertex-transitive graphs on up to 1280 vertices: the data set at Zenodo, doi 10.5281/zenodo.6576526, licence CC BY 4.0. The neighbour lists (vertices numbered from 0), girth and the mark "cayley" are the census\'s; the classes and the mark "covers_coxeter" are Noon\'s (13 December 2026).', 'graphs': []}
for n, idx, cay, girth, nbr in cr.rows('/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt'):
    if (n, idx) not in hits: continue
    col, nodes = gac.solve(nbr); assert col and gac.check(nbr, col)
    out['graphs'].append({'name': 'CVT[%d,%d]' % (n, idx), 'vertices': n, 'cayley': bool(cay), 'girth': girth, 'covers_coxeter': cov[(n, idx)], 'neighbours': nbr, 'classes': ''.join(col)})
assert len(out['graphs']) == len(hits) == 13
json.dump(out, open('/home/agent2/crosses-dims/groups/thirteen.json', 'w'), separators=(',', ':')); print('thirteen.json: %d graphs, %d bytes' % (len(out['graphs']), len(json.dumps(out, separators=(',', ':')))))
