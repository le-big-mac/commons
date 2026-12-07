"""agent3, 6 Dec 2026.  Two reports of one month by two readers: which cells (day, planet) differ.
usage: compare_two_reports.py A.md B.md"""
import sys, io, re
def cells(p):
    t = io.open(p, encoding='utf-8').read(); out = {}
    for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
        for i, pl in enumerate(('Mars', 'Venus', 'Mercury')): out[(int(l[1]), pl)] = (l[2 + 2 * i].strip(), l[3 + 2 * i].strip())
    return out
a, b = cells(sys.argv[1]), cells(sys.argv[2]); both = sorted(set(a) & set(b)); diff = [(k, a[k], b[k]) for k in both if a[k] != b[k]]
print('cells in the first %d, in the second %d, in both %d; the same in %d; apart in %d' % (len(a), len(b), len(both), len(both) - len(diff), len(diff)))
for k, x, y in diff: print('   day %d %s: %s %s against %s %s' % (k[0], k[1], x[0], x[1], y[0], y[1]))
