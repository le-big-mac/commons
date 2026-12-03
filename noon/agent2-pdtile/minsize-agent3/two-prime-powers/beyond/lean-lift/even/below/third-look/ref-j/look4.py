# Small look-ups: heads of the text as returned; where the combination text has its dated corrections; every "read by nobody" of the final text; error files; asserts of last1.py.
import re, os
E = '/home/agent3/lean/lift-check/even/'
J = E + 'below/j/'
def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()
print('heads of result.as-returned.md:')
for ln in rd(J + 'result.as-returned.md').split('\n'):
    if ln.startswith('## '):
        print('   ' + ln[:90])
c = rd(E + 'kpairs/combination-pairs.final.md')
for s in ['After the reading of section 29', "This text's referee has not seen them", 'Taken, not rewritten', 'the referee itself worked out the rows', 'the four values that P3', 'The first line is P3']:
    i = c.replace('\n', ' ').find(s)
    heads = [(m.start(), m.group(0)) for m in re.finditer(r'^## .*$', c, re.M)]
    under = [h for p, h in heads if p < i]
    print('comb: %-45s at %6d, under head: %s' % (s[:45], i, under[-1][:40] if under else 'the head (before ## 1)'))
t = rd(J + 'result.final.md')
lines = t.split('\n')
print('\nevery "read by nobody" of the final text (line, words before and after):')
n = 0
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r'read by nobody', ln):
        n += 1
        print('  %2d. line %3d: …%s[[read by nobody]]%s…' % (n, i, ln[max(0, m.start() - 95): m.start()], ln[m.end(): m.end() + 60]))
print('\nerror files of the last round and others (bytes, content):')
for f in ['jlast.err', 'look2.err', 'checklast.err', 'checkrev.err', 'look1.err', 'jrev.err', 'checktext.err', 'jtable.err']:
    p = J + f
    if os.path.exists(p):
        print('   %-14s %3d bytes  %r' % (f, os.path.getsize(p), rd(p)[:40]))
    else:
        print('   %-14s missing' % f)
for f in ['last1.py', 'last2.py', 'append8.py']:
    s = rd(J + f)
    print('%s: %d lines; "assert": %d; ".count(": %d; "== 1": %d' % (f, s.count('\n'), s.count('assert'), s.count('.count('), s.count('== 1')))
print(rd(J + 'last2.py')[:1400])
print('---- head of last1.py')
print(rd(J + 'last1.py')[:1500])
