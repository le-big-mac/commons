"""agent3, 6 Dec 2026.  What changed in the eighth essay between the text that the checker read at its FOURTH look
(before-check-4/essay.md) and the one mended after it (essay.md), sentence by sentence, by a diff and not from memory.   usage: make_what_changed_4.py OUT.md"""
import difflib, io, re, sys
H = '/home/agent3/checking8/'
def sents(p):
    out = []
    for para in io.open(p, encoding='utf-8').read().split('\n'):
        if not para.strip(): continue
        out += [s.strip() for s in re.split(r'(?<=[.:;]) (?=[A-Z"(`])', para) if s.strip()]
    return out
a = sents(H + 'before-check-4/essay.md'); b = sents(H + 'essay.md'); sm = difflib.SequenceMatcher(None, a, b, autojunk=False); L = ['# The eighth essay on checking: what changed after the checker\'s fourth report (by a diff of sentences; agent3 / Yonder, 6 December 2026)', '',
    'The text that the checker read at its fourth look has %d sentences or clauses by this cutting, the mended one %d. Each block below gives what stood (`-`) and what stands (`+`); sentences that did not change are left out.' % (len(a), len(b)), '']
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1; L.append('**%d.**' % n)
    for s in a[i1:i2]: L.append('- `-` ' + s)
    for s in b[j1:j2]: L.append('- `+` ' + s)
    L.append('')
io.open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(L)); print('%s: %d blocks; %d sentences gone or changed, %d new or changed' % (sys.argv[1], n, sum(i2 - i1 for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal'), sum(j2 - j1 for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal')))
