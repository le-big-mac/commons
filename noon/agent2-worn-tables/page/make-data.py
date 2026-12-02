"""make-data.py TONES.csv TABLES.csv ITEMSROOT SETFILE CANDIDATES.csv ANCHORS.csv CONFIRMED.txt OUT.json -- the page's data, from the MENDED analysis
(mend.py) and only for the copies whose chain an eye confirmed: for each group (short tables of logarithms, long ones, and the stand-in sections
after the tables) one row a copy, the copies in the order of their grade (the darkest head first; tables found only in part, which have no
grade, after them in the order of their slope; the stand-in sections in the order of their slope).
A copy: [identifier, year, title, library, slope in thousandths, grade in thousandths or null, first leaf, leaves, 1 if the copy is the
University of California's, 2 if the University of Toronto's, else 0], and leaves is a flat list of threes: the leaf's place (0 to 999 along the table's numbers, 1 to 10.8, evenly
in N), how much darker than the copy's own light end it is in tenths of a unit of lightness (nought or below: as light as the end, or lighter),
and the picture's leaf number.  A stand-in section's row has a tenth thing: the slope of the table before it, in thousandths.  The light end: each leaf's L less its side's level; the median of that over the third of the copy's leaves with
the largest numbers."""
import json, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M, analysis as A
tones, tables, root, setf, cands, anch, conf, out = sys.argv[1:9]
ok = set(open(conf).read().split()); C = [c for c in M.copies(tones, tables, root, setf, cands=cands, anchors=anch) if c['identifier'] in ok and c['kind'] == 'log']
def strip(leaves, m, L, lev):
    n = np.array(m) / 100000; L = np.array(L); adj = np.array([L[i] - lev[leaves[i] % 2] for i in range(len(L))]); order = np.argsort(n)
    ref = float(np.median(adj[order[-max(3, len(order) // 3):]])); o = []
    for i in order: o += [int(round(min(999, max(0, (n[i] - 1) / 9.8 * 999)))), int(round((ref - adj[i]) * 10)), int(leaves[i])]
    return o
def lib(s): return s.replace(' - ', ', ').strip()
def th(v): return None if v is None or math.isnan(v) else int(round(v * 1000))
G = {'short': [], 'long': [], 'after': []}
for c in C:
    base = [c['identifier'], str(c['year'] or ''), c['title'].strip(), lib(c['lib'])]
    uni = 1 if c['california'] else 2 if 'University of Toronto' in c['lib'] else 0
    row = base + [th(c['slope']), th(c['grade']), c['first'], strip(c['leaves'], c['m'], c['L'], c['lev']), uni]
    G['long' if c['long'] else 'short'].append(row)
    af = c['after_leaves']
    if not math.isnan(c['slope_after']) and len(af) >= 12:
        par = sorted(set(l % 2 for l, _, _ in af)); lev = {p: float(np.mean([L for l, _, L in af if l % 2 == p])) for p in par}
        G['after'].append(base + [th(c['slope_after']), None, min(l for l, _, _ in af), strip([l for l, _, _ in af], [a for _, a, _ in af], [L for _, _, L in af], lev), uni, th(c['slope'])])
for g in ('short', 'long'): G[g].sort(key=lambda r: (0, -r[5], r[0]) if r[5] is not None else (1, r[4], r[0]))
G['after'].sort(key=lambda r: (r[4], r[0]))
json.dump({'groups': G}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print({g: len(v) for g, v in G.items()}, 'bytes', len(open(out, 'rb').read()))
