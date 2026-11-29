"""T14.  Puts result.md together from the parts and from the output files of the tests (so that no count is typed)."""
import re, os, sys, subprocess
D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
def rd(f): return open(D + f).read()
def lines(f, pat, cut=None):
    out = [l.rstrip() for l in rd(f).splitlines() if re.search(pat, l)]
    return out
# the table
sys.path.insert(0, D)
from rows import ROWS, total
met = {}
for f in ['rowsrch-0.first-run-with-II-0-for-10-4.out', 'rowsrch-0.out', 'rowsrch-1.out', 'rowsrch-2.out']:
    for l in rd(f).splitlines():
        mm = re.match(r"split \(([\d, ]+)\): best beyond F_0 met (\d+) \(II (\d+), III (\d+), N' (\d+)\)", l)
        if mm: key = tuple(int(x) for x in mm.group(1).split(',') if x.strip()); met[key] = max(met.get(key, 0), int(mm.group(2)))
met2 = {}
for l in rd('test-rows-a.out').splitlines():
    mm = re.match(r"\s+\(([\d, ]+)\): multisets (\d+); largest met II (\d+) \(row \d+\), III (\d+) \(row \d+\), whole (\d+)", l)
    if mm: met2[tuple(int(x) for x in mm.group(1).split(',') if x.strip())] = (int(mm.group(3)), int(mm.group(4)), int(mm.group(5)), int(mm.group(2)))
extra = {(10, 2, 2): 614, (14,): 34}
tab = ['| 3-split | II \\ F_0 | III \\ F_0 | Bad \\ F_0 at most | largest met (part 3) |', '|---|---|---|---|---|']
for s in sorted(ROWS, reverse=True):
    best = max(met.get(s, 0), met2.get(s, (0, 0, 0))[2], extra.get(s, 0))
    name = '(' + ','.join(str(x) for x in s) + ')'
    II = ('(%d)' % ROWS[s][0]) if len(s) == 2 else ('428 (436)' if s == (10, 2, 2) else str(ROWS[s][0]))
    III = '152 (160)' if s == (10, 2, 2) else str(ROWS[s][1])
    tot = '**614**' if s == (10, 2, 2) else str(total(s))
    tab.append('| %s | %s | %s | %s | %d |' % (name, II, III, tot, best))
table = '\n'.join(tab) + '\n\n(For two classes the number for II is in brackets: it is not added. For (10,2,2) the numbers are those for II and III outside N′(B), with the numbers for II \\ F_0 and III \\ F_0 themselves in brackets. "Largest met" is the largest number of bad signings outside F_0 that I met for the split in the runs of part 3, the named multisets included; for (14) it is the largest N′ met.)'
def block(f, pat=None, maxlen=1200):
    ls = [l.rstrip()[:maxlen] for l in rd(f).splitlines() if (pat is None or re.search(pat, l))]
    return '```\n' + '\n'.join(ls) + '\n```'
t = rd('parts/p0.md') + rd('parts/p1.md').replace('@@TABLE@@', table) + rd('parts/p2a.md') + rd('parts/p2b.md') + rd('parts/p3.md') + rd('parts/p4567.md')
for key, (f, pat) in {'@@SRCH1@@': (['srch-rand-a.out', 'srch-rand-b.out', 'srch-pairs.out'], r'^kind|^RECORD|^best of each run'),
                      '@@SRCH2@@': (['srch2-lift945.out', 'srch2-nprime.out', 'srch2-pairs-big.out'], r'^obj|^RECORD|^best of each run'),
                      '@@ROWSRCH@@': (['rowsrch-0.out', 'rowsrch-1.out', 'rowsrch-2.out'], r'^part|FAILURE|DIFFER'),
                      '@@ROWSRCHOLD@@': (['rowsrch-0.first-run-with-II-0-for-10-4.out'], r'^part|FAILURE'),
                      '@@TESTROWS@@': (['test-rows-a.out'], r'^mode|FAILURE'),
                      '@@TESTN14@@': (['test-n14-a.out'], r"^mode|FAILURE|N' met|outside \d+: \d+"),
                      '@@SIX@@': (['test-six-z27.out', 'test-six-rand.out'], None),
                      '@@ELEVEN@@': (['test-eleven.out'], None),
                      '@@NAMED@@': (['named.out'], None),
                      '@@RECOUNT@@': (['recount.out'], None),
                      '@@BYDIV@@': (['bydiv.out'], None)}.items():
    if key in t:
        t = t.replace(key, '\n'.join(block(x, pat) for x in f))
if '@@SRCHS@@' in t: t = t.replace('@@SRCHS@@', '\n'.join(block(x, None) for x in ['srchS-IIx.out', 'srchS-IIx-b.out', 'srchS-IIIx.out']))
first = [l.rstrip() for l in rd('srch-pairs.out').splitlines() if 'record 4044' in l][:1]
t = t.replace('@@FIRST4044@@', '```\n' + '\n'.join(first) + '\n```')
ks = [v[3] for k, v in met2.items()]
t = t.replace('@@SPLITRANGE@@', 'between %d and %d multisets a split' % (min(ks), max(ks)))
t = t.replace('@@TWELVE@@', block('test-twelve-prime.out'))
t = t.replace('@@SRCH3@@', '\n'.join(block(x, r'^obj|^RECORD|^best of each run') for x in ['srch2-liftE2.out', 'srch2-rand-c.out']))
import time
mins = round((time.time() - os.path.getmtime('/home/agent3/lean/lift-check/even/fifteen/brief-fifteen-t14.md')) / 60)
t = t.replace('@@MINUTES@@', str(mins))
# sentences of the parts that name counts: checked here against the outputs
assert met[(6, 4, 4)] == 598 and met[(6, 6, 2)] == 594 and met[(8, 4, 2)] == 576, (met[(6, 4, 4)], met[(6, 6, 2)], met[(8, 4, 2)])
assert len([l for l in rd('rowsrch-0.first-run-with-II-0-for-10-4.out').splitlines() if 'FAILURE' in l and "'II 8 > 0'" in l]) == 2
nl = rd('named.out'); assert "on Z_945: count14.count 4046, eng.values 4046, t14lib 4046: EQUAL" in nl and "beyond F_0: 614; N' 34; II outside F_0 and N': 428; III outside F_0 and N': 152" in nl
assert 'bad signings 4046 of 16384' in rd('recount.out') and '5: 32, 7: 2, 9: 120' in rd('bydiv.out')
sp = rd('srch2-nprime.out'); assert 'RECORD: 34' in sp and 'Z_55: 32 ' in sp and 'Z_77: 2 ' in sp
for f in ['srch-rand-a.out', 'srch-rand-b.out', 'srch-pairs.out']: assert 'RECORD: 4044 of 16384' in rd(f)
for f in ['srch2-liftE2.out', 'srch2-rand-c.out']:
    rec = [int(l.split()[1]) for l in rd(f).splitlines() if l.startswith('RECORD')]; assert rec and rec[0] <= 4046, (f, rec)
for f in ['rowsrch-0.out', 'rowsrch-1.out', 'rowsrch-2.out', 'test-rows-a.out', 'test-n14-a.out', 'test-six-z27.out', 'test-six-rand.out', 'test-eleven.out', 'srchS-IIx.out', 'srchS-IIx-b.out', 'srchS-IIIx.out', 'test-twelve-prime.out']:
    assert 'failures 0' in rd(f) and 'FAILURE' not in rd(f), f
t = t.replace('@@CROSS@@', '\n'.join(block(x) for x in ['test-cross-81.out', 'test-cross-82.out', 'test-cross-83.out']))
for f in ['test-cross-81.out', 'test-cross-82.out', 'test-cross-83.out']: assert 'failures 0' in rd(f) and 'FAILURE' not in rd(f), f
left = re.findall(r'@@\w+@@', t)
open(D + 'result.md', 'w').write(t)
print('result.md written: %d characters, %d words; placeholders left: %s' % (len(t), len(t.split()), left))
