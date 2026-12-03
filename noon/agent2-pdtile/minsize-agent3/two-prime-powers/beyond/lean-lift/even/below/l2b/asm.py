# asm.py -- puts result.md together from result.src.md and the outputs; asserts the result lines of the runs
import re, os, glob, hashlib, subprocess, time
src = open('result.src.md').read()


def rd(f):
    return open(f).read()


def one(pat, txt):
    mm = re.findall(pat, txt, re.M)
    assert len(mm) == 1, (pat, len(mm))
    return mm[0]


p1 = rd('p1-circ-201-602.out'); p2 = rd('p2-circ-601-602.out'); p3 = rd('p3-circ.out')
assert '# RESULT: sizes 201 to 602: rows that fail: 0' in p1 and 'FAILS' not in p1
assert '# RESULT: no family function above its bound at the sizes 601 602' in p2 and 'FAILS' not in p2
assert 'RESULT: every estimate of (P3) holds' in p3 and 'FAILS' not in p3
for f, w in (('t_test-circ.out', 'RESULT: TEST ON T200 PASSED'), ('t_test-star.out', 'RESULT: TEST ON T200 PASSED'),
             ('p1-star-201-602.out', 'rows that fail: 0'), ('p2-star-601-602.out', 'no family function above'),
             ('p3-star.out', 'every estimate of (P3) holds'), ('cover_check.out', 'RESULT: cover of the heavy rows holds'),
             ('p2mono-601-660.out', 'no family function rises'), ('test-rows-603-800.out', 'rows that fail: 0'),
             ('far-all-603-702.out', 'no row above its bound'), ('far-all-1000.out', 'no row above its bound'),
             ('far-all-1400-2001.out', 'no row above its bound'), ('far-grid-3800.out', 'no row above its bound'),
             ('far-grid-10000.out', 'no row above its bound'), ('fprime-test.out', 'no row above the estimate of its case'), ('fprime-test-10000.out', 'no row above the estimate of its case'), ('p2-test-far.out', 'no family function above'),
             ('d-p1-circ-nu026791.out', 'rows that fail: 0'), ('d-p1-circ-uB695.out', 'rows that fail: 0'),
             ('d-p1-circ-U2392.out', 'rows that fail: 0'), ('d-p1-star-nu011654.out', 'rows that fail: 0'),
             ('d-p2-star-nu011654.out', 'no family function above'), ('d-p3-star-nu011654.out', 'every estimate of (P3) holds'),
             ('d-p2-circ-nu03281-U25.out', 'SOME FAMILY FAILS'), ('d-p2-circ-nu03281-U2531.out', 'SOME FAMILY FAILS'),
             ('d-p3-circ-nu03281-U2531.out', 'AN ESTIMATE FAILS'), ('room-circ.out', 'RESULT: room.py done')):
    assert w in rd(f), (f, w)
for f in glob.glob('*.err'):
    assert os.path.getsize(f) == 0, f
NP1 = one(r'^# first splits formed: (\d+);', p1)
NFAM = one(r'^# m = 601: families (\d+);', p2)
assert NFAM == one(r'^# m = 602: families (\d+);', p2)
sha = hashlib.sha256(open('/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv', 'rb').read()).hexdigest()
assert sha == '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3'
rows = ['| kind | largest share | at the size | row |', '|---|---|---|---|']
for l in p1.split('\n'):
    if l.startswith('# WORST'):
        f = l.split('\t')
        rows.append('| %s | %s | %s | %s |' % (f[1], f[2], f[3], f[4]))
assert len(rows) == 18
P1W = '\n'.join(rows)


def block(lines):
    return '```\n' + '\n'.join(lines) + '\n```'


P2L = block([l for l in p2.split('\n') if l.startswith('m = ') or l.startswith('# m = ') or l.startswith('# RESULT')])
P3L = block([l for l in p3.split('\n') if l.strip()])
COV = block([l for l in rd('cover_check.out').split('\n') if l.strip()])
ROOM = block([l for l in rd('room-circ.out').split('\n') if l.strip()])
first = min(os.path.getmtime(f) for f in glob.glob('*') if os.path.isfile(f) and f not in ('result.md',))
firstname = [f for f in glob.glob('*') if os.path.isfile(f) and os.path.getmtime(f) == first][0]
now = time.time()
fmt = lambda t: time.strftime('%H:%M UTC on %Y-%m-%d', time.gmtime(t))
TIMES = 'the oldest file of this folder that still has its first stamp is `%s`, stamped %s; this text was put together at %s.' % (firstname, fmt(first), fmt(now))
out = src
for k, v in (('@@NP1@@', NP1), ('@@NFAM@@', NFAM), ('@@SHA@@', sha), ('@@P1WORST@@', P1W), ('@@P2LINES@@', P2L),
             ('@@P3LINES@@', P3L), ('@@COVER@@', COV), ('@@ROOM@@', ROOM), ('@@TIMES@@', TIMES)):
    assert k in out, k
    out = out.replace(k, v)
assert '@@' not in out
open('result.md', 'w').write(out)
print('result.md written:', len(out.split()), 'words;', TIMES)
