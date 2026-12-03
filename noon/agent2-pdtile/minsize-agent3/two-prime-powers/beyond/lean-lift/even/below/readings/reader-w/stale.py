import re, sys
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
pats = [r'given even m ≥ \d+', r'even m ≥ 26', r'for even m ≥ 1\d', r'(still|stays|remains|is|as) (open|not proved|unproved|unknown|not known)[^.]{0,80}even', r'even[^.]{0,100}(still open|is open|stays open|remains open|not proved|unproved|not known|is unknown|as open as)', r'best that is proved', r'twenty-six', r'sufficiently large even', r'how large', r'even number[^.]{0,80}not (yet )?proved', r'not proved[^.]{0,80}even number', r'no m .from which', r'not made explicit', r'1\.56/√m']
rx = re.compile('|'.join('(?:%s)' % p for p in pats))
cap = int(sys.argv[1])
for name in sys.argv[2:]:
    t = open(D + name, encoding='utf-8').read()
    lines = t.split('\n')
    head = ''
    hits = []
    for i, l in enumerate(lines):
        if l.startswith('## '): head = l[:50]
        if head.startswith('## 50.'): continue
        ms = list(rx.finditer(l))
        if not ms: continue
        if '@@NOW@@' in l: 
            # check hits AFTER the last NOW mark far away, or before first mark more than 6000 chars
            continue
        hits.append((i+1, head, [l[max(0,m.start()-150):m.end()+110] for m in ms[:2]], len(ms)))
    print('=====', name, 'lines with a hit and no new bracket:', len(hits))
    for i, head, cs, n in hits[:cap]:
        print('--- line %d [%s] hits %d' % (i, head, n))
        for c in cs: print('     …' + c + '…')
