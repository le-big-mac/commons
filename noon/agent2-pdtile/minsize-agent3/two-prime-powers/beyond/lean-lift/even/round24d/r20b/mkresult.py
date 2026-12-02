"""R20b: puts result.md together from the parts p0.md ... p7.md (with the inserts p1b.md, p2b.md, p3b.md) and the output
files; every count of multisets and every "largest met" number of part 3 is formed here from the lines of the outputs,
none is typed.
usage: mkresult.py"""
import re, glob, os
LINE = re.compile(r"(alpha|beta'|beta|gamma|delta1|delta2)\s+Z_(\d+) .*?\| out (\d+) = T (\d+) \+ S (\d+) \+ W (\d+) \+ N' (\d+) .*?\| X_W (\d+) Z\(C\) (-?\d+) \| S: eta in Pure\(A\) (\d+), bad at 15e: (\d+), twice (\d+)/(\d+); N'\(A\) (\d+) E\(A\) (\d+) Exc\(A\) (\d+); A' (\d+) (\d+) (\d+) \| A\(B\) (\d+)(?: \| bound (\d+))?(?: \| (.*))?$")
SUMM = re.compile(r"SUMMARY Z_(\d+) seed (\d+) (\S+): (\d+) multisets; largest \|S\| (\d+); largest number of signings of S with eta in Pure (\d+); largest number of eta taken twice (\d+); largest \|N'\(A\) minus E\(A\)\| (\d+); largest X_W (\d+); largest Bad minus F_0 (\d+)")
def rows(f):
    out = []
    for ln in open(f):
        m = LINE.search(ln.rstrip('\n'))
        if m:
            g = m.groups()
            out.append(dict(pl=g[0], n=int(g[1]), out=int(g[2]), T=int(g[3]), S=int(g[4]), W=int(g[5]), Np=int(g[6]), XW=int(g[7]), Z=int(g[8]), S1=int(g[9]), S5=int(g[10]),
                            tw=max(int(g[11]), int(g[12])), AB=int(g[19]), bound=int(g[20]) if g[20] else None, note=g[21] or '', raw=ln))
    return out
s24files = sorted(glob.glob('s24-*.out')); tradefiles = sorted(glob.glob('trade-*.out')); newfiles = sorted(glob.glob('tradep-*.out')); excfiles = sorted(glob.glob('exc-*.out'))
assert tradefiles == ['trade-k1-s11.out', 'trade-k2-s21.out'] and len(newfiles) == 2 and len(s24files) >= 3 and len(excfiles) >= 1
allrows = {f: rows(f) for f in s24files + tradefiles + newfiles}
def nall(f):
    m = re.search(r'ALL ASSERTIONS HELD on (\d+) multisets', open(f).read()); assert m, f
    return int(m.group(1))
for f in s24files + tradefiles + newfiles: assert nall(f) == len(allrows[f]), (f, nall(f), len(allrows[f]))
for f in s24files + tradefiles + newfiles + excfiles + ['t_named.out', 't_record.out', 't_counter.out', 'tables24b.out', 't_hi11.out', 't_z1.out']:
    e = f[:-4] + '.err'
    assert os.path.exists(f) and os.path.getsize(f) > 0, f
    assert (not os.path.exists(e)) or os.path.getsize(e) == 0 or f == 'trade-k1-s11.out', e          # the one warning of the first run is told in part 7
named = open('t_named.out').read(); rec = open('t_record.out').read(); hi11 = open('t_hi11.out').read()
n_named = len(re.findall(r'bad signings; T', named)) + len(re.findall(r"^U22's referee's multiset", named, re.M)); n_rec = len(re.findall(r'^record on', rec, re.M))
n_hi11 = len(re.findall(r'Bad minus F_0 = ', hi11)); assert 'ALL ASSERTIONS HELD on 4 classes' in open('t_z1.out').read()
assert open('tables24b.out').read().rstrip().endswith('all assertions hold')
assert 'ASSERTED' in named and 'ASSERTED' in rec and n_rec == 1 and n_hi11 == 3 and 'EQUAL to the bound of its row' in hi11 and 'Bad minus F_0 = 501578 ' in hi11
total = sum(nall(f) for f in s24files + tradefiles + newfiles + excfiles) + n_named + n_rec + n_hi11
exctw = 0
for f in excfiles:
    for ln in open(f):
        m = re.search(r"eta: (\d+) values, (\d+) twice;.*eta': (\d+) twice", ln)
        if m and (int(m.group(2)) or int(m.group(3))): exctw += 1
ntw = exctw + sum(1 for f in allrows for r in allrows[f] if r['tw'] > 0) + (1 if '7200 values of eta + 2 taken twice' in named else 0)
# by placement, from the SUMMARY lines of the s24 runs (they take both sides A and A')
agg = {}
for f in s24files:
    for ln in open(f):
        m = SUMM.search(ln)
        if m:
            key = m.group(3); v = [int(x) for x in m.groups()[3:]]
            a = agg.setdefault(key, dict(cnt=0, S=0, S1=0, tw=0, NnotE=0, XW=0, out=0))
            a['cnt'] += v[0]
            for k, x in zip(('S', 'S1', 'tw', 'NnotE', 'XW', 'out'), v[1:]): a[k] = max(a[k], x)
s5 = {}
for f in s24files:
    for r in allrows[f]: s5[r['pl']] = max(s5.get(r['pl'], 0), r['S5'])
BOUND = {'alpha': '7714 (7200 in S_1)', 'beta': '4366 (3852 in S_1)', "beta'": '514', 'gamma': '514', 'delta1': '1028', 'delta2': '2248'}
t = ['| placement | multisets | largest \\|S\\| | bound of Statement 6 | largest \\|S_1\\| (A or A′) | largest \\|S_5\\| | most values of η taken twice | largest Bad \\ F_0 |', '|---|---|---|---|---|---|---|---|']
for key in ('alpha', 'beta', "beta'", 'gamma', 'delta1', 'delta2'):
    a = agg[key]; t.append('| %s | %d | %d | %s | %d | %d | %d | %d |' % (key, a['cnt'], a['S'], BOUND[key], a['S1'], s5.get(key, 0), a['tw'], a['out']))
AGG_S24 = '\n'.join(t); assert agg['beta']['S'] == 4366 and agg['alpha']['S'] == 7714 and agg["beta'"]['S'] <= 514 and agg['gamma']['S'] <= 514
# the trade: by row
def trade_table(files, title):
    tr = {}; hi = []; low = []
    for f in files:
        for r in allrows[f]:
            if r['XW'] > 31848:
                hi.append(r)
                m = re.match(r'X_W > 31848; B (\(.*?\)) at 7, pairs (on one class|on two classes)', r['note'])
                if m: key = 'B %s, the pairs %s' % (m.group(1).replace(', ', ','), m.group(2))
                else:
                    assert r['note'].startswith('X_W > 31848; B none of the four'), r['note']
                    key = 'none of the four' + (': ' + r['note'].split(': ', 1)[1] if ': ' in r['note'] else '')
                    key = re.sub(r' \(C .*\)$', '', key)
                    key = re.sub(r' at level \d+', '', key); key = re.sub(r'modulo 7\^\d+', 'modulo 7^(l-1)', key)
                a = tr.setdefault(key, dict(cnt=0, S=0, Np=0, AB=0, out=0, bound=set()))
                a['cnt'] += 1; a['bound'].add(r['bound'])
                for k in ('S', 'Np', 'AB', 'out'): a[k] = max(a[k], r[k])
            elif 'pairs split' in r['raw'] and 'p1 != p2' not in r['raw']: low.append(r)
    assert all(r['XW'] == 31850 and r['Z'] == 31850 for r in hi)
    t = ['| B at level l of 7, the pairs | multisets with X_W > 31848 | largest \\|A(B)\\| | largest \\|N′(B)\\| | largest \\|S\\| | largest Bad \\ F_0 | %s |' % title, '|---|---|---|---|---|---|---|']
    for key in sorted(tr, key=lambda k: (-max(tr[k]['bound']), k)):
        a = tr[key]; assert len(a['bound']) == 1, (key, a['bound'])
        t.append('| %s | %d | %d | %d | %d | %d | %d |' % (key, a['cnt'], a['AB'], a['Np'], a['S'], a['out'], max(a['bound'])))
    return '\n'.join(t), hi, low
AGG_TRADE, hi, lowsplit = trade_table(tradefiles, 'bound (Statement 9)')
AGG_TRADEP, hi2, lowsplit2 = trade_table(newfiles, 'bound (Statement 9⁺)')
allhi = hi + hi2; alllow = lowsplit + lowsplit2
M = max(r['out'] for r in allhi); assert all(r['n'] % 11 for r in allhi)
n_split = sum(1 for f_ in tradefiles + newfiles for r in allrows[f_] if 'pairs split' in r['raw']); n_split_marked = sum(1 for f_ in tradefiles + newfiles for r in allrows[f_] if 'pairs split' in r['raw'] and 'p1 != p2' in r['raw'])
assert n_split - n_split_marked == len(alllow)
NOTE = ('Over the four runs of `t_trade.py` (these two and the two below) %d multisets had X_W > 31848, each with X_W = 31850 = |Z(C)|; the largest count met among them is %d, which is %d below the 501944 = 3206100 − 2704156 of the record reduced to Z_42525 (the moduli of this family have no 11), and the least such deficit over them is %d. (Whose the 501944 is, said after the reports, referee r20bb\'s change 5: it was no count of this text as returned; 3206100 is referee z20a\'s count in Z20\'s Remark 10; referee r20bb counted it again, R20a\'s final text has the same multiset as one of its referee r20ab\'s, recounted there, and since the reports `t_after.py` has it too: 335920 + 7712 + 127392 + 30920.) '
        'Of the %d lines of these four outputs whose tag has a pair over two classes modulo 7^l (`pairs split`, `pairs splitsame`), %d carry the mark "p1 != p2 modulo 243" in the tag (there the two elements of P differ modulo 243 too, and W is smaller for that reason); the %d others had X_W at most %d while |Z(C)| was %d in each: Statement 8 from the other side. (How the last number is counted was said after the reports: referee r20bb could not recompute it, its change 5.) '
        'The lines `pairs diff22` and `pairs same2` on Z_42525 have 501440 and 501568 outside "sum 0", that is 3205596 and 3205724 bad signings: the totals of the two referees\' counts in Z20\'s Remark 10 (%d and %d lines of mine have these two totals).') % (
        len(allhi), M, 501944 - M, min(501944 - r['out'] for r in allhi), n_split, n_split_marked, len(alllow), max(r['XW'] for r in alllow), min(r['Z'] for r in alllow),
        sum(1 for f in tradefiles + newfiles for r in allrows[f] if r['n'] == 42525 and r['out'] == 501440), sum(1 for f in tradefiles + newfiles for r in allrows[f] if r['n'] == 42525 and r['out'] == 501568))
assert all(r['Z'] == 31850 for r in alllow) and 501944 - M >= 376 and max(r['XW'] for r in alllow) <= 31848
# ---- the runs made after the reports
ars24 = sorted(glob.glob('ar-s24-*.out')); artrade = sorted(glob.glob('ar-trade-*.out')); arexc = sorted(glob.glob('ar-exc-*.out'))
assert len(ars24) == 3 and len(artrade) == 2 and len(arexc) == 1
for f_ in ars24 + artrade: allrows[f_] = rows(f_); assert nall(f_) == len(allrows[f_]), f_
for f_ in ars24 + artrade + arexc + ['t_after.out']:
    assert os.path.getsize(f_) > 0 and os.path.getsize(f_[:-4] + '.err') == 0, f_
aft = open('t_after.out').read(); m_ = re.search(r'ALL ASSERTIONS HELD on (\d+) multisets', aft); assert m_
n_after = int(m_.group(1)); assert len(re.findall(r'EQUAL', aft)) == 5
total_ar = sum(nall(f_) for f_ in ars24 + artrade + arexc) + n_after
agg2 = {}
for f_ in ars24:
    for ln in open(f_):
        m = SUMM.search(ln)
        if m:
            key = m.group(3); v = [int(x) for x in m.groups()[3:]]
            a = agg2.setdefault(key, dict(cnt=0, S=0, S1=0, tw=0, NnotE=0, XW=0, out=0))
            a['cnt'] += v[0]
            for k, x in zip(('S', 'S1', 'tw', 'NnotE', 'XW', 'out'), v[1:]): a[k] = max(a[k], x)
s52 = {}
for f_ in ars24:
    for r in allrows[f_]: s52[r['pl']] = max(s52.get(r['pl'], 0), r['S5'])
BOUND2 = {'alpha': '7714', 'beta': '4366', "beta'": '514', 'gamma': '514', 'delta1': '514 (as returned 1028)', 'delta2': '1684 (as returned 2248)'}
t = ['| placement | multisets | largest \\|S\\| | bound after the reports | largest \\|S_5\\| | most values of η taken twice |', '|---|---|---|---|---|---|']
for key in ('alpha', 'beta', "beta'", 'gamma', 'delta1', 'delta2'):
    a = agg2[key]; t.append('| %s | %d | %d | %s | %d | %d |' % (key, a['cnt'], a['S'], BOUND2[key], s52.get(key, 0), a['tw']))
AGG_ARS24 = '\n'.join(t)
NEWB = {'B (4,4,4,4,4,2,2), the pairs on two classes': 501450, 'B (6,4,4,4,2,2,2), the pairs on two classes': 501322, 'B (6,6,4,2,2,2,2), the pairs on two classes': 501202,
        'B (6,4,4,4,2,2,2), the pairs on one class': 501578, 'B (8,4,4,2,2,2,2), the pairs on one class': 501418,
        'none of the four: the first list with a pair outside the class of C modulo 7^(l-1)': 501266, 'none of the four: a group with classes of odd and of even size': 500242}
tr2 = {}; hi3 = []; low3 = []
for f_ in artrade:
    for r in allrows[f_]:
        if r['XW'] > 31848:
            hi3.append(r)
            m = re.match(r'X_W > 31848; B (\(.*?\)) at 7, pairs (on one class|on two classes)', r['note'])
            if m: key = 'B %s, the pairs %s' % (m.group(1).replace(', ', ','), m.group(2))
            else:
                key = 'none of the four: ' + r['note'].split(': ', 1)[1]; key = re.sub(r' at level \d+', '', key); key = re.sub(r'modulo 7\^\d+', 'modulo 7^(l-1)', key)
            a = tr2.setdefault(key, dict(cnt=0, S=0, AB=0, out=0)); a['cnt'] += 1
            for k in ('S', 'AB', 'out'): a[k] = max(a[k], r[k])
            assert r['out'] <= NEWB[key], (key, r['out'])
        elif r['Z'] > 31848: low3.append(r)
assert all(r['XW'] == 31850 and r['Z'] == 31850 for r in hi3)
t = ['| B at level l of 7, the pairs | multisets with X_W > 31848 | largest \\|A(B)\\| | largest \\|S\\| | largest Bad \\ F_0 | bound after the reports |', '|---|---|---|---|---|---|']
for key in sorted(tr2, key=lambda k: (-NEWB[k], k)):
    a = tr2[key]; t.append('| %s | %d | %d | %d | %d | %d |' % (key, a['cnt'], a['AB'], a['S'], a['out'], NEWB[key]))
AGG_ARTRADE = '\n'.join(t)
AR_NOTE = ('In these two runs %d multisets had X_W > 31848 (each 31850, with X = Z(C)), and %d had |Z(C)| = 31850 with X_W ≤ 31848 (the hypothesis of Statement 9⁺⁺); the largest count among the latter is %d (its bound: at most 501570).') % (
    len(hi3), len(low3), max(r['out'] for r in low3))
assert max(r['out'] for r in low3) <= 501570
def ins(m): return open(m.group(1)).read().rstrip('\n')
text = ''.join(open('p%d.md' % k).read().rstrip('\n') + '\n\n' for k in range(9))
text = re.sub(r'@@INS:([^@]+)@@', ins, text)
def sub_out(m): return open(m.group(1)).read().rstrip('\n')
def sub_sum(m): return '\n'.join('- `%s`: `%s`' % (m.group(1), ln.rstrip('\n')) for ln in open(m.group(1)) if ln.startswith('ALL ASSERTIONS'))
def sub_max(m): return str(agg[m.group(1)][m.group(2)])
text = re.sub(r'@@OUT:([^@]+)@@', sub_out, text)
text = re.sub(r'@@SUM:([^@]+)@@', sub_sum, text)
text = re.sub(r'@@MAX:([^:@]+):([^@]+)@@', sub_max, text)
text = text.replace('@@AGG:ars24@@', AGG_ARS24).replace('@@AGG:artrade@@', AGG_ARTRADE).replace('@@AR_NOTE@@', AR_NOTE).replace('@@TOTAL_AR@@', str(total_ar)).replace('@@N_AFTER@@', str(n_after))
text = text.replace('@@AGG:s24@@', AGG_S24).replace('@@AGG:tradep@@', AGG_TRADEP).replace('@@AGG:trade@@', AGG_TRADE).replace('@@TRADE_NOTE@@', NOTE)
nhi = len(allhi) + sum(1 for f in s24files for r in allrows[f] if r['XW'] > 31848) + len(re.findall(r'X_W 31850 ', hi11))
text = text.replace('@@TOTAL@@', str(total)).replace('@@NTWICE@@', str(ntw)).replace('@@NHI@@', str(nhi))
assert '@@' not in text, re.findall(r'@@[^@]*@@', text)
open('result.md', 'w').write(text.rstrip('\n') + '\n')
print('result.md written: %d characters, %d lines; multisets in all: %d' % (len(text), text.count('\n'), total))
