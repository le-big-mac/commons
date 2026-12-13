# Reader, third look: are the Old/New lines of my second report in the fifth form?  (my own parse of the saved report)
import io, re
rep = io.open('../third/mine/report-reader-1b.md', encoding='utf-8').read()
note = io.open('../third/note.md', encoding='utf-8').read()
prev = io.open('../second/note.md', encoding='utf-8').read()
i0 = rep.index('## Report of the hard reader, second look')
rep = rep[i0:]
def inner(t):
    t = t.strip()
    if t.startswith('``') and t.endswith('``'): return t[2:-2].strip()
    assert t.startswith('`') and t.endswith('`'), t[:50]
    return t[1:-1]
blocks = re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]
print('findings in the saved second report:', len(blocks))
for blk in blocks:
    m = re.match(r'\*\*(\d+)\. (\w+)\. \[([^\]]*)\]', blk)
    num, kind, where = int(m.group(1)), m.group(2), m.group(3)
    olds = [inner(l[len('- **Old:** '):]) for l in blk.split('\n') if l.startswith('- **Old:** ')]
    news = [inner(l[len('- **New:** '):]) for l in blk.split('\n') if l.startswith('- **New:** ')]
    if not olds:
        print('%2d %-9s [%s]: no Old/New lines' % (num, kind, where)); continue
    for o, n in zip(olds, news):
        print('%2d %-9s [%s]: Old in the fourth form %d time(s), in the fifth %d; New in the fifth %d time(s)' % (num, kind, where, prev.count(o), note.count(o), note.count(n)))
        if note.count(n) != 1:
            k = len(n)
            while k > 0 and n[:k] not in note: k -= 1
            print('     my New stands in the note up to its character %d of %d: "...%s" | then mine goes on: "%s..."' % (k, len(n), n[max(0, k - 60):k], n[k:k + 80]))
# the line under the title: what follows my New of finding 8?
a = note.index('Read twice, hard'); b = note.index('*\n', a)
print('line under the title from "Read twice, hard": %d characters' % (b - a))
io.open('old-standing-tail-3.txt', 'w', encoding='utf-8').write(note[a:b])
