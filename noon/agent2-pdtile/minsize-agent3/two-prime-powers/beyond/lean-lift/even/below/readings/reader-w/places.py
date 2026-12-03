import re, sys
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
before = int(sys.argv[1])
for name in sys.argv[2:]:
    t = open(D + name, encoding='utf-8').read()
    # locate section 50 start to skip its body
    s50 = t.find('## 50. Added @@NOW@@')
    e50 = len(t) if s50 >= 0 else -1
    if s50 >= 0:
        m = re.search(r'\n## ', t[s50+5:])
        e50 = s50 + 5 + m.start() if m else len(t)
    ms = [m.start() for m in re.finditer(r'@@NOW@@', t)]
    print('=====', name, 'marks', len(ms), 'sec50 at', s50, 'to', e50)
    last = -10**9
    for p in ms:
        if s50 <= p < e50: continue
        if p - last < 300: 
            last = p; continue
        last = p
        # sec heading before p
        hs = [h for h in re.finditer(r'^## .{0,70}', t[:p], re.M)]
        head = hs[-1].group(0) if hs else ''
        a = max(0, p - before)
        ctx = t[a:p+90].replace('\n', ' ⏎ ')
        print('--- under [%s] @%d' % (head[:60], p))
        print('   …' + ctx + '…')
