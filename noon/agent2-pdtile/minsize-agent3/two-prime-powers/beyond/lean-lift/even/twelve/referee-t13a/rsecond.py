# second look: apply the author's pairs to the text as returned and compare with the revised text
import re, difflib
base = '/home/agent3/lean/lift-check/even/twelve/t13/'
old = open(base + 'result.as-returned.md').read()
new = open(base + 'result.md').read()
pairs = []
for f in ('revise-pairs-1.txt', 'revise-pairs-2.txt'):
    t = open(base + f).read()
    for m in re.finditer(r'@@OLD\n(.*?)\n@@NEW\n(.*?)\n@@END\n', t, re.S):
        pairs.append((m.group(1), m.group(2)))
print('pairs:', len(pairs))
cur = old
for i, (a, b) in enumerate(pairs, 1):
    c = cur.count(a)
    if c != 1: print('pair', i, 'old text found', c, 'times')
    cur = cur.replace(a, b)
print('placeholders left in my application:', re.findall(r'@@[A-Z0-9]+@@', cur))
# compare with the revised text outside the placeholders
sm = difflib.SequenceMatcher(None, cur, new, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print(tag, 'mine[%d:%d]=%r' % (i1, i2, cur[i1:i2][:80]), '-> text: %d characters, begins %r' % (j2 - j1, new[j1:j2][:160]))
print('lengths: as returned', len(old), 'after pairs', len(cur), 'revised', len(new))
