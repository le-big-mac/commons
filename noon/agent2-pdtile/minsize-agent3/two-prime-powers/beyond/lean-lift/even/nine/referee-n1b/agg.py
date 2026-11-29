"""Referee: sums over the outputs of ten.py / ten2.py named on the command line."""
import sys, re
from collections import Counter
kinds = Counter(); bysplit = {}; bymod = {}; fails = 0; tot = 0; n292 = 0; mixed = Counter(); files = []
for fn in sys.argv[1:]:
    sec = None; files.append(fn)
    for line in open(fn):
        line = line.rstrip('\n')
        if line.startswith('FAILURE'): fails += 1
        if line.startswith('--- stats'): sec = 'stats'; continue
        if line.startswith('--- by split:'): sec = 'split'; continue
        if line.startswith('--- (5,5)'):
            for a, b, c in re.findall(r'\((True|False), (True|False)\): (\d+)', line): mixed[(a, b)] += int(c)
            sec = None; continue
        if line.startswith('--- by split and modulus'): sec = 'mod'; continue
        if line.startswith('--- failures'): fails_decl = int(line.split(':')[1]); sec = None; continue
        if line.startswith('---'): sec = None; continue
        if sec == 'stats':
            m = re.match(r'\s+(.*) (\d+)$', line)
            if m:
                k, v = m.group(1), int(m.group(2))
                if k.startswith('kind'): kinds[k] += v
                if k == 'multisets': tot += v
                if k == 'with exactly 292': n292 += v
        if sec == 'split':
            m = re.match(r'\s+(\([\d, ]+\)) (\d+) \| (\d+) \((\d+)\) \| (\d+) \((\d+)\) \| (\d+) \((\d+)\) \| (\d+) \| (\d+)', line)
            if m:
                p = m.group(1); v = [int(x) for x in m.groups()[1:]]
                r = bysplit.setdefault(p, [0, 0, v[2], 0, v[4], 0, v[6], 0, 0])
                r[0] += v[0]
                for q in (1, 3, 5, 7, 8): r[q] = max(r[q], v[q])
        if sec == 'mod':
            m = re.match(r'\s+(\([\d, ]+\))\s*(.*)$', line)
            if m:
                d = bymod.setdefault(m.group(1), Counter())
                for a, b in re.findall(r'(\d+):(\d+)', m.group(2)): d[int(a)] += int(b)
print('files:', ' '.join(files))
print('multisets in all:', tot, ' FAILURE lines:', fails, ' with exactly 292 bad:', n292)
print('by kind:'); [print('  ', k, v) for k, v in sorted(kinds.items())]
print('by split: multisets | largest II\\F0 (proof allows) | largest III\\F0 (proof allows) | largest Bad\\F0 (Theorem 5 allows) | largest N\' | largest Bad')
for p, r in bysplit.items(): print('  %-10s %8d | %2d (%2d) | %2d (%2d) | %2d (%2d) | %d | %d' % (p, r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8]))
print('(5,5), multisets with III nonempty by (X-L occurs, L-X occurs):', dict(mixed))
print('by split and modulus:')
for p, d in bymod.items(): print('  %-10s' % p, ' '.join('%d:%d' % kv for kv in sorted(d.items())))
allm = Counter()
for d in bymod.values(): allm.update(d)
print('by modulus, all splits:', ' '.join('%d:%d' % kv for kv in sorted(allm.items())), ' sum', sum(allm.values()))
