"""cubic/pack-fillings.py : ONE CHECKED FILLING for every filled graph of the list with three neighbours, packed small for the public
folder: public/fillings.tsv.xz, a line a graph:
      file <tab> line <tab> points <tab> the way it was found <tab> centres of layer 1 <tab> of layer 2 <tab> of layer 3
(the centres as numbers divided by blanks; the points numbered from 0 in the order of the census's own sparse6 line).
The graphs: the filled ones of tally (filled.tsv, up to 2016 points) and of high/with-recount/tally.tsv (above).  The filling of
each is taken from the first of these folders that has one: found/ (the solver), found-colour/ (my search by colours),
found-alpha/ and found-alpha2/ (the search by letters), found-pullback/ (a covering map and the Coxeter graph's filling, for the
three graphs that my searches left undecided), found-recount/ (the blind recount's own).  Before a line is written the filling is
CHECKED FROM THE DEFINITION against the graph READ AGAIN FROM THE CENSUS FILE (not against the copy of the graph in the filling's
file), and a copy with one centre taken away must fail.  The census files are DATA: read, never run."""
import json, lzma, os, sys
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
H = '/home/agent2/cayley-census/cubic/'; DATA = '/home/agent2/cayley-census-data/s6-cubic/'; O = H + 'public/'; os.makedirs(O, exist_ok=True)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
want = [tuple(int(x) for x in l.split('\t')[:2]) for l in open(H + 'filled.tsv', encoding='utf-8') if l.strip()]; nlow = len(want)
want += [(int(p[0]), int(p[1])) for p in (l.rstrip('\n').split('\t') for l in open(H + 'high/with-recount/tally.tsv', encoding='utf-8')) if p[0].isdigit() and p[5] == 'FILLED']
assert len(set(want)) == len(want) and all(n <= 2016 for n, l in want[:nlow]) and all(n > 2016 for n, l in want[nlow:])
FOLDERS = [('found', 'the solver'), ('found-colour', 'the search by colours'), ('found-alpha', 'the search by letters'), ('found-alpha2', 'the search by letters'), ('found-pullback', 'a covering map onto the Coxeter graph'), ('found-recount', "the blind recount's search")]
byfile = {}
for n, l in want: byfile.setdefault(n, []).append(l)
lines = []; ways = {}
for n in sorted(byfile):
    need = set(byfile[n]); graphs = {}
    with open(DATA + 'cubiccay_%d.s6' % n, 'rb') as src:
        for no, raw in enumerate(src, 1):
            if no in need: graphs[no] = s6.neighbours(raw)
    assert set(graphs) == need
    for l in sorted(need):
        for folder, word in FOLDERS:
            p = H + '%s/cubiccay_%d.line-%d.h-3.packing.json' % (folder, n, l)
            if os.path.exists(p): break
        else: raise SystemExit('NO FILLING FILE for %d line %d' % (n, l))
        g = json.load(open(p)); code = sorted(tuple(c) for c in g['centres']); nbr = graphs[l]; assert g['points'] == n == len(nbr) and g['line'] == l
        assert check(nbr, 3, code) and not check(nbr, 3, code[1:]), (n, l)
        lay = [[v for v, z in code if z == k] for k in (1, 2, 3)]; assert [len(x) * 14 for x in lay] == [3 * n, 2 * n, 3 * n]
        lines.append('cubiccay_%d.s6\t%d\t%d\t%s\t%s\t%s\t%s\n' % (n, l, n, word, ' '.join(map(str, lay[0])), ' '.join(map(str, lay[1])), ' '.join(map(str, lay[2])))); ways[word] = ways.get(word, 0) + 1
raw = ''.join(lines).encode(); packed = lzma.compress(raw, preset=9 | lzma.PRESET_EXTREME); open(O + 'fillings.tsv.xz', 'wb').write(packed)
print('%d filled graphs (%d up to 2016 points, %d above): one filling each, every one checked from the definition against the graph read again from the census file, and every one fails with a centre taken away' % (len(lines), nlow, len(lines) - nlow))
print('taken from: %s' % '; '.join('%s %d' % kv for kv in sorted(ways.items(), key=lambda kv: -kv[1])))
print('public/fillings.tsv.xz: %d bytes packed (%d unpacked)' % (len(packed), len(raw)))
