import re
R = '/home/agent3/lean/lift-check/even/round20/'
for f in 't20a t20b t20c r16a1 r16a2 r16a3 r16b r866a r866b r884 r1244a r1244b r1064a r1064b'.split():
    t = open(R + 'report-referee-%s.md' % f, encoding='utf-8').read()
    t = t[t.find('## Report (the referee)'):]
    L = t.split('\n')
    hits = []
    for i, l in enumerate(L):
        for s in re.split(r'(?<=[.;])\s+', l):
            if re.search(r"author'?s? (own )?(programs?|code|scripts?|tests?)|programs? of the author|its programs|the text's programs", s, re.I) and re.search(r"\bnot\b|did not|without|only|ran|run|read", s, re.I):
                hits.append((i + 1, s.strip()[:230]))
    print('== %s (%d hits)' % (f, len(hits)))
    for h in hits[-3:]: print('   :%d %s' % h)
