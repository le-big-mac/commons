"""reader2: is the gap in the middle carried by a few files, folders or projects?"""
import json, random, os
from collections import Counter, defaultdict
R = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'read']
M = [r for r in R if 0.3 <= r['p'] <= 0.7]
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
print('band rows %d gap %+.4f' % (len(M), gap(M)))
byf = defaultdict(list)
for r in M: byf[r['file']].append(r)
exc = {f: sum(r['came'] - r['p'] for r in v) for f, v in byf.items()}
tot = sum(exc.values())
print('files with a row in the band: %d; with came above odds: %d; equal or below: %d' % (len(byf), sum(1 for e in exc.values() if e > 0), sum(1 for e in exc.values() if e <= 0)))
top = sorted(exc.items(), key=lambda t: -t[1])
print('sum of (came - odds) over the band: %.1f; the 10 files that add most: %.1f (%.0f in 100 of it), rows in them %d' % (tot, sum(e for f, e in top[:10]), 100 * sum(e for f, e in top[:10]) / tot, sum(len(byf[f]) for f, e in top[:10])))
for f, e in top[:10]: print('    %+5.2f  rows %2d  %s' % (e, len(byf[f]), f))
for k in (10, 20, 40):
    drop = set(f for f, e in top[:k]); rest = [r for r in M if r['file'] not in drop]
    print('  without the %d files that add most: rows %d gap %+.3f' % (k, len(rest), gap(rest)))
# files where everything in the band came
allc = [f for f, v in byf.items() if all(r['came'] for r in v)]; print('files in which every band row came: %d (rows %d); files in which none came: %d' % (len(allc), sum(len(byf[f]) for f in allc), sum(1 for v in byf.values() if not any(r['came'] for r in v))))
# per-file gap distribution (files with >= 3 band rows)
gs = sorted(gap(v) for v in byf.values() if len(v) >= 3)
print('files with at least 3 band rows: %d; their gaps: lower quarter %+.2f median %+.2f upper quarter %+.2f; share positive %.2f' % (len(gs), gs[len(gs) // 4], gs[len(gs) // 2], gs[3 * len(gs) // 4], sum(1 for g in gs if g > 0) / len(gs)))
# by folder (directory of the file) and by project (first two path parts)
def folder(f): return os.path.dirname(f)
def proj(f): return '/'.join(f.split('/')[:2])
def proj3(f): return '/'.join(f.split('/')[:4]) if f.startswith('lean/lift-check/even/') else '/'.join(f.split('/')[:3])
for name, key in (('folder', folder), ('project (two path parts)', proj), ('lean/lift-check/even/X or three path parts', proj3)):
    g = defaultdict(list)
    for r in M: g[key(r['file'])].append(r)
    print('by %s: %d groups' % (name, len(g)))
    if len(g) <= 14:
        for k, v in sorted(g.items(), key=lambda t: -len(t[1])): print('    %-34s rows %3d files %3d gap %+.3f' % (k, len(v), len(set(r['file'] for r in v)), gap(v)))
    else:
        big = sorted(g.items(), key=lambda t: -len(t[1]))[:12]
        for k, v in big: print('    %-44s rows %3d files %3d gap %+.3f' % (k, len(v), len(set(r['file'] for r in v)), gap(v)))
        pos = sum(1 for v in g.values() if gap(v) > 0); print('    groups with gap above 0: %d of %d; groups with at least 10 band rows: %d, of them above 0: %d, least %+.3f' % (pos, len(g), sum(1 for v in g.values() if len(v) >= 10), sum(1 for v in g.values() if len(v) >= 10 and gap(v) > 0), min(gap(v) for v in g.values() if len(v) >= 10)))
    rnd = random.Random(31); L = list(g.values()); ds = []
    for _ in range(4000):
        S = [rnd.choice(L) for _ in range(len(L))]; rows = [r for s in S for r in s]; ds.append(gap(rows))
    ds.sort(); print('    groups drawn anew 4000 times: middle 95 in 100: %+.3f to %+.3f; least %+.3f' % (ds[100], ds[3899], ds[0]))
# by day x project
g = defaultdict(list)
for r in M: g[(r['date'], proj(r['file']))].append(r)
print('by day and project: %d groups, with gap above 0: %d; least gap among groups of 10 rows or more: %+.3f' % (len(g), sum(1 for v in g.values() if gap(v) > 0), min(gap(v) for v in g.values() if len(v) >= 10)))
# my own file bootstrap with other seeds
L = list(byf.values())
for seed in (1, 2, 3):
    rnd = random.Random(seed); ds = []
    for _ in range(2000):
        S = [rnd.choice(L) for _ in range(len(L))]; rows = [r for s in S for r in s]; ds.append(gap(rows))
    ds.sort(); print('files drawn anew (seed %d): %+.3f to %+.3f' % (seed, ds[50], ds[1949]))
# by layout
g = defaultdict(list)
for r in M: g[r['head'] or 'LIST FORM'].append(r)
print('by layout:')
for k, v in sorted(g.items(), key=lambda t: -len(t[1])): print('    %-58s rows %3d gap %+.3f' % (k[:58], len(v), gap(v)))
# by single value of odds in the band, per period already seen. by date-from-head vs mtime
info = {i['file']: i for i in json.load(open('files_info.json', encoding='utf-8'))}
a = [r for r in M if info[r['file']]['head_date']]; b = [r for r in M if not info[r['file']]['head_date']]
print('band rows in files dated by their head: %d gap %+.3f; dated by the file time: %d gap %+.3f' % (len(a), gap(a), len(b), gap(b)))
mis = [(i['file'], i['mtime'], i['head_date']) for i in info.values() if i['head_date'] and int(i['head_date'].split()[0]) != int(i['mtime'][8:10])]
print('files whose head date and file time differ in day:', len(mis)); 
for m in mis[:15]: print('    ', m)
nd = Counter(i['mtime'][:10] for i in info.values() if not i['head_date']); print('files dated by file time, by day:', sorted(nd.items()))
