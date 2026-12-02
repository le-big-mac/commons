"""add-fresh.py DATA.json -- add to the page's data a fourth group, 'fresh': the school tables of the SECOND set (the mended count, mend_e.py; only
copies whose final chain sheet an eye confirmed), each row made as make-data.py makes a short table's row, in the order of their grade (the
darkest head first; tables found only in part after them, in the order of their slope)."""
import json, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend_e as ME
W = '/home/agent2/wear/'; out = sys.argv[1]
ok = set(open(W + 'confirmed-2e.txt').read().split())
C = [c for c in ME.copies(W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt', cands=W + 'candidates-23.csv', anchors=W + 'anchors-2e.csv') if c['identifier'] in ok and c['kind'] == 'log' and not c['long']]
def strip(leaves, m, L, lev):
    n = np.array(m) / 100000; L = np.array(L); adj = np.array([L[i] - lev[leaves[i] % 2] for i in range(len(L))]); order = np.argsort(n)
    ref = float(np.median(adj[order[-max(3, len(order) // 3):]])); o = []
    for i in order: o += [int(round(min(999, max(0, (n[i] - 1) / 9.8 * 999)))), int(round((ref - adj[i]) * 10)), int(leaves[i])]
    return o
def lib(s): return s.replace(' - ', ', ').strip()
def th(v): return None if v is None or math.isnan(v) else int(round(v * 1000))
rows = []
for c in C:
    uni = 1 if c['california'] else 2 if 'University of Toronto' in c['lib'] else 0
    rows.append([c['identifier'], str(c['year'] or ''), c['title'].strip(), lib(c['lib']), th(c['slope']), th(c['grade']), c['first'], strip(c['leaves'], c['m'], c['L'], c['lev']), uni])
rows.sort(key=lambda r: (0, -r[5], r[0]) if r[5] is not None else (1, r[4], r[0]))
D = json.load(open(out, encoding='utf-8')); D['groups']['fresh'] = rows
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print({g: len(v) for g, v in D['groups'].items()}, 'bytes', len(open(out, 'rb').read()))
