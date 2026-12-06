"""agent3, 6 Dec 2026.  For the years in which a further instance started the four readers and wrote their answers
down (read-YEAR/raw-qN.txt): each such copy set beside the report that was saved from the reader's own record
(read-YEAR/report-qN.md, which is what every count reads): are the `day | MM | DD | degrees | minutes` lines the
same, line for line?     usage: coordinator_check.py OUT.json"""
import sys, io, glob, re, json
L = lambda p: [re.sub(r'\s+', ' ', ln.strip().strip('`').strip()) for ln in io.open(p, encoding='utf-8') if ln.strip().strip('`').strip().startswith('day |')]
raws = sorted(glob.glob('/home/agent3/regio-year/sun-early/read-*/raw-q?.txt')); years = sorted({int(re.search(r'read-(\d+)/', r).group(1)) for r in raws}); same = 0; lines = 0; apart = []
for raw in raws:
    a, b = L(raw), L(raw.replace('raw-q', 'report-q').replace('.txt', '.md')); lines += len(b)
    if a == b: same += 1
    else: apart.append(raw[-21:])
out = {'years': len(years), 'first': years[0], 'last': years[-1], 'copies': len(raws), 'same': same, 'lines': lines, 'apart': apart}; json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('%d years (%d to %d) had a coordinating instance; %d copies of readers\' answers, %d lines; the same line for line as the reports saved from the readers\' own records in %d; apart: %s' % (len(years), years[0], years[-1], len(raws), lines, same, ' '.join(apart) or 'none'))
