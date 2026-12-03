"""reader2: the same sealed line counted more than once?  exact and near repeats across files; whole sheets twice."""
import json, re
from collections import Counter, defaultdict
R = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'read']
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
def normd(s): return re.sub(r'\d+', '#', norm(s))
def wording(o):
    t = o['text'] or ''
    return t if len(re.sub(r'[^a-zA-Z]', '', t)) >= 25 else None
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
mid = lambda rows: [r for r in rows if 0.3 <= r['p'] <= 0.7]
print('rows', len(R), 'with wording in the row:', sum(1 for o in R if wording(o)), '; in the middle band with wording:', sum(1 for o in mid(R) if wording(o)), 'of', len(mid(R)))
# 1. whole line identical in two files
g = defaultdict(list)
for o in R: g[norm(o['full'])].append(o)
d = {k: v for k, v in g.items() if len(set(x['file'] for x in v)) > 1}
print('1. whole row identical (letters and digits) in more than one file: groups %d, rows in them %d' % (len(d), sum(len(v) for v in d.values())))
for k, v in list(d.items())[:12]: print('    ', [(x['file'], x['line'], x['p'], x['came']) for x in v], '|', v[0]['full'][:140])
# 2. files with the same sequence of odds
seq = defaultdict(list)
byf = defaultdict(list)
for o in R: byf[o['file']].append(o)
for f, v in byf.items(): seq[tuple(x['p'] for x in sorted(v, key=lambda x: x['line']))].append(f)
same = {k: v for k, v in seq.items() if len(v) > 1 and len(k) >= 4}
print('2. files with the same sequence of odds (4 rows or more): groups %d, files %d, rows %d' % (len(same), sum(len(v) for v in same.values()), sum(len(k) * len(v) for k, v in same.items())))
for k, v in sorted(same.items(), key=lambda t: -len(t[0]) * len(t[1])):
    print('    %d rows x %d files: %s' % (len(k), len(v), v))
    for f in v: print('        outcomes:', ''.join('Y' if x['came'] else 'n' for x in sorted(byf[f], key=lambda x: x['line'])))
# 3. same wording and same odds in more than one file
g = defaultdict(list)
for o in R:
    w = wording(o)
    if w: g[(norm(w), o['p'])].append(o)
d3 = {k: v for k, v in g.items() if len(set(x['file'] for x in v)) > 1}
print('3. same wording (first 200 characters) and same odds in more than one file: groups %d, rows %d; in the band: rows %d' % (len(d3), sum(len(v) for v in d3.values()), sum(len(mid(v)) for v in d3.values())))
# 4. same wording with digits blanked, any odds
g = defaultdict(list)
for o in R:
    w = wording(o)
    if w: g[normd(w)].append(o)
d4 = {k: v for k, v in g.items() if len(v) > 1}
rows4 = sum(len(v) for v in d4.values())
print('4. same wording with every number blanked, any odds, any file: groups %d, rows %d (of %d with wording); extra rows beyond one a group: %d' % (len(d4), rows4, sum(1 for o in R if wording(o)), rows4 - len(d4)))
for k, v in sorted(d4.items(), key=lambda t: -len(t[1]))[:25]:
    print('    %3d x  came %2d  odds %s  files %d | %s' % (len(v), sum(x['came'] for x in v), sorted(Counter(x['p'] for x in v).items()), len(set(x['file'] for x in v)), k[:120]))
# 5. middle band: each repeated wording once (weight 1/size), and first occurrence only
W = [o for o in R if wording(o)]; Wm = mid(W)
gm = defaultdict(list)
for o in Wm: gm[normd(wording(o))].append(o)
wt = sum(sum(x['came'] - x['p'] for x in v) / len(v) for v in gm.values()) / len(gm)
first = [sorted(v, key=lambda x: (x['date'], x['file'], x['line']))[0] for v in gm.values()]
print('5. middle band, rows with wording: %d rows, gap %+.3f; distinct wordings (numbers blanked): %d; each wording weighted once: gap %+.3f; first occurrence only: gap %+.3f on %d rows' % (len(Wm), gap(Wm), len(gm), wt, gap(first), len(first)))
single = [v[0] for v in gm.values() if len(v) == 1]; multi = [x for v in gm.values() if len(v) > 1 for x in v]
print('   wordings met once in the band: %d rows, gap %+.3f; wordings met more than once: %d rows in %d groups, gap %+.3f' % (len(single), gap(single), len(multi), sum(1 for v in gm.values() if len(v) > 1), gap(multi)))
# 6. looser: first 6 words with numbers blanked
def stem(w): return ' '.join(normd(w).split()[:6])
gs = defaultdict(list)
for o in Wm: gs[stem(wording(o))].append(o)
wt = sum(sum(x['came'] - x['p'] for x in v) / len(v) for v in gs.values()) / len(gs)
print('6. middle band, by the first six words (numbers blanked): %d groups from %d rows; each group weighted once: gap %+.3f; groups of one: %d rows gap %+.3f' % (len(gs), len(Wm), wt, sum(1 for v in gs.values() if len(v) == 1), gap([v[0] for v in gs.values() if len(v) == 1])))
for k, v in sorted(gs.items(), key=lambda t: -len(t[1]))[:25]:
    print('    %3d x  came %2d  mean odds %.2f  files %d | %s' % (len(v), sum(x['came'] for x in v), sum(x['p'] for x in v) / len(v), len(set(x['file'] for x in v)), k))
