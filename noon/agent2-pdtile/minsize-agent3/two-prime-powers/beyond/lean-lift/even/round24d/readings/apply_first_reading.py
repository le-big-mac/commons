"""Section 46, after the reader's first look: its twenty-two required and thirteen offered findings, every Old/New pair
taken word for word by program from the report: the pairs that parse_findings46.py reads (findings-reader.json) and
the pairs whose "Old" carries a file letter ("Old (S): ..."), which that parser does not read.  One pair (the stretch
"exactly 376 by R20b") stands once in each of two files and is made in both.  Files are written only at the end.
Run once.   usage: apply_first_reading.py"""
import io, json, re
J = json.load(open('findings-reader.json')); TXT = {}; done = []
FILES = {'S': 'section-46.draft.md', 'P': 'pieces46.md', 'I': 'index-line46.txt', 'O': 'owner-note46.txt'}
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(J) == 40 and sum(1 for p in J if p['kind'] == 'REQUIRED') == 26 and sum(1 for p in J if p['kind'] == 'OFFERED') == 14
n = 0
for i, pr in enumerate(J):
    assert all(w[1] == 1 for w in pr['where']), (i, pr['where'])
    for w in pr['where']:
        rep(w[0], pr['old'], pr['new'], 'pair %d (%s, finding %s)' % (i, pr['kind'], pr['name'])); n += 1
R = io.open('report-reader.md', encoding='utf-8').read(); R = R[R.index('## Report (the reader)'):]
lab = re.findall(r'(?m)^Old \(([SPIO])\): ``(.+?)``\nNew: ``(.+?)``$', R, flags=re.S)
assert len(lab) == 7, len(lab)
kinds = {}
for m in re.finditer(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED)', R): kinds[int(m.group(1))] = (m.group(2), m.start())
def finding_of(pos): return max((k for k, (kd, p) in kinds.items() if p < pos), key=lambda k: kinds[k][1])
for L, old, new in lab:
    pos = R.index('Old (%s): ``%s``' % (L, old)); k = finding_of(pos)
    rep(FILES[L], old, new, 'labelled pair (%s, finding %d)' % (kinds[k][0], k)); n += 1
assert n == 48, n
# my own, at the reader's remark under its finding 32: "(1 at even odds)" beside "(two at even odds)"
load('section-46.draft.md'); assert TXT['section-46.draft.md'].count('(1 at even odds)') == 2
TXT['section-46.draft.md'] = TXT['section-46.draft.md'].replace('(1 at even odds)', '(one at even odds)'); done.append('section-46.draft.md: my own: "(1 at even odds)" -> "(one at even odds)", twice (the reader\'s remark under its finding 32)')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files;', n, 'replacements of the reader')
