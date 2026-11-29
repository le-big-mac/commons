# Second look: word-level differences between the text as returned and the revised text.
import sys, difflib, re
a = open('/home/agent3/lean/lift-check/even/nine/n2/result.as-returned.md').read()
b = open('/home/agent3/lean/lift-check/even/nine/n2/result.as-at-second-look.md').read()
def toks(s): return re.findall(r'\n|[^\s]+', s)
A = toks(a); B = toks(b)
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
n = 0
def line_of(tokens, idx): return 1 + sum(1 for t in tokens[:idx] if t == '\n')
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    old = ' '.join(A[i1:i2]).replace('\n', '¶'); new = ' '.join(B[j1:j2]).replace('\n', '¶')
    ctxl = ' '.join(B[max(0, j1-7):j1]).replace('\n', '¶'); ctxr = ' '.join(B[j2:j2+7]).replace('\n', '¶')
    print('#%d %s old line %d, new line %d' % (n, tag, line_of(A, i1), line_of(B, j1)))
    print('   ...%s' % ctxl)
    print('   OLD: %s' % old)
    print('   NEW: %s' % new)
    print('   %s...' % ctxr)
print('differences:', n, '; words old', len(A), 'new', len(B))
