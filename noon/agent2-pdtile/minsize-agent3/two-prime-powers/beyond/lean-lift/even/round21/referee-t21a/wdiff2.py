# Second look: word-level differences between a line of the text as returned and a line of the text as at the second look.
# usage: wdiff2.py OLDLINE:NEWLINE [OLDLINE:NEWLINE ...]     (line numbers from 1)
import sys, difflib

OLD = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-returned.md', encoding='utf-8').read().split('\n')
NEW = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
for arg in sys.argv[1:]:
    a, b = arg.split(':')
    o = OLD[int(a) - 1].split(' ')
    n = NEW[int(b) - 1].split(' ')
    sm = difflib.SequenceMatcher(None, o, n, autojunk=False)
    print("=== old line %s -> new line %s (%d -> %d words)" % (a, b, len(o), len(n)))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        print("  [%s] OLD: %s" % (tag, ' '.join(o[i1:i2])[:1500]))
        print("        NEW: %s" % ' '.join(n[j1:j2])[:1500])
