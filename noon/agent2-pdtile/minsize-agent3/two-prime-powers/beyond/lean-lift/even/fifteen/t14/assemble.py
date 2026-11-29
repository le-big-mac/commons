"""T14.  Puts result.md together from the parts and from the output files of the tests (so that no count is typed), and checks
the sentences of the parts that name counts against the outputs."""
import re, os, sys, time
D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
def rd(f): return open(D + f).read()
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
def code(ls): return '```\n' + '\n'.join(ls) + '\n```'
def pick(f, pat=None, cut=600): return [l.rstrip()[:cut] for l in rd(f).splitlines() if pat is None or re.search(pat, l)]
def runs_summary(f):
    tot = {}
    for l in rd(f).splitlines():
        if l.startswith('best of each run'):
            for mm in re.finditer(r'Z_(\d+) (\d+): (\d+) runs', l): tot[int(mm.group(2))] = tot.get(int(mm.group(2)), 0) + int(mm.group(3))
    return '   runs by their best count (count: runs): ' + ', '.join('%d: %d' % (k, tot[k]) for k in sorted(tot, reverse=True))
def search(files, head, extra_pat=None):
    ls = []
    for f in files:
        ls += [l.split('; best per modulus')[0] for l in pick(f, head)]
        if extra_pat: ls += pick(f, extra_pat)
        ls += [runs_summary(f)] + pick(f, '^RECORD')
    return code(ls)
t = rd('parts/p0.md') + rd('parts/p1.md').replace('@@TABLE@@', table) + rd('parts/p2a.md') + rd('parts/p2b.md') + rd('parts/p3.md') + rd('parts/p4567.md')
cross = pick('test-cross-81.out', None, 1200) + pick('test-cross-82.out', '^seed') + pick('test-cross-83.out', '^seed')
R = {'@@NAMED@@': code(pick('named.out', None, 420)), '@@RECOUNT@@': code(pick('recount.out')), '@@BYDIV@@': code(pick('bydiv.out')),
     '@@SRCH1@@': search(['srch-rand-a.out', 'srch-rand-b.out', 'srch-pairs.out'], '^kind'),
     '@@FIRST4044@@': code([l.rstrip() for l in rd('srch-pairs.out').splitlines() if 'record 4044' in l][:1]),
     '@@SRCH2@@': search(['srch2-lift945.out', 'srch2-pairs-big.out'], '^obj') + '\n' + search(['srch2-nprime.out'], '^obj', r'^   Z_\d+: \d+'),
     '@@SRCH3@@': search(['srch2-liftE2.out', 'srch2-rand-c.out'], '^obj'),
     '@@ROWSRCH@@': code(pick('rowsrch-0.out', '^part') + pick('rowsrch-1.out', '^part') + pick('rowsrch-2.out', '^part')),
     '@@ROWSRCHOLD@@': code(pick('rowsrch-0.first-run-with-II-0-for-10-4.out', '^part|FAILURE')),
     '@@TESTROWS@@': code(pick('test-rows-a.out', '^mode')),
     '@@SRCHS@@': code(pick('srchS-IIx.out', None, 330) + pick('srchS-IIx-b.out', None, 330) + pick('srchS-IIIx.out', None, 330)),
     '@@TESTN14@@': code(pick('test-n14-a.out', r"^mode|N' met|outside \d+: \d+")),
     '@@R14@@': code(pick('test-r14.out', None, 900)), '@@CROSS@@': code(cross), '@@TWELVE@@': code(pick('test-twelve-prime.out')),
     '@@SIX@@': code(pick('test-six-z27.out') + pick('test-six-rand.out')), '@@ELEVEN@@': code(pick('test-eleven.out'))}
for k, val in R.items():
    assert k in t, k
    t = t.replace(k, val)
ks = [val[3] for val in met2.values()]
t = t.replace('@@SPLITRANGE@@', 'between %d and %d multisets a split' % (min(ks), max(ks)))
mins = round((time.time() - os.path.getmtime('/home/agent3/lean/lift-check/even/fifteen/brief-fifteen-t14.md')) / 60)
t = t.replace('@@MINUTES@@', str(mins))
# sentences of the parts that name counts: checked here against the outputs
assert met[(6, 4, 4)] == 598 and met[(6, 6, 2)] == 594 and met[(8, 4, 2)] == 576, (met[(6, 4, 4)], met[(6, 6, 2)], met[(8, 4, 2)])
assert len([l for l in rd('rowsrch-0.first-run-with-II-0-for-10-4.out').splitlines() if 'FAILURE' in l and "'II 8 > 0'" in l]) == 2
nl = rd('named.out'); assert "on Z_945: count14.count 4046, eng.values 4046, t14lib 4046: EQUAL" in nl and "beyond F_0: 614; N' 34; II outside F_0 and N': 428; III outside F_0 and N': 152" in nl
assert 'bad signings 4046 of 16384' in rd('recount.out') and '5: 32, 7: 2, 9: 120' in rd('bydiv.out')
sp = rd('srch2-nprime.out'); assert 'RECORD: 34' in sp and 'Z_55: 32 ' in sp and 'Z_77: 2 ' in sp
for f in ['srch-rand-a.out', 'srch-rand-b.out', 'srch-pairs.out']: assert 'RECORD: 4044 of 16384' in rd(f)
for f in ['srch2-liftE2.out', 'srch2-rand-c.out', 'srch2-lift945.out', 'srch2-pairs-big.out']:
    rec = [int(l.split()[1]) for l in rd(f).splitlines() if l.startswith('RECORD')]; assert rec and rec[0] <= 4046, (f, rec)
for f in ['rowsrch-0.out', 'rowsrch-1.out', 'rowsrch-2.out', 'test-rows-a.out', 'test-n14-a.out', 'test-six-z27.out', 'test-six-rand.out', 'test-eleven.out', 'srchS-IIx.out', 'srchS-IIx-b.out', 'srchS-IIIx.out',
          'test-twelve-prime.out', 'test-r14.out', 'test-cross-81.out', 'test-cross-82.out', 'test-cross-83.out']:
    assert 'failures 0' in rd(f) and 'FAILURE' not in rd(f), f
left = re.findall(r'@@\w+@@', t)
open(D + 'result.md', 'w').write(t)
print('result.md written: %d characters, %d words; placeholders left: %s; minutes %d' % (len(t), len(t.split()), left, mins))
