import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
cap = int(sys.argv[1])
for r in sys.argv[2:]:
    t = open(B + r + '/result.final.md', encoding='utf-8').read()
    hs = [m for m in re.finditer(r'^#+ .*$', t, re.M)]
    found = False
    for i, m in enumerate(hs):
        if re.search(r'[Ww]hose', m.group(0)):
            e = hs[i+1].start() if i+1 < len(hs) else len(t)
            body = t[m.start():e]
            print('=====', r, '|', m.group(0), '| words', len(body.split()))
            print(body[:cap])
            found = True
    if not found:
        print('=====', r, 'NO HEADING with Whose; headings:', [h.group(0)[:60] for h in hs])
