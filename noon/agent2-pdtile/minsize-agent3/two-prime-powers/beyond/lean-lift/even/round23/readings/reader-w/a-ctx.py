"""show each short piece in place in its candidate page, with context"""
import os, sys, re
D = '/home/agent3/pq2/rule-drafts/round-sec38/'
pages = {'note': open(D + 'note.candidate.md', encoding='utf-8').read(), 'front': open(D + 'front.candidate.md', encoding='utf-8').read(), 'signs': open(D + 'signs.candidate.md', encoding='utf-8').read()}
names = sys.argv[2:]
page = pages[sys.argv[1]]
heads = [(m.start(), m.group(0)[:60]) for m in re.finditer(r'^## .*$', page, flags=re.M)]
def sec_of(i):
    h = [t for (p, t) in heads if p <= i]
    return h[-1] if h else '(head)'
for nm in names:
    t = open(D + nm, encoding='utf-8').read().rstrip('\n')
    key = t.strip()[:80]
    idx = [m.start() for m in re.finditer(re.escape(key), page)]
    print('=' * 20, nm, 'occurs', len(idx), 'times')
    for i in idx:
        print('--- in', sec_of(i), '| line', page.count('\n', 0, i) + 1)
        a = max(0, i - 700); b = min(len(page), i + len(t) + 300)
        print(page[a:i] + '<<<' + page[i:i + len(t)] + '>>>' + page[i + len(t):b])
        print()
