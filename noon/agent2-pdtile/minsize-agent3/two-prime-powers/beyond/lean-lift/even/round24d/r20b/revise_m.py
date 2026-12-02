r"""R20b, after the reports: the assembler mkresult.py learns the runs made after the reports (ar-*.out, t_after.out),
the new last part p8.md, and two corrected sentences of part 3 (whose the 501944 is; how the "55" is counted).
usage: revise_m.py"""
import io
def rd(f): return io.open(f, encoding='utf-8').read()
def wr(f, s): io.open(f, 'w', encoding='utf-8').write(s)
def sub(f, old, new):
    s = rd(f); assert s.count(old) == 1, (f, s.count(old), old[:70]); wr(f, s.replace(old, new))
f = 'mkresult.py'
sub(f, "which is %d below the 501944 = 3206100 − 2704156 that the record\\'s structure has on a modulus without 11 (the moduli of this family have no 11), and the least such deficit over them is %d. '",
       "which is %d below the 501944 = 3206100 − 2704156 of the record reduced to Z_42525 (the moduli of this family have no 11), and the least such deficit over them is %d. (Whose the 501944 is, said after the reports, referee r20bb\\'s change 5: it was no count of this text as returned; 3206100 is referee z20a\\'s count in Z20\\'s Remark 10; referee r20bb counted it again, and since the reports `t_after.py` has it too: 335920 + 7712 + 127392 + 30920.) '")
sub(f, "'The %d multisets with a pair over two classes modulo 7^l and both pairs of equal elements modulo 243 (`split`, `splitsame`) had X_W at most %d while |Z(C)| was %d in each: Statement 8 from the other side. '",
       "'Of the %d lines of these four outputs whose tag has a pair over two classes modulo 7^l (`pairs split`, `pairs splitsame`), %d carry the mark \"p1 != p2 modulo 243\" in the tag (there the two elements of P differ modulo 243 too, and W is smaller for that reason); the %d others had X_W at most %d while |Z(C)| was %d in each: Statement 8 from the other side. (How the last number is counted was said after the reports: referee r20bb could not recompute it, its change 5.) '")
sub(f, "len(allhi), M, 501944 - M, min(501944 - r['out'] for r in allhi), len(alllow), max(r['XW'] for r in alllow), min(r['Z'] for r in alllow),",
       "len(allhi), M, 501944 - M, min(501944 - r['out'] for r in allhi), n_split, n_split_marked, len(alllow), max(r['XW'] for r in alllow), min(r['Z'] for r in alllow),")
sub(f, "M = max(r['out'] for r in allhi); assert all(r['n'] % 11 for r in allhi)",
       "M = max(r['out'] for r in allhi); assert all(r['n'] % 11 for r in allhi)\nn_split = sum(1 for f_ in tradefiles + newfiles for r in allrows[f_] if 'pairs split' in r['raw']); n_split_marked = sum(1 for f_ in tradefiles + newfiles for r in allrows[f_] if 'pairs split' in r['raw'] and 'p1 != p2' in r['raw'])\nassert n_split - n_split_marked == len(alllow)")
sub(f, "def ins(m): return open(m.group(1)).read().rstrip('\\n')", r'''# ---- the runs made after the reports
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
def ins(m): return open(m.group(1)).read().rstrip('\n')''')
sub(f, "text = ''.join(open('p%d.md' % k).read().rstrip('\\n') + '\\n\\n' for k in range(8))", "text = ''.join(open('p%d.md' % k).read().rstrip('\\n') + '\\n\\n' for k in range(9))")
sub(f, "text = text.replace('@@AGG:s24@@', AGG_S24)", "text = text.replace('@@AGG:ars24@@', AGG_ARS24).replace('@@AGG:artrade@@', AGG_ARTRADE).replace('@@AR_NOTE@@', AR_NOTE).replace('@@TOTAL_AR@@', str(total_ar)).replace('@@N_AFTER@@', str(n_after))\ntext = text.replace('@@AGG:s24@@', AGG_S24)")
print('assembler revised')
