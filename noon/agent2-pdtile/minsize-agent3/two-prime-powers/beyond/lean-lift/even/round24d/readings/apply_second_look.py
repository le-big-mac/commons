"""Section 46, after the reader's second look: its nine required and eight offered findings (21 replacements), taken
word for word by program from the second report: the pairs that parse_findings46.py reads (findings-second.json;
the two pairs of finding 9 are for the reader's own draft of the paragraph on the reading,
read46-draft-of-the-reader.txt) and the two pairs whose "Old" carries a file letter.  Then the paragraph on the
reading is made: the reader's draft as corrected, my sentence on what I did, the reader's own sentences on its second
look (taken from its second report), and my last sentence.  Files are written only at the end.  Run once.
usage: apply_second_look.py"""
import io, json, re
J = json.load(open('findings-second.json')); TXT = {}; done = []
FILES = {'S': 'section-46.draft.md', 'P': 'pieces46.md', 'I': 'index-line46.txt', 'O': 'owner-note46.txt'}; D = 'read46-draft-of-the-reader.txt'
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(J) == 19 and sum(1 for p in J if p['kind'] == 'REQUIRED') == 11 and sum(1 for p in J if p['kind'] == 'OFFERED') == 8
n = 0
for i, pr in enumerate(J):
    if pr['name'] == '9':
        assert pr['where'] == []; rep(D, pr['old'], pr['new'], 'pair %d (REQUIRED, finding 9, in the reader\'s draft)' % i); n += 1; continue
    assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'], 'pair %d (%s, finding %s)' % (i, pr['kind'], pr['name'])); n += 1
R = io.open('report-reader-2.md', encoding='utf-8').read(); R = R[R.index('## Report (the reader)'):]
lab = re.findall(r'(?m)^Old \(([SPIO])\): ``(.+?)``\nNew: ``(.+?)``$', R, flags=re.S); assert len(lab) == 2 and [l[0] for l in lab] == ['I', 'P']
for L, old, new in lab: rep(FILES[L], old, new, 'labelled pair (OFFERED, finding 15)'); n += 1
assert n == 21, n
k = R.index('## Sentences for the paragraph on the reading'); e = R.index('## What I did not do'); sent = R[k:e].split('\n', 1)[1].strip()
assert sent.startswith('At a second look the reader rebuilt the four files') and sent.endswith('it offered eight more.') and '\n' not in sent
load(D); d = TXT[D].strip(); assert d.startswith('Read on 2 December, before it went up, by a fresh instance') and d.endswith('or of the running list.') and '\n' not in d
read = d + " All twenty-two required changes and the thirteen offered ones are made, in the reader's words. " + sent + " These nine and the eight offered ones are made as well, in the reader's words; as made, nobody has read them."
TXT['read46.txt'] = read + '\n'; done.append('read46.txt: made (%d words)' % len(read.split()))
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files;', n, 'replacements of the reader')
