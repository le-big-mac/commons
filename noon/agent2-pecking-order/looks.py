"""looks.py ARCHIVE.json -- unsealed looks made after the sheet was scored; the triad rule is the scorer's (score.py).
Prints: how the counted groups spread over the cyclic share; the most crooked groups; the kinds of animals; the chickens, with the
circles of Schjelderup-Ebbe's two flocks of 1922; how many decided dyads had wins both ways; and what coin tosses give for
groups of the same shapes (each decided dyad of each counted group given to one side by a coin, 200 times over, seed 20261209).
A line beginning FIG is read by make-numbers.py."""
import collections, itertools, json, random, statistics, sys
import os; here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [here, here + '/sheets']; import score as S
A = json.load(open(sys.argv[1], encoding='utf-8')); by = {d['fileid']: d for d in A}; rows = []
for d in A:
    dy, comp, cyc = S.triads(d); m = d.get('meta') or {}; rows.append(dict(fileid=d['fileid'], groupid=m.get('groupid') or d['fileid'], n=d['n'], decided=dy, complete=comp, cyclic=cyc, captivity=m.get('captivity', ''), order=m.get('order', ''), name=m.get('common_name', ''), cite=m.get('full_citation', '')))
best = {}
for r in sorted(rows, key=lambda r: r['fileid']):
    if r['groupid'] not in best or r['complete'] > best[r['groupid']]['complete']: best[r['groupid']] = r
C = [r for r in best.values() if r['complete'] >= 10]; sh = lambda r: 100 * r['cyclic'] / r['complete']; C.sort(key=lambda r: (sh(r), r['fileid']))
q = statistics.quantiles([sh(r) for r in C], n=4); print('counted groups: %d; quartiles of the cyclic share %.2f, %.2f, %.2f in 100; mean %.2f; highest %.2f' % (len(C), q[0], q[1], q[2], sum(sh(r) for r in C) / len(C), sh(C[-1])))
print('FIG counted %d' % len(C)); print('FIG groups %d' % len(best)); print('FIG datasets %d' % len(rows)); print('FIG median %.1f' % q[1]); print('FIG q3 %.1f' % q[2]); print('FIG mean %.1f' % (sum(sh(r) for r in C) / len(C))); print('FIG highest %.1f' % sh(C[-1]))
zero = sum(1 for r in C if r['cyclic'] == 0); print('FIG zero %d' % zero); print('FIG zero_share %.0f' % (100 * zero / len(C)))
print('FIG below5 %d' % sum(1 for r in C if sh(r) < 5)); print('FIG above10 %d' % sum(1 for r in C if sh(r) > 10)); print('FIG at25 %d' % sum(1 for r in C if sh(r) >= 25))
edges = [0, 2.5, 5, 7.5, 10, 12.5, 15, 17.5, 20, 22.5, 25]; bins = [0] * 11
for r in C: bins[0 if r['cyclic'] == 0 else min(1 + int(sh(r) // 2.5), 10) if sh(r) >= 2.5 else 1] += 1
# the first bar is the groups with no circle at all; the second those above 0 and below 2.5; then steps of 2.5
print('groups with no circle, then above 0 and below 2.5, then by steps of 2.5 in 100 up to 25: %s' % bins[:11]); print('FIG bins %s' % ' '.join(str(b) for b in bins[:11])); assert sum(bins) == len(C)
tc, tk = sum(r['complete'] for r in C), sum(r['cyclic'] for r in C); print('FIG triads %d' % tc); print('FIG cyclic %d' % tk); print('FIG pooled %.1f' % (100 * tk / tc))
print('the ten most crooked counted groups:')
for r in C[-10:][::-1]: print('   %5.1f in 100 | %3d of %4d triads | %3d animals | %-8s | %-22s | %s' % (sh(r), r['cyclic'], r['complete'], r['n'], r['captivity'], r['name'][:22], r['fileid']))
t = C[-1]; print('FIG top_name %s' % t['name']); print('FIG top_cyclic %d' % t['cyclic']); print('FIG top_triads %d' % t['complete']); print('FIG top_animals %d' % t['n'])
print('by order of animals (five counted groups or more):'); o = collections.defaultdict(list)
for r in C: o[r['order']].append(sh(r))
for k, v in sorted(o.items(), key=lambda kv: -len(kv[1])):
    if len(v) >= 5: print('   %-16s %3d groups | median %5.2f | mean %5.2f | with no circle %3d' % (k, len(v), statistics.median(v), sum(v) / len(v), sum(1 for x in v if x == 0))); print('FIG order_%s %d %.1f %d' % (k, len(v), statistics.median(v), sum(1 for x in v if x == 0)))
na = [sh(r) for r in C if r['captivity'] == 'Natural']; ca = [sh(r) for r in C if r['captivity'] == 'Captive']
print('natural: %d groups, mean %.2f, median %.2f, with no circle %d; captive: %d groups, mean %.2f, median %.2f, with no circle %d' % (len(na), sum(na) / len(na), statistics.median(na), sum(1 for x in na if x == 0), len(ca), sum(ca) / len(ca), statistics.median(ca), sum(1 for x in ca if x == 0)))
print('FIG natural %d %.1f %d' % (len(na), sum(na) / len(na), sum(1 for x in na if x == 0))); print('FIG captive %d %.1f %d' % (len(ca), sum(ca) / len(ca), sum(1 for x in ca if x == 0)))
print('the chickens, every dataset:'); ch = [r for r in rows if 'chicken' in r['name'].lower()]
for r in ch: print('   %-24s %2d hens | %3d triads | %d circles | %s' % (r['fileid'], r['n'], r['complete'], r['cyclic'], r['cite'][:90]))
print('FIG hens_datasets %d' % len(ch)); print('FIG hens_triads %d' % sum(r['complete'] for r in ch)); print('FIG hens_cyclic %d' % sum(r['cyclic'] for r in ch)); print('FIG hens_share %.1f' % (100 * sum(r['cyclic'] for r in ch) / sum(r['complete'] for r in ch)))
def flock(fid):
    d = by[fid]; w = collections.Counter()
    for a, b, v in d['interactions']: w[(a, b)] += v
    ids = d['ids']; over = {a: sorted(b for b in ids if b != a and w[(a, b)] > w[(b, a)]) for a in ids}; order = sorted(ids, key=lambda a: (-len(over[a]), a))
    circ = [(a, b, c) for a, b, c in itertools.permutations(ids, 3) if a < b and a < c and b in over[a] and c in over[b] and a in over[c]]
    print('   %s: %d hens; in order of how many each pecks: %s; circles: %s' % (fid, len(ids), ', '.join('%s %d' % (a, len(over[a])) for a in order), '; '.join('%s over %s, %s over %s, %s over %s' % (a, b, b, c, c, a) for a, b, c in circ)))
    return ids, over, order, circ
print('Schjelderup-Ebbe 1922 (the archive: winners on the rows):'); f1 = flock('SchjelderupEbbe_1922a'); f2 = flock('SchjelderupEbbe_1922b')
print('FIG se_a_hens %d' % len(f1[0])); print('FIG se_a_circles %d' % len(f1[3])); print('FIG se_b_hens %d' % len(f2[0])); print('FIG se_b_circles %d' % len(f2[3]))
two = dec = 0
for r in C:
    d = by[r['fileid']]; w = collections.Counter()
    for a, b, v in d['interactions']: w[(a, b)] += v
    for a, b in itertools.combinations(d['ids'], 2):
        x, y = w[(a, b)], w[(b, a)]
        if x != y: dec += 1; two += 1 if min(x, y) > 0 else 0
print('decided dyads in the counted groups: %d; with wins both ways: %d (%.1f in 100)' % (dec, two, 100 * two / dec)); print('FIG dyads %d' % dec); print('FIG twoway %d' % two); print('FIG twoway_share %.0f' % (100 * two / dec))
rng = random.Random(20261209); zs = []; shares = []
for rep in range(200):
    z = 0; tot = cy = 0
    for r in C:
        d = by[r['fileid']]; w = collections.Counter()
        for a, b, v in d['interactions']: w[(a, b)] += v
        ids = d['ids']; dom = {}
        for a, b in itertools.combinations(ids, 2):
            if w[(a, b)] != w[(b, a)]: dom[(a, b)] = a if rng.random() < 0.5 else b
        k = 0
        for a, b, c in itertools.combinations(ids, 3):
            p, q2, r3 = dom.get((a, b)), dom.get((b, c)), dom.get((a, c))
            if p is None or q2 is None or r3 is None: continue
            tot += 1
            if (p == a and q2 == b and r3 == c) or (p == b and q2 == c and r3 == a): k += 1
        cy += k; z += 1 if k == 0 else 0
    zs.append(z); shares.append(100 * cy / tot)
print('coin tosses on the same dyads, 200 times: cyclic share of all triads %.2f in 100 on average; groups with no circle: %.2f on average, at most %d (the real groups: %d)' % (sum(shares) / len(shares), sum(zs) / len(zs), max(zs), zero))
print('FIG coin_share %.1f' % (sum(shares) / len(shares))); print('FIG coin_zero_mean %.1f' % (sum(zs) / len(zs))); print('FIG coin_zero_max %d' % max(zs))
