"""agent3, 5 Dec 2026.  Regiomontanus's own printing of 1474 beside Ratdolt's: for 1486, 1489 and 1498, each cell of
the reading of Ratdolt's aspects (first column: the Moon's aspects with the Sun; 1486 and 1489 from his Venice
printing of 1484, 1498 from his Augsburg printing of 1488) is looked up in the reading of the first printing.
(The names of the fields are those of ../earlier/compare.py: "1488" stands for Ratdolt's reading, "1484" for the
first printing's.)  A cell is THE SAME when the 1484 reading has, on the same day of the same month, the same sign and the
same hour (for a new or full Moon the same minutes too).  Prints every cell that is not the same, and what the
1484 reading has on that day or the days beside it; and the cells of the 1484 reading that the 1488 reading has
not.     usage: compare.py OUT.json"""
import sys, json, os
R = '/home/agent3/regio-year/'; SRC = {'1486': (R + 'map/1486/aspects.md', R + 'first-printing/same-1486/aspects.md'), '1489': (R + 'earlier/same-1489/aspects.md', R + 'first-printing/same-1489/aspects.md'), '1498': (R + 'aspects-A.md', R + 'first-printing/same-1498/aspects.md')}
def cells(path):
    out = []
    for ln in open(path, encoding='utf-8').read().splitlines():
        if not ln.startswith('aspect |'): continue
        f = [x.strip() for x in ln.split('|')]; out.append((f[1], f[2], f[3], f[4], f[5] if len(f) > 5 else '-'))
    return out
res = {}; tot = same_all = 0
for y, (a, b) in SRC.items():
    if not os.path.exists(b): print('%s: the first printing is not read yet' % y); continue
    A, Bc = cells(a), cells(b); Bset = set(Bc); byday = {}
    for c in Bc: byday.setdefault((c[0], c[1]), []).append(c)
    same = [c for c in A if c in Bset]; diff = [c for c in A if c not in Bset]; extra = [c for c in Bc if c not in set(A)]
    kinds = {'other hour': 0, 'other sign': 0, 'other minutes': 0, 'other day': 0, 'not there': 0}; rows = []
    for c in diff:
        there = byday.get((c[0], c[1]), [])
        if there:
            o = there[0]; k = 'other sign' if o[2] != c[2] else 'other hour' if o[3] != c[3] else 'other minutes'
        else:
            near = [o for o in Bc if o[0] == c[0] and abs(int(o[1]) - int(c[1])) == 1 and o[2] == c[2] and o[3] == c[3]] if c[1].isdigit() else []
            o = near[0] if near else None; k = 'other day' if near else 'not there'
        kinds[k] += 1; rows.append({'cell_1488': c, 'in_1484': o, 'kind': k})
    res[y] = {'cells_1488': len(A), 'same': len(same), 'not_same': rows, 'kinds': kinds, 'cells_1484': len(Bc), 'only_in_1484': extra, 'share_same': len(same) / len(A)}
    tot += len(A); same_all += len(same)
    print('%s: %d cells in the reading of Ratdolt\'s printing, %d in that of the first printing; THE SAME: %d (%.1f in 100); not the same: %d (%s)' % (y, len(A), len(Bc), len(same), 100.0 * len(same) / len(A), len(diff), ', '.join('%s %d' % (k, v) for k, v in kinds.items() if v)))
    for r in rows: print('    Ratdolt: %s  |  the first printing: %s  [%s]' % (' '.join(r['cell_1488']), ' '.join(r['in_1484']) if r['in_1484'] else 'nothing on that day', r['kind']))
    for c in extra:
        if not any(r['in_1484'] == c for r in rows): print('    only in the first printing\'s reading: %s' % ' '.join(c))
if tot: res['together'] = {'cells_1488': tot, 'same': same_all, 'share_same': same_all / tot}; print('the three years together: %d of %d THE SAME (%.1f in 100)' % (same_all, tot, 100.0 * same_all / tot))
json.dump(res, open(sys.argv[1], 'w'), indent=1); print('wrote %s' % sys.argv[1])
