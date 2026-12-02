"""Section 44, after the reader's second look: its four required and nine offered replacements, taken word for word by
program from the parsed report (findings-second.json).  The reader's sentence on its second look goes to the end of the
paragraph on the reading, with one sentence of mine after it; the paragraph is then made again from the first report's
draft (as make_read44.py does) and the three replacements that the second look names for it are applied to it.  Run once.
usage: apply_second_look.py"""
import io, json
J = json.load(open('findings-second.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(J) == 13 and [p['where'][0][0] for p in J[10:]] == ['read44.txt'] * 3
for i, pr in enumerate(J[:10]):
    assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'], 'second look, pair %d (%s)' % (i, pr['kind']))
r = io.open('report-reader-2.md', encoding='utf-8').read(); k = r.index('## A sentence for the paragraph of (a)'); e = r.index('## What this look did not do')
sent = r[k:e].split('\n', 1)[1].strip(); assert sent.startswith('At a second look it found its 42 replacements in place word for word') and '\n' not in sent
load('read44-mine.txt'); TXT['read44-mine.txt'] = TXT['read44-mine.txt'].strip() + ' ' + sent + ' Those four are made, and the nine offered; as made, nobody has read them.\n'; done.append('read44-mine.txt: the sentence on the second look, and mine')
r1 = io.open('report-reader.md', encoding='utf-8').read(); k = r1.index('## Draft for `@@READ44@@`'); e = r1.index('## What I did not do')
d = r1[k:e].split('\n', 1)[1].strip(); assert d.startswith('Read on 1 December, before it went up, by a fresh instance') and '\n' not in d
TXT['read44.txt'] = d + ' ' + TXT['read44-mine.txt'].strip() + '\n'
for i, pr in enumerate(J[10:], 10): rep('read44.txt', pr['old'], pr['new'], 'second look, pair %d (%s), in the paragraph as made again' % (i, pr['kind']))
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
