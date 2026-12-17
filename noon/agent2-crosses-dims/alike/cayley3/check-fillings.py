"""check-fillings.py CENSUS-FOLDER : checks every filling of fillings.tsv.xz FROM THE DEFINITION against the census's own graphs.

CENSUS-FOLDER holds the files cubiccay_<n>.s6 of P. Potocnik's "Cubic Cayley graphs on up to 5000 vertices" (Zenodo,
doi 10.5281/zenodo.15775470), unpacked: one graph a line, in sparse6.  They are not copied here; they are their author's.

A line of fillings.tsv.xz: file, line (counted from 1), points, how the filling was found, and the centres of the crosses in
layers 1, 2 and 3 (points numbered from 0 in the order of the sparse6 line).  A cross with its centre at point v of layer z
covers that cell, the cells of v's three neighbours in the same layer, and the cells of v in the layers next to z.  A filling
covers EVERY cell of the three layers EXACTLY ONCE.  For each line this program reads the graph from the census file with a
sparse6 reader written bit by bit, counts for every cell the crosses that cover it, and says how many fillings pass.  It also
takes one centre away from each filling and counts how many still pass (it must be none).
Plain Python 3 with its standard library; no other program of this study is used.  CC0."""
import lzma, os, sys
def decode(line):
    s = line.strip().decode('ascii'); assert s[0] == ':', 'not a sparse6 line'; c = [ord(ch) - 63 for ch in s[1:]]
    if c[0] <= 62: n = c[0]; data = c[1:]
    else: n = (c[1] << 12) | (c[2] << 6) | c[3]; data = c[4:]
    k = max(1, (n - 1).bit_length()); bits = [(y >> i) & 1 for y in data for i in (5, 4, 3, 2, 1, 0)]; v = 0; edges = []; i = 0
    while i + 1 + k <= len(bits):
        flag = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + k]: x = (x << 1) | t
        i += 1 + k
        if flag: v += 1
        if v >= n: break
        if x > v: v = x
        else: edges.append((x, v))
    return n, edges
def covered_once(nbr, layers):
    """layers: three lists of centres.  True if every cell (point, layer) is covered by exactly one cross."""
    n = len(nbr); count = [[0] * n for _ in range(3)]
    for z in range(3):
        for v in layers[z]:
            count[z][v] += 1
            for u in nbr[v]: count[z][u] += 1
            if z > 0: count[z - 1][v] += 1
            if z < 2: count[z + 1][v] += 1
    return all(x == 1 for row in count for x in row)
folder = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
rows = [l.split('\t') for l in lzma.open(os.path.join(here, 'fillings.tsv.xz'), 'rt', encoding='utf-8').read().split('\n') if l]
byfile = {}
for r in rows: byfile.setdefault(r[0], {})[int(r[1])] = r
ok = spoiled_ok = 0; sizes = {}
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    with open(os.path.join(folder, f), 'rb') as src:
        for no, raw in enumerate(src, 1):
            if no not in byfile[f]: continue
            r = byfile[f][no]; n, edges = decode(raw); nbr = [[] for _ in range(n)]
            for x, v in edges: nbr[x].append(v); nbr[v].append(x)
            assert n == int(r[2]) and all(len(set(x)) == 3 and i not in x for i, x in enumerate(nbr)), (f, no, 'not a simple graph with three neighbours at every point')
            layers = [[int(t) for t in r[4 + z].split()] for z in range(3)]
            if covered_once(nbr, layers): ok += 1; sizes[n] = sizes.get(n, 0) + 1
            if covered_once(nbr, [layers[0][1:], layers[1], layers[2]]): spoiled_ok += 1
print('%d fillings in the file; %d cover every cell of their three layers exactly once; with one centre taken away %d still do (it must be 0)' % (len(rows), ok, spoiled_ok))
print('by number of points: %s' % ', '.join('%d: %d' % kv for kv in sorted(sizes.items())))
