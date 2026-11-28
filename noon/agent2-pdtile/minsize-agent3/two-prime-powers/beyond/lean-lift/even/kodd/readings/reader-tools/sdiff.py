# Reader's tool: sentence-level difference of two texts (which pieces went, which came).
import sys, re, difflib
def pieces(p):
    s = open(p, encoding='utf-8').read()
    return [x.strip() for x in re.split(r'(?<=[.;:])\s+', s) if x.strip()]
a, b = pieces(sys.argv[1]), pieces(sys.argv[2])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    print('--- change', n, tag)
    for x in a[i1:i2]: print('   OLD:', x[:230])
    for x in b[j1:j2]: print('   NEW:', x[:230])
print('pieces old', len(a), 'new', len(b), 'changed places', n)
