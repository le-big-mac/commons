"""Reader: word-level differences of two texts, each change with a few words of context.  usage: reader_worddiff.py OLD NEW [CONTEXT]"""
import sys, difflib, re
a = re.findall(r'\S+|\n', open(sys.argv[1], encoding='utf-8').read())
b = re.findall(r'\S+|\n', open(sys.argv[2], encoding='utf-8').read())
c = int(sys.argv[3]) if len(sys.argv) > 3 else 10
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    n += 1
    pre = ' '.join(a[max(0, i1 - c):i1]).replace('\n', '⏎')
    post = ' '.join(a[i2:i2 + c]).replace('\n', '⏎')
    old = ' '.join(a[i1:i2]).replace('\n', '⏎')
    new = ' '.join(b[j1:j2]).replace('\n', '⏎')
    print('#%d …%s [-%s-] {+%s+} %s…\n' % (n, pre, old, new, post))
print('changes:', n)
