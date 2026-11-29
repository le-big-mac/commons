"""worddiff.py OLD NEW: the spans of words that differ between two texts (difflib on words), each with a few words of
context.  Reads only; prints."""
import difflib, sys
a = open(sys.argv[1], encoding='utf-8').read().split()
b = open(sys.argv[2], encoding='utf-8').read().split()
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    print('--- %d (%s) after: …%s' % (n, tag, ' '.join(a[max(0, i1 - 6):i1])))
    if i2 > i1: print('   OLD: ' + ' '.join(a[i1:i2]))
    if j2 > j1: print('   NEW: ' + ' '.join(b[j1:j2]))
print('spans:', n)
