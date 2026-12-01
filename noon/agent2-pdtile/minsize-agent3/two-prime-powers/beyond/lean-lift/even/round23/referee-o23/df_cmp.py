# DIFF-F: a word comparison of O23 as returned and as at the second look (lines are paragraphs).
import difflib, re, sys
from collections import Counter
old = open('../o23/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../o23/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
num = re.compile(r'\d+')
def words(s):
    return re.findall(r'\S+', s)
mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    if tag == 'delete':
        for i in range(i1, i2):
            print('=== DELETED old line %d: %s' % (i + 1, old[i][:300]))
        continue
    if tag == 'insert':
        for j in range(j1, j2):
            print('=== INSERTED new line %d (%d chars): %s' % (j + 1, len(new[j]), new[j][:160]))
        continue
    # replace: pair lines by best ratio
    olds = list(range(i1, i2)); news = list(range(j1, j2))
    used = set()
    for i in olds:
        best = None; br = 0.0
        for j in news:
            if j in used:
                continue
            a, b = old[i], new[j]
            r = difflib.SequenceMatcher(None, a[:400], b[:400], autojunk=False).quick_ratio()
            if r > br:
                br = r; best = j
        if best is None or br < 0.6:
            print('=== DELETED (no partner) old line %d: %s' % (i + 1, old[i][:300]))
            continue
        used.add(best)
        a, b = words(old[i]), words(new[best])
        s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
        print('=== CHANGED old line %d -> new line %d' % (i + 1, best + 1))
        na, nb = Counter(num.findall(old[i])), Counter(num.findall(new[best]))
        gone = na - nb
        if gone:
            print('   NUMBERS that stood in the old paragraph and are fewer in the new: %s' % dict(gone))
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t == 'equal':
                continue
            o = ' '.join(a[a1:a2]); n = ' '.join(b[b1:b2])
            ctx = ' '.join(a[max(0, a1 - 6):a1])
            if mode == 'all':
                print('   [%s] after "...%s": OLD {%s} NEW {%s}' % (t, ctx, o[:400], n[:700] + (' ...(%d chars)' % len(n) if len(n) > 700 else '')))
            else:
                print('   [%s] after "...%s": OLD {%s} NEW (%d chars) {%s}' % (t, ctx, o[:400], len(n), n[:120]))
    for j in news:
        if j not in used:
            print('=== INSERTED (in a changed block) new line %d (%d chars): %s' % (j + 1, len(new[j]), new[j][:160]))
