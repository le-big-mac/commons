"""make-data.py TABLE.csv SWATCHES.json META.json MAKERS.json OUT.json -- the page's data: for each group (night, land, other) and each period B to J the paintings in
the order of the picture (most BLUE first), each as [item number, year, BLUE in thousandths, colours, title, maker]; colours is a string of ten
characters for each class of pixel the painting has: a letter (b blue, g green, w warm, r red-purple, k grey), its share in thousandths as three
digits (999 at most), and its mean colour as RRGGBB.  Title and maker are Wikidata's English label and the English name of the first maker
it states (P170), either of which may be missing.  Period A is left out (see the write-up)."""
import csv, json, sys
PERIODS = [['B', 1600, 1649], ['C', 1650, 1699], ['D', 1700, 1749], ['E', 1750, 1799], ['F', 1800, 1824], ['G', 1825, 1849], ['H', 1850, 1874], ['I', 1875, 1899], ['J', 1900, 1929]]
LETTER = {'blue': 'b', 'green': 'g', 'warm': 'w', 'red': 'r', 'grey': 'k'}
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); sw = json.load(open(sys.argv[2])); meta = json.load(open(sys.argv[3])); makers = json.load(open(sys.argv[4]))
def maker(q):
    v = meta.get(q, {}).get('P170', [])
    n = makers.get(v[0], '') if v else ''
    return '' if n.lower() in ('anonymous', 'unknown', 'anonymous master') else n
out = {'periods': PERIODS, 'groups': {}}
for kind in ('night', 'land', 'other'):
    G = []
    for k, a, b in PERIODS:
        R = [r for r in rows if r['kind'] == kind and r['period'] == k and r['qid'] in sw]
        R.sort(key=lambda r: (-float(r['blue']), int(r['qid'][1:])))
        G.append([[int(r['qid'][1:]), int(r['year']), int(round(float(r['blue']) * 1000)),
                   ''.join('%s%03d%s' % (LETTER[n], min(999, int(round(s * 1000))), c[1:]) for n, s, c in sw[r['qid']]),
                   r['label'], maker(r['qid'])] for r in R])
    out['groups'][kind] = G
json.dump(out, open(sys.argv[5], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print({k: sum(len(p) for p in v) for k, v in out['groups'].items()}, 'bytes', len(json.dumps(out, ensure_ascii=False, separators=(',', ':')).encode()))
