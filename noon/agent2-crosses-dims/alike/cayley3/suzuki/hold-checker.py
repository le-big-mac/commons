"""hold-checker.py -- the blind checker's tables for Sz(8) (its sixth report, reader/check-B-sixth-report.md) held against my list and my ranks,
row by row.  The checker counted the generating connection sets up to the group's symmetries by the orders of the products (first kind:
the sorted orders of ab, ac, bc; second kind: the order of x and of ax) and gave for each row its verdicts by reason: n = neither
-1 +- root 2 nor -1 is an eigenvalue of the graph; r = -1 +- root 2 are not, -1 is; m = -1 +- root 2 are, -1 is not.
Mine: sets-Sz8.json (the orders) and verdicts.py (has -1; has the roots; on the cosets of a subgroup of order 13).
Prints every row with both counts and stops at the end if any row differs."""
import collections, json, re, sys
D = '/home/agent2/cayley-census/cubic/suzuki/'; sys.path.insert(0, D)
import verdicts
T, odd = verdicts.load(D); S = json.load(open(D + 'sets-Sz8.json'))['sets']; rep = open('/home/agent2/cayley-census/cubic/reader/check-B-sixth-report.md', encoding='utf-8').read()
letter = lambda k: 'm' if T[k]['roots'] and not T[k]['minus1'] else 'r' if T[k]['minus1'] and not T[k]['roots'] else 'n' if not T[k]['roots'] and not T[k]['minus1'] else 'BOTH'
mine = {'I': collections.defaultdict(collections.Counter), 'II': collections.defaultdict(collections.Counter)}
for k, s in enumerate(S): mine[s['kind']][tuple(s['orders'])][letter(k)] += 1
def table(after):
    i = rep.index(after); rows = {}
    for l in rep[i:].split('\n')[1:]:
        m = re.match(r'\| ([\d,]+) \| (\d+) \| (\d+) \| ([\d,]+) \| cannot \((.*?)\) \|$', l)
        if m: rows[tuple(int(x) for x in m.group(1).split(','))] = (int(m.group(2)), dict((b, int(a)) for a, b in re.findall(r'(\d+) ([nrm])', m.group(5))))
        elif l.startswith('| Total'): tot = int(l.split('|')[2]); break
    return rows, tot
bad = 0
for kind, after, what in (('I', '**First kind** (orders of ab, ac, bc, sorted):', 'three involutions'), ('II', '**Second kind** (order of x, order of ax):', 'an involution and an element with its inverse')):
    rows, tot = table(after); print('== %s: the checker\'s rows %d, mine %d; its total %d, mine %d' % (what, len(rows), len(mine[kind]), tot, sum(sum(c.values()) for c in mine[kind].values())))
    for key in sorted(set(rows) | set(mine[kind])):
        a = rows.get(key, (0, {})); b = dict(mine[kind].get(key, {})); same = a[0] == sum(b.values()) and a[1] == b; bad += not same
        print('   orders %-10s  the checker: %2d classes %-22s mine: %2d %-22s %s' % (','.join(map(str, key)), a[0], a[1], sum(b.values()), b, 'the same' if same else 'DIFFERENT'))
ck = re.search(r'First kind: [\d,]+ sets in (\d+) classes; (\d+) classes generate \((\d+) under conjugation alone', rep); ck2 = re.search(r'Second kind: [\d,]+ sets in (\d+) classes; (\d+) generate \((\d+) under conjugation alone', rep)
so = open(D + 'sets-Sz8.out', encoding='utf-8').read(); m1 = re.search(r'up to conjugation: (\d+) sets of three involutions, (\d+) sets', so); m2 = re.search(r'up to all symmetries: (\d+) and (\d+); of these generate the group: (\d+) and (\d+)', so)
ng = re.search(r'That is 9 classes \((\d+) under conjugation alone\), 249,795 sets', rep); ng2 = re.search(r'That is 9 classes \((\d+) under conjugation alone\), 318,500 sets', rep)
print('classes up to all symmetries: the checker %s and %s, of which %s and %s generate; mine %s and %s, of which %s and %s generate' % (ck.group(1), ck2.group(1), ck.group(2), ck2.group(2), m2.group(1), m2.group(2), m2.group(3), m2.group(4)))
print('under conjugation alone: the checker %d and %d (generating %s and %s, not generating %s and %s); mine %s and %s' % (int(ck.group(3)) + int(ng.group(1)), int(ck2.group(3)) + int(ng2.group(1)), ck.group(3), ck2.group(3), ng.group(1), ng2.group(1), m1.group(1), m1.group(2)))
assert (ck.group(1), ck2.group(1), ck.group(2), ck2.group(2)) == m2.groups() and (str(int(ck.group(3)) + int(ng.group(1))), str(int(ck2.group(3)) + int(ng2.group(1)))) == m1.groups(), 'the counts of classes differ'
assert bad == 0 and not any('BOTH' in c for kd in mine.values() for c in kd.values()), '%d rows differ' % bad
print('EVERY ROW IS THE SAME: the checker\'s count of classes by the orders of the products, and its reason for each, are mine')
