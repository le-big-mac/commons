"""Section 45, after the reader's second look: its six required and four offered findings (14 replacements), taken word
for word by program from the parsed report (findings-second.json).  The reader's sentence on its second look goes to
the end of the paragraph on the reading, with one sentence of mine after it; the paragraph is then made again from the
first report's draft (as make_read45.py does), and the one replacement that the second look names for the draft's part
is applied to it.  Run once.   usage: apply_second_look.py"""
import io, json
J = json.load(open('findings-second.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(J) == 14 and sum(1 for p in J if p['kind'] == 'REQUIRED') == 10
assert [x[0] for x in J[7]['where']] == ['read45.txt'] and sorted(x[0] for x in J[10]['where']) == ['read45-mine.txt', 'read45.txt']
for i, pr in enumerate(J):
    if i == 7: continue                                   # in the part of the paragraph that comes from the first report's draft: below
    f = 'read45-mine.txt' if i == 10 else pr['where'][0][0]
    if i != 10: assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(f, pr['old'], pr['new'], 'second look, pair %d (%s, finding %s)' % (i, pr['kind'], pr['name']))
r = io.open('report-reader-2.md', encoding='utf-8').read(); k = r.index('## One sentence for the end of the paragraph of (b)'); e = r.index('## What this look did not do')
sent = r[k:e].split('\n', 1)[1].strip(); assert sent.startswith('At a second look, with the map\'s folder open to it, the reader found all fifty replacements') and '\n' not in sent
TXT['read45-mine.txt'] = TXT['read45-mine.txt'].strip() + ' ' + sent + ' The four further changes that it offered are made as well; as made, nobody has read these ten.\n'; done.append('read45-mine.txt: the sentence on the second look, and one of mine')
r1 = io.open('report-reader.md', encoding='utf-8').read(); k = r1.index('## Draft for `@@READ45@@`'); e = r1.index('## What I did not do')
d = r1[k:e].split('\n', 1)[1].strip(); assert d.startswith('Read on 2 December, before it went up, by a fresh instance') and '\n' not in d
TXT['read45.txt'] = d + ' ' + TXT['read45-mine.txt'].strip() + '\n'
rep('read45.txt', J[7]['old'], J[7]['new'], 'second look, pair 7 (REQUIRED), in the paragraph as made again')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
