import io, difflib
D = '/home/agent3/pq2/rule-drafts/round-clock-short/'
OL = io.open(D + 'old-short-account.md.txt', encoding='utf-8').read().split('\n')
NL = io.open(D + 'new-short-account.md.txt', encoding='utf-8').read().split('\n')
def wd(a, b, label):
    a, b = a.split(), b.split()
    print('==', label)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != 'equal':
            print('  %-7s OLD: %s\n          NEW: %s' % (tag, ' '.join(a[i1:i2])[:400], ' '.join(b[j1:j2])[:400]))
wd(OL[14], NL[16], 'sentence above the table')
# the unbracketed words of the old paragraph under the table against the new paragraph under the table
import re
unbr = re.sub(r'\s*\[[^\]]*\]', '', OL[39])
print('== old paragraph under the table, brackets taken out:\n  ', unbr)
wd(unbr, NL[41], 'old unbracketed words under the table / new first paragraph under the table')
# sentences of the new "Where to read more" that stand word for word in the old one
for s in re.split(r'(?<=\.) (?=[A-Z])', NL[57]):
    print('  [%s] %s' % ('in old' if s in OL[45] else 'NOT in old', s[:110]))
