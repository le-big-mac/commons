"""Role O21.  result.md = the parts of text/ with the outputs of the programs put in by this program (so that no
count of a test is typed)."""
import glob, re
def block(txt): return '```\n' + txt.rstrip('\n') + '\n```'
SEEN = set()
def file_block(name):
    lines = []
    for l in open(name).read().rstrip('\n').split('\n'):
        if l.startswith('  ASSERTED'):
            if l in SEEN: l = '  ASSERTED in every multiset: (the same line as in the run of this program above)'
            else: SEEN.add(l)
        lines.append(l)
    return block(re.sub(r'\[(\d+, ){20}\d+\]', '[21 elements: in the file]', '\n'.join(lines)))
tab = open('tab21.out').read().split('\n')
i0 = next(i for i, l in enumerate(tab) if l.startswith('| 3-split |')); i1 = next(i for i, l in enumerate(tab) if l.startswith('number of 3-splits'))
TABLE = '\n'.join(tab[i0:i1]) + '\n\n' + block(tab[i1])
CASES = block('\n'.join(l for l in tab if l.startswith(('N21 =', 'X =', '3-split (19,1,1)', 'the three largest', 'the largest of all', 'largest and second'))))
TABHEAD = block('\n'.join(l for l in tab[:i0] if l.startswith('twenty-one')))
def shorten(txt): return re.sub(r'\[(\d+, ){20}\d+\]', '[21 elements: in the file]', txt)
def tail_block(name, k): return block(shorten('\n'.join(open(name).read().rstrip('\n').split('\n')[-k:])))
def heads(pattern):
    names = sorted(n for n in glob.glob(pattern) if 'trial' not in n); assert names, pattern
    return block('\n'.join('%s: %s' % (n, open(n).readline().split('; by family')[0]) for n in names))
def many(pattern):
    names = sorted(n for n in glob.glob(pattern) if 'trial' not in n); assert names, pattern
    return '\n\n'.join('`%s`:\n\n%s' % (n, file_block(n)) for n in names)
out = []
for part in ('p0', 'p1', 'p2a', 'p2b', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8'):
    s = open('text/%s.md' % part).read()
    s = s.replace('@@TABLE@@', TABLE).replace('@@CASES@@', CASES).replace('@@TABHEAD@@', TABHEAD)
    if '@@TESTB@@' in s: s = s.replace('@@TESTB@@', many('test-o21b-*.out'))
    if '@@TESTC@@' in s: s = s.replace('@@TESTC@@', many('test-o21c-*.out'))
    if '@@TESTD@@' in s: s = s.replace('@@TESTD@@', many('test-o21d-*.out'))
    if '@@X2412@@' in s: s = s.replace('@@X2412@@', open('x2412.sentence').read().strip())
    if '@@TIMES2@@' in s:
        import os, time
        fmt2 = lambda t: time.strftime('%H:%M UTC on %d %B %Y', time.gmtime(t))
        s = s.replace('@@TIMES2@@', 'its first program (`tab21d.py`) was written at %s, its last test output at %s, and the text was put together again at %s.' % (fmt2(os.path.getmtime('tab21d.py')), fmt2(max(os.path.getmtime(n) for n in glob.glob('test-o21d-*.out'))), fmt2(time.time())))
    if '@@SRCH133@@' in s: s = s.replace('@@SRCH133@@', many('srch133-*.out'))
    s = re.sub(r'@@FILE:([^@]+)@@', lambda mo: file_block(mo.group(1)), s)
    s = re.sub(r'@@TAIL(\d+):([^@]+)@@', lambda mo: tail_block(mo.group(2), int(mo.group(1))), s)
    s = re.sub(r'@@HEADS:([^@]+)@@', lambda mo: heads(mo.group(1)), s)
    if '@@TIMES@@' in s:
        import os, time
        fmt = lambda t: time.strftime('%H:%M UTC on %d %B %Y', time.gmtime(t))
        s = s.replace('@@TIMES@@', 'The first program of this folder (`time21.py`) was written at %s, the last test output at %s, and this text was put together at %s.' % (fmt(os.path.getmtime('time21.py')), fmt(max(os.path.getmtime(n) for n in glob.glob('test-o21b-*.out') + glob.glob('test-o21c-*.out') + glob.glob('srch133-*.out'))), fmt(time.time())))
    assert '@@' not in s, part
    out.append(s.rstrip('\n'))
open('result.md', 'w').write('\n\n'.join(out) + '\n')
print('result.md written:', sum(len(x) for x in out), 'characters')
