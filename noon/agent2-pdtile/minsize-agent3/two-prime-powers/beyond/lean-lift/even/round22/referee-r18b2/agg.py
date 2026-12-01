# agg.py -- adds up, over the output files of the referee's runs, the multisets, the failures, how often each clause
# was asserted, and the largest value of each key (the lines of the programs' summaries).
import glob, re, collections

files = sorted(glob.glob('*.out'))
ass = collections.Counter()
mxv = {}
tot = collections.Counter()
for f in files:
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        m = re.match(r'SUMMARY (.*?): multisets (\d+), failures (\d+)', line)
        if m:
            kind = 'row (twenty-two)' if 'mode' in m.group(1) or 'big25' in m.group(1) else \
                ('fourteen alone' if 'm 14' in m.group(1) else 'eighteen alone')
            tot[kind] += int(m.group(2))
            tot['failures'] += int(m.group(3))
            print('%-28s %s' % (f, line))
            continue
        if line.startswith('FAIL') or line.startswith('RECORD') or line.startswith('HYPFAIL') or line.startswith('ABOVE'):
            print('!!', f, line[:200])
        m = re.match(r'asserted (.*) (\d+)$', line)
        if m:
            ass[m.group(1)] += int(m.group(2))
            continue
        m = re.match(r'(.*\S) (-?\d+)$', line)
        if m and not line.startswith('multisets') and not line.startswith('SUMMARY'):
            key = m.group(1)
            v = int(m.group(2))
            if key not in mxv or v > mxv[key]:
                mxv[key] = v
print()
for k in sorted(tot):
    print('TOTAL', k, tot[k])
print()
for k in sorted(ass):
    print('ASSERTED %6d  %s' % (ass[k], k))
print()
for k in sorted(mxv):
    if any(w in k for w in ('overall', 'under', '(H)', 'eighteen', 'fourteen', 'Y (', 'Z (', 'Z-Y', 'Y minus', 'P+P')):
        print('MAX %8d  %s' % (mxv[k], k))
