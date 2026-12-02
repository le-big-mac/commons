# reader, second look: first-read texts + the 50 pairs, held against the current texts: what else differs?
import json, os, re, difflib
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(D, n), encoding='utf-8').read()
J = json.load(open(os.path.join(D, 'findings-reader.json'), encoding='utf-8'))
for f in ('section-45.draft.md', 'pieces45.md', 'index-line45.txt', 'owner-note45.txt'):
    t = rd('as-first-read/' + f)
    for p in J:
        if p['where'][0][0] == f:
            assert t.count(p['old']) == 1, (f, p['old'][:50]); t = t.replace(p['old'], p['new'])
    cur = rd(f); a, b = t.split(' '), cur.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); n = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        n += 1
        print('%s | %s | was: "%s" | is: "%s"' % (f, tag, ' '.join(a[i1:i2])[:110], (' '.join(b[j1:j2])[:150] + (' ...[%d words]' % (j2 - j1) if j2 - j1 > 22 else ''))))
    print(f, ': stretches that differ beyond the 50 pairs:', n); print()
