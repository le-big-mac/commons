# x_scan.py -- reads the outputs of p2_families.py (the proof run, the far run, the scan) and prints: the sizes, whether
# every line says True four times (three at a first size), and the largest exact heavy row by size and overall.
import re, sys

files = sys.argv[1:]
sizes = {}
for f in files:
    cur = None
    for l in open(f, encoding='utf-8'):
        m = re.match(r'm = (\d+) \((FIRST SIZE of its parity, the proof|test)\): (\d+) families; (.*)', l)
        if m:
            cur = int(m.group(1))
            flags = re.findall(r': (True|False|n/a);', m.group(4))
            assert len(flags) == 4, l
            sizes.setdefault(cur, {'ok': True, 'rows': {}})
            sizes[cur]['ok'] &= all(t in ('True', 'n/a') for t in flags)
            continue
        m = re.match(r'\s+(\S+) (row|os)\s+(\d+) families  largest F = ([0-9.]+) at the family (\(.*?\)) \(the exact row there: ([0-9.]+)\); '
                     r'largest exact row ([0-9.]+) at (\(.*?\))', l)
        if m and cur is not None:
            sizes[cur]['rows'][m.group(1) + ' ' + m.group(2)] = (float(m.group(4)), m.group(5), float(m.group(7)), m.group(8))
print('files: %s' % ' '.join(files))
print('distinct sizes: %d (even %d, odd %d); every size with all its checks True: %s' % (
    len(sizes), sum(1 for s in sizes if s % 2 == 0), sum(1 for s in sizes if s % 2 == 1), all(v['ok'] for v in sizes.values())))
best = (0, None, None, None)
for s in sorted(sizes):
    if s % 2:
        continue
    top = max(((v[2], k, v[3]) for k, v in sizes[s]['rows'].items()), default=None)
    topF = max(((v[0], k, v[1]) for k, v in sizes[s]['rows'].items()), default=None)
    print('  even m = %5d: largest exact heavy row %.6f, kind %s, family %s; largest F %.6f, kind %s, family %s' % (
        s, top[0], top[1].split()[0], top[2], topF[0], topF[1].split()[0], topF[2]))
    if top[0] > best[0]:
        best = (top[0], s, top[1], top[2])
print('largest exact heavy row of an even size over these sizes: %.6f at m = %d, kind %s, family %s' % (
    best[0], best[1], best[2].split()[0], best[3]))
bo = (0, None, None, None); bs = (0, None, None, None)
for s in sorted(sizes):
    if s % 2 == 0:
        continue
    for k, v in sizes[s]['rows'].items():
        if k.endswith('row') and v[2] > bo[0]:
            bo = (v[2], s, k, v[3])
        if k.endswith('os') and v[2] > bs[0]:
            bs = (v[2], s, k, v[3])
print('largest exact heavy row of an odd size: number %.6f at m = %d (%s, family %s); (O6) %.6f at m = %d (%s, family %s)' % (
    bo[0], bo[1], bo[2].split()[0], bo[3], bs[0], bs[1], bs[2].split()[0], bs[3]))
