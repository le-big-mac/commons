# compare-recount.py FOUR.tsv THREE.tsv : the checker's two tables (made by its own program) held against mine, level by level
# and column by column: the number of lost positions, the bar's winning first bites, the largest and the middle of the last
# row, the middles of the rows before it.  Columns are taken by their place, as the brief names them.
import sys
sys.path.insert(0, '/home/agent2/chomp4/sheet2'); import score2
U = '/home/agent2/chomp4/'; L4 = score2.read(U + 'levels-6000.tsv'); L3 = score2.read(U + 'levels3-50000.tsv')
def table(path):
    rows = []
    for k, line in enumerate(open(path, encoding='utf-8')):
        if k == 0 or not line.strip(): continue
        f = line.rstrip('\n').split('\t'); rows.append((int(f[0]), int(f[1]), sorted(tuple(map(int, w.split(','))) for w in f[2].split()), int(f[3]), int(f[4]), int(f[5]), int(f[6]) if len(f) > 6 else None))
    return rows
def mine4(a):
    r = L4[a]; return (a, r['lost'], sorted((i, t + 1) for i, t in ((2, r['row2_t']), (3, r['row3_t']), (4, r['row4_t'])) if t >= 0 and a >= 2), r['max_d'], r['med_d'], r['med_c'], r['med_b'])
def mine3(a):
    r = L3[a]; return (a, r['lost'], sorted((i, t + 1) for i, t in ((2, r['row2_t']), (3, r['row3_t'])) if t >= 0 and a >= 2), r['max_c'], r['med_c'], r['med_b'], None)
NAMES = ('the level', 'the number of lost positions', 'the bar\'s winning first bites', 'the largest of the last row', 'the middle of the last row', 'the middle of the row before', 'the middle of the second row')
allsame = True
for what, path, mine, top in (('FOUR ROWS', sys.argv[1], mine4, max(L4)), ('THREE ROWS', sys.argv[2], mine3, max(L3))):
    T = table(path); T = [r for r in T if r[0] <= top]; diff = [0] * 7; first = [None] * 7; lost = 0
    for r in T:
        m = mine(r[0]); lost += r[1]
        for k in range(1, 7):
            if r[k] is None and m[k] is None: continue
            if k == 2 and r[0] < 4 and what == 'FOUR ROWS': continue          # bars narrower than their height: my table names bites from 4 columns on
            if k == 2 and r[0] < 3 and what == 'THREE ROWS': continue
            if r[k] != m[k]: diff[k] += 1; first[k] = first[k] or (r[0], r[k], m[k])
    levels = [r[0] for r in T]; whole = levels == list(range(levels[0], levels[-1] + 1)); allsame = allsame and not any(diff) and whole
    print('%s: the checker\'s table has %d levels, %d to %d%s; %d lost positions in all' % (what, len(T), levels[0], levels[-1], '' if whole else ' (NOT every level)', lost))
    for k in range(1, 7 if what == 'FOUR ROWS' else 6):
        print('   %-36s differs at %d levels%s' % (NAMES[k] + ':', diff[k], '' if not diff[k] else '; the first: level %d, the checker %s, mine %s' % first[k]))
print('RECOUNT: ' + ('every column the same at every level the two tables share' if allsame else 'THE TABLES DIFFER'))
