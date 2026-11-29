# The test copy: the best multiset of every row in the two rows runs, recounted exactly and in floating point.
import re, sys, ast
import ex14

seen = {}
for name in sys.argv[1:]:
    for line in open(name):
        m = re.match(r"split (\(.*?\)): .*Bad\\F0 (\d+) \(row (\d+)\).*best: (.*)$", line)
        if m and m.group(4).strip() != 'None':
            split = ast.literal_eval(m.group(1))
            best = ast.literal_eval(m.group(4))
            v = int(m.group(2))
            if split not in seen or v > seen[split][0]:
                seen[split] = (v, int(m.group(3)), best, name)
ndiff = 0
for split in sorted(seen, reverse=True):
    v, row, best, name = seen[split]
    n, B = best[0], best[1]
    st = ex14.analyse(B, n)
    fc = ex14.floatcount(B, n)
    ok = (fc[0] == st['total']) and st['beyond'] == v and st['split'] == split
    ndiff += (not ok)
    print("%s: largest Bad\\F0 met %d (row %d) on Z_%d at %s (level %s): II\\F0 %d, III\\F0 %d, N' %d, bad %d; floating point %d: %s"
          % (split, v, row, n, B, st['j0'], st['II0'], st['III0'], st['Np'], st['total'], fc[0], 'EQUAL' if ok else 'DIFFERENT'))
print('rows recounted: %d, differences: %d' % (len(seen), ndiff))
