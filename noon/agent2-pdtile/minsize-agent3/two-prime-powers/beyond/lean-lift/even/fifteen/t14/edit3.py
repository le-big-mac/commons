D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
p = D + 'parts/p1.md'; s = open(p).read()
a = "It is not empty exactly for nine structures of level i_1, with"; b = "It is not empty only for nine structures of level i_1, with"
assert a in s; open(p, 'w').write(s.replace(a, b))
p = D + 'parts/p4567.md'; s = open(p).read()
a = "- **Time:** from my first command to the assembling of this text about @@MINUTES@@ minutes (the difference of two clock readings by command)."
b = "- **Time:** from the time stamp of my brief file to the assembling of this text @@MINUTES@@ minutes (the difference of two readings by command)."
assert a in s; open(p, 'w').write(s.replace(a, b))
p = D + 'parts/p3.md'; s = open(p).read()
a = "**Lemma S6 directly**"
b = """**The statement taken from the proof of T12's Lemma N12** (`test12prime.py`: built multisets of twelve elements on moduli prime to 3; asserted for every signing whose signs do not add up to 0 and every divisor e at which it is bad: it is bad at a divisor of e equal to 5^i or 7^l·5^i, i the first live level of 5, l a live level of 7; and |N′| ≤ 8):
@@TWELVE@@

**Further searches for more than 4046** (`srch2.py`: from E2 spread to Z_945, Z_2835, Z_4725 with a few pairs moved; and from random starts on Z_945, Z_315, Z_135, Z_1155):
@@SRCH3@@

**Lemma S6 directly**"""
assert a in s; open(p, 'w').write(s.replace(a, b, 1))
a = D + 'assemble.py'; t = open(a).read()
old = "left = re.findall(r'@@\\w+@@', t)"
new = """t = t.replace('@@TWELVE@@', block('test-twelve-prime.out'))
t = t.replace('@@SRCH3@@', '\\n'.join(block(x, r'^obj|^RECORD|^best of each run') for x in ['srch2-liftE2.out', 'srch2-rand-c.out']))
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
for f in ['rowsrch-0.out', 'rowsrch-1.out', 'rowsrch-2.out', 'test-rows-a.out', 'test-n14-a.out', 'test-six-z27.out', 'test-six-rand.out', 'test-eleven.out', 'srchS-IIx.out', 'srchS-IIIx.out', 'test-twelve-prime.out']:
    assert 'failures 0' in rd(f) and 'FAILURE' not in rd(f), f
left = re.findall(r'@@\\w+@@', t)"""
assert old in t; open(a, 'w').write(t.replace(old, new))
print('edited')
