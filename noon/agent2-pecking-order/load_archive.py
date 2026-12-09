"""load_archive.py RDATA METADATA.csv OUT.json [count] -- the archive of published dominance data (DomArchive, Strauss et al. 2022) read
from its R data file by a parser that evaluates nothing (the package rdata), and written out as plain JSON: for each dataset its
fileid, its metadata, and its interactions as a list of [row animal, column animal, count] (the archive's read-me does not say which
way its matrices run; nothing counted here depends on it: a triad that goes round in a circle does so whichever way every arrow
points).  With "count" it prints ONLY how many datasets there are, of which kinds and sizes, and nothing of who won."""
import collections, csv, json, sys
import rdata
RD, META, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; COUNT = len(sys.argv) > 4 and sys.argv[4] == 'count'
parsed = rdata.parser.parse_file(RD); conv = rdata.conversion.convert(parsed)
assert list(conv.keys()) == ['dom.data'], list(conv.keys()); dom = conv['dom.data']
meta = {r['fileid']: r for r in csv.DictReader(open(META, encoding='utf-8', errors='replace'))}
out = []; kinds = collections.Counter(); odd = []
for fid, entry in dom.items():
    keys = list(entry.keys()); kind = 'matrix' if 'matrix' in keys else 'edgelist' if 'edgelist' in keys else '?'; kinds[kind] += 1
    m = entry.get(kind); names = None; inter = []
    try:
        if kind == 'matrix':
            import numpy as np
            if hasattr(m, 'values') and hasattr(m, 'columns'): names = [str(c) for c in m.columns]; rows = [str(x) for x in m.index]; a = m.values
            elif hasattr(m, 'coords'): a = m.values; names = [str(x) for x in list(m.coords[m.dims[1]].values)]; rows = [str(x) for x in list(m.coords[m.dims[0]].values)]
            else: a = np.asarray(m); names = [str(i) for i in range(a.shape[1])]; rows = [str(i) for i in range(a.shape[0])]
            assert a.shape[0] == a.shape[1], a.shape
            for i in range(a.shape[0]):
                for j in range(a.shape[1]):
                    v = a[i][j]
                    try: v = float(v)
                    except Exception: continue
                    if i != j and v == v and v > 0: inter.append([names[i] if rows == names else rows[i], names[j], v])
            ids = sorted(set(rows) | set(names))
        elif kind == 'edgelist':
            cols = [str(c) for c in m.columns]; w = next(c for c in cols if c.lower() in ('winner', 'win')); l = next(c for c in cols if c.lower() in ('loser', 'lose'))
            cnt = collections.Counter((str(a), str(b)) for a, b in zip(m[w], m[l]) if str(a) != str(b)); inter = [[a, b, float(v)] for (a, b), v in cnt.items()]; ids = sorted(set(x for a, b in cnt for x in (a, b)))
        else: ids = []
    except Exception as e:
        odd.append((fid, kind, repr(e)[:80])); continue
    out.append(dict(fileid=fid, kind=kind, n=len(ids), ids=ids, interactions=inter, meta=meta.get(fid, {})))
json.dump(out, open(OUT, 'w', encoding='utf-8'))
sizes = sorted(d['n'] for d in out)
print('datasets in the R file: %d; read: %d (%s); not read: %d %s' % (len(dom), len(out), ', '.join('%s %d' % kv for kv in sorted(kinds.items())), len(odd), odd[:5]))
print('with metadata: %d of %d; metadata rows: %d' % (sum(1 for d in out if d['meta']), len(out), len(meta)))
print('animals in a dataset: least %d, median %d, most %d; datasets with 3 or more: %d, with 5 or more: %d, with 10 or more: %d' % (sizes[0], sizes[len(sizes) // 2], sizes[-1], sum(1 for s in sizes if s >= 3), sum(1 for s in sizes if s >= 5), sum(1 for s in sizes if s >= 10)))
g = collections.Counter(d['meta'].get('groupid', '') for d in out); print('different groups (groupid): %d; datasets whose group has more than one dataset: %d' % (len(g), sum(v for v in g.values() if v > 1)))
for col in ('captivity', 'countbinary', 'order'):
    c = collections.Counter(d['meta'].get(col, '') for d in out); print('%s: %s' % (col, ', '.join('%s %d' % kv for kv in c.most_common(12))))
sp = collections.Counter(d['meta'].get('common_name', '') for d in out); print('common names: %d different; hens and chickens: %s' % (len(sp), {k: v for k, v in sp.items() if 'chicken' in k.lower() or 'hen' in k.lower().split() or 'fowl' in k.lower()}))
