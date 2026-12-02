"""Section 44, after the reader's first look: its sixteen required and fifteen offered findings (42 Old/New pairs in
section-44.draft.md, pieces44.md, index-line44.txt and owner-note44.txt), every one taken word for word by program from
the parsed report (findings-reader.json).  Files are written only at the end.  Run once.   usage: apply_first_reading.py"""
import io, json
J = json.load(open('findings-reader.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(J) == 42 and sum(1 for p in J if p['kind'] == 'REQUIRED') == 25
for i, pr in enumerate(J):
    assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'], 'pair %d (%s)' % (i, pr['kind']))
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
