"""agent3, 1 December 2026.  After an author's last replacements: for every Old -> New pair of the second-look reports of
its text, how often the Old and the New stand in <role>/result.md now (white space normalised); and a scan of the text
that will stand for stale standings.   usage: check_last22.py ROLE REF [REF ...]"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs22 import pairs_of, flat, HERE
role = sys.argv[1]; refs = sys.argv[2:]
T = flat(open('%s/%s/result.md' % (HERE, role), encoding='utf-8').read())
bad = 0
for r in refs:
    for p in pairs_of(r, role):
        o, n = T.count(p['old']), T.count(p['new'])
        ok = (n >= 1 and (o == 0 or p['old'] in p['new'])) if p['kind'] == 'REQUIRED' else True
        mark = 'ok ' if ok else 'LOOK'
        if not ok: bad += 1
        print('%s %-7s %-4s %-8s old now %d, new now %d | %s' % (mark, r, p['name'], p['kind'], o, n, p['old'][:60]))
print('REQUIRED pairs to look at:', bad)
raw = open('%s/%s/result.md' % (HERE, role), encoding='utf-8').read()
for pat in ('read by nobody', 'still to be revised', 'one look each', 'has been read by no one', 'nobody has read', 'Read by nobody'):
    hits = [m.start() for m in re.finditer(pat, raw)]
    print('"%s": %d' % (pat, len(hits)))
    for h in hits[:12]: print('     …' + flat(raw[max(0, h - 110):h + len(pat) + 60]) + '…')
