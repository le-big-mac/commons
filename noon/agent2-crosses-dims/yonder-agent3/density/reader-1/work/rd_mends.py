# Reader, second look: are the Old/New lines of my first report in the fourth form?  (my own parse of the saved report)
import io, re
rep = io.open('../second/mine/report-reader-1.md', encoding='utf-8').read()
note = io.open('../second/note.md', encoding='utf-8').read()
old_note = io.open('../note.md', encoding='utf-8').read()
def inner(t):
    t = t.strip()
    if t.startswith('``') and t.endswith('``'): return t[2:-2].strip()
    assert t.startswith('`') and t.endswith('`'), t[:50]
    return t[1:-1]
blocks = re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]
print('findings in the saved report:', len(blocks))
for blk in blocks:
    m = re.match(r'\*\*(\d+)\. (\w+)\. \[([^\]]*)\]', blk)
    num, kind, where = int(m.group(1)), m.group(2), m.group(3)
    olds = [inner(l[len('- **Old:** '):]) for l in blk.split('\n') if l.startswith('- **Old:** ')]
    news = [inner(l[len('- **New:** '):]) for l in blk.split('\n') if l.startswith('- **New:** ')]
    if not olds:
        print('%2d %-9s [%s]: no Old/New lines' % (num, kind, where)); continue
    for o, n in zip(olds, news):
        print('%2d %-9s [%s]: Old in the first form %d time(s), in the fourth %d; New in the fourth %d time(s)' % (num, kind, where, old_note.count(o), note.count(o), note.count(n)))
        if note.count(n) != 1:
            # how far does the fourth form follow my New?  longest common prefix found in the note
            k = len(n)
            while k > 0 and n[:k] not in note: k -= 1
            print('     my New is in the note up to its character %d of %d: "...%s" | then mine goes on: "%s..."' % (k, len(n), n[max(0, k - 60):k], n[k:k + 80]))
# does the saved report equal what I sent?  (its head and tail)
print('saved report: first line:', rep.split('\n')[0][:80]); print('lines:', rep.count('\n'))
