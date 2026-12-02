"""Section 45, after the reader's first look: its seventeen required and nine offered findings (50 Old/New pairs in
section-45.draft.md, pieces45.md, index-line45.txt and owner-note45.txt), every one taken word for word by program from
the parsed report (findings-reader.json).  Files are written only at the end.  Run once.   usage: apply_first_reading.py"""
import io, json
J = json.load(open('findings-reader.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(J) == 50 and sum(1 for p in J if p['kind'] == 'REQUIRED') == 27 and sum(1 for p in J if p['kind'] == 'OFFERED') == 23
for i, pr in enumerate(J):
    assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'], 'pair %d (%s, finding %s)' % (i, pr['kind'], pr['name']))
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
