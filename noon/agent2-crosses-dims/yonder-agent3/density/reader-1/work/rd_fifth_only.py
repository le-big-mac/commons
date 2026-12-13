# Reader, third look: is the fifth form exactly the fourth form with my 14 changes and four additions of the author's?
import io, re, difflib
rep = io.open('../third/mine/report-reader-1b.md', encoding='utf-8').read(); rep = rep[rep.index('## Report of the hard reader, second look'):]
s = io.open('../second/note.md', encoding='utf-8').read(); fifth = io.open('../third/note.md', encoding='utf-8').read()
def inner(t):
    t = t.strip()
    if t.startswith('``') and t.endswith('``'): return t[2:-2].strip()
    return t[1:-1]
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    olds = [inner(l[len('- **Old:** '):]) for l in blk.split('\n') if l.startswith('- **Old:** ')]
    news = [inner(l[len('- **New:** '):]) for l in blk.split('\n') if l.startswith('- **New:** ')]
    for o, n in zip(olds, news):
        assert s.count(o) == 1; s = s.replace(o, n)
# what is left between (fourth + my words) and the fifth form
sm = difflib.SequenceMatcher(None, s, fifth, autojunk=False)
k = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    k += 1
    print('%d. %s: taken out %d characters: %r' % (k, tag, i2 - i1, s[i1:i2][:120]))
    print('     put in %d characters: %r ... %r' % (j2 - j1, fifth[j1:j2][:150], fifth[j1:j2][-90:]))
print('differences left:', k)
