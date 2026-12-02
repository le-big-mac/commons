# Referee's tally over the output files of refpairs/refgen/refgen2: pairs checked and failures by run,
# and by case the number of pairs checked and the largest |PP| met with the number of the case.
import re, sys, glob

runs = sys.argv[1:]
tot = 0
fails = 0
cases = {}
for f in runs:
    n = None
    for line in open(f, encoding='utf-8'):
        m = re.match(r'^total pairs checked: (\d+); assertion failures: (\d+)', line)
        if m:
            n = int(m.group(1))
            tot += n
            fails += int(m.group(2))
            continue
        m = re.match(r'^(C\S.*?)\s+(\d+)\s+(-?\d+)\s+frame\s+(-?\d+)\s+number\s+(\d+)\s+Z_(\d+)', line)
        if m:
            c = m.group(1).strip()
            cnt, best, frame, num, mod = (int(m.group(k)) for k in (2, 3, 4, 5, 6))
            s = cases.setdefault(c, [0, -1, None, None, None, None])
            s[0] += cnt
            if best > s[1]:
                s[1], s[2], s[3], s[4], s[5] = best, frame, num, mod, f
    first = open(f, encoding='utf-8').readline().strip()
    print('%-22s pairs checked %6s   %s' % (f, n, first[:110] if first.startswith('mode') else ''))
print('all runs: pairs checked %d, assertion failures %d' % (tot, fails))
print('| case | pairs checked | largest \\|PP\\| met | frame there | number of the case there | modulus | run |')
print('|---|---|---|---|---|---|---|')
for c in sorted(cases, key=lambda k: -cases[k][1]):
    s = cases[c]
    print('| %s | %d | %d | %d | %d | %d | %s |' % (c, s[0], s[1], s[2], s[3], s[4], s[5]))
print('sum over the cases: %d' % sum(s[0] for s in cases.values()))
