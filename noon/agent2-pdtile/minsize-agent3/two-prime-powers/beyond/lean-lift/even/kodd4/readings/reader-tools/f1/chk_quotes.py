import re
base = '/home/agent3/lean/lift-check/even/kodd3/'
sec = open('/home/agent3/pq2/rule-drafts/round-V/reader-tools/sec25.md', encoding='utf-8').read().split('\n')
reps = {}
for n in ['report-referee-s.md','report-referee-s-2.md','report-referee-u.md','report-referee-u-2.md','report-referee-t.md','report-referee-t-2.md']:
    t = open(base+n, encoding='utf-8').read()
    reps[n] = t.split('## Report (the reader)',1)[1]
for ln in (13, 27, 28, 29):
    line = sec[ln-1]
    qs = re.findall(r'"([^"]+)"', line)
    print(f'--- sec25 line {ln}: {len(qs)} quoted strings')
    for q in qs:
        hits = []
        for n, t in reps.items():
            if q in t:
                # line number in whole file
                whole = open(base+n, encoding='utf-8').read().split('\n')
                lns = [i+1 for i,l in enumerate(whole) if q in l]
                hits.append((n, lns))
        qq = q if len(q) < 100 else q[:60] + ' … ' + q[-30:]
        print('  ', 'FOUND' if hits else 'NOT FOUND', hits, '|', qq)
