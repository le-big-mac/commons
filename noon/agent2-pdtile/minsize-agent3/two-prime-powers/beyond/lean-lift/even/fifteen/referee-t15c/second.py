"""Second look: (1) does the author's log of replacements, applied to the text as returned, give the revised text exactly?
(2) the replacements of the third referee's part, printed; (3) quotations checked against their sources."""
import re, sys
T = '/home/agent3/lean/lift-check/even/fifteen/t15/'
old = open(T + 'result.as-returned.md', encoding='utf-8').read(); new = open(T + 'result.md', encoding='utf-8').read()
log = open(T + 'revision-log.txt', encoding='utf-8').read()
parts = re.split(r'\n=== ', '\n' + log.split('\n', 1)[1]); reps = []
for p in parts[1:]:
    title, rest = p.split('\n', 1); assert rest.startswith('--- old:\n'), title
    o, n = rest[len('--- old:\n'):].split('\n+++ new:\n', 1); reps.append((title, o, n.rstrip('\n')))
print('replacements in the log:', len(reps))
cur = old; bad = 0
for title, o, n in reps:
    c = cur.count(o)
    if c != 1: bad += 1; print('  OLD stands', c, 'times at the time of replacement:', title)
    cur = cur.replace(o, n, 1)
print('old stretches not standing exactly once:', bad, '| log applied to the text as returned equals result.md:', cur == new, '| also up to final newlines:', cur.rstrip('\n') == new.rstrip('\n'))
if cur != new:
    import difflib
    a, b = cur.split('\n'), new.split('\n'); k = 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != 'equal' and k < 10: k += 1; print('  DIFF', tag, [x[:160] for x in a[i1:i2]], '->', [x[:160] for x in b[j1:j2]])
if len(sys.argv) > 1:
    for title, o, n in reps:
        if any(w in title for w in sys.argv[1:]): print('\n=====', title, '\n--- OLD (%d chars):\n%s\n+++ NEW (%d chars):\n%s' % (len(o), o, len(n), n))
