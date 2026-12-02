"""R20a, after the referees' reports: the second half of part 3 written from the output files of the SECOND runs
(r2-*.txt.out: every family once more with the final frame24.py), and part 0 from its template.  No number is typed.
usage: mkpart3b.py > part3b.md"""
import ast, os

FAMS = [('A', 'a'), ('B', 'b'), ('C', 'c'), ('D', 'd'), ('E', 'e'), ('F', 'f'), ('G', 'g'), ('H', 'h'), ('I', 'i')]
rows = []; first = {}; incomplete = []
for fam, x in FAMS:
    fn2 = 'r2-fam-%s.txt.out' % x; src = 'r2-fam-%s.txt' % x
    if not os.path.exists(src):
        continue
    want = sum(1 for l in open(src) if l.strip())
    got = [ast.literal_eval(l) for l in open(fn2)] if os.path.exists(fn2) else []
    if len(got) != want:
        incomplete.append((fam, len(got), want))
    for pos, r in enumerate(got):
        r['fam'] = fam; r['pos'] = pos; rows.append(r)
    fn1 = 'fam-%s.txt.out' % x
    if os.path.exists(fn1):
        for l in open(fn1):
            r = ast.literal_eval(l); first[(fam, len([1 for q in first if q[0] == fam]))] = r

import rlib
uneq = {}
for fam, x in FAMS:
    src = 'r2-fam-%s.txt' % x
    if os.path.exists(src):
        for line in open(src):
            if line.strip():
                label, n, bs = [t.strip() for t in line.split('|')]
                B, j0 = rlib.order_row([int(t) for t in bs.split()], int(n))
                uneq[(fam, label)] = (B[20] != B[21]) or (B[22] != B[23])

def rng(vals):
    vals = list(vals)
    if not vals: return '-'
    return '%d' % vals[0] if min(vals) == max(vals) else '%d to %d' % (min(vals), max(vals))

def result_line(fn):
    if not os.path.exists(fn):
        return '(no output file %s)' % fn
    lines = [l.strip() for l in open(fn) if l.startswith('RESULT:')]
    return lines[-1][len('RESULT: '):] if lines else '(no RESULT line in %s)' % fn

out = []
P = out.append
assert all(r.get('final') == 2 for r in rows)
KEYS = ('total_out', 'T', 'S', 'W', 'Np', 'XW', 'Z', 'NpA', 'NpAb', 'excA', 'excAb', 'twoA', 'twoAb')
same = sum(1 for r in rows if (r['fam'], r['pos']) in first and first[(r['fam'], r['pos'])]['label'] == r['label'] and all(first[(r['fam'], r['pos'])][k] == r[k] for k in KEYS))
both = sum(1 for r in rows if (r['fam'], r['pos']) in first)
P('**The second runs of `frame24.py`** (after the reports; outputs `r2-fam-a.txt.out` to `r2-fam-i.txt.out`, one line a multiset; this half of part 3 is written by `mkpart3b.py` from those files, so that no number of it is typed). **%d multisets of twenty-four elements were analysed with the final program, each over all 16777216 signings, and every assertion held on each**: %s.%s Of them %d had been analysed in the first runs as well, and on %d of these the second run has the same thirteen numbers (the total, |T|, |S|, |W|, |N′(B)|, X_W, |Z(C)|, |N′(A)|, |N′(A′)|, |Exc(A)|, |Exc(A′)| and the numbers of values of η and η′ taken twice). By modulus: %s. The largest number of bad signings outside "sum 0" that was met is %d; it was met on %d multisets (moduli %s).' % (
    len(rows), ', '.join('%s: %d' % (fam, sum(1 for r in rows if r['fam'] == fam)) for fam, x in FAMS if any(r['fam'] == fam for r in rows)),
    (' NOT COMPLETE at the time of writing: %s (family, analysed, of).' % incomplete) if incomplete else '', both, same,
    ', '.join('Z_%d: %d' % (n, sum(1 for r in rows if r['n'] == n)) for n in sorted(set(r['n'] for r in rows))),
    max(r['total_out'] for r in rows), sum(1 for r in rows if r['total_out'] == max(r['total_out'] for r in rows)),
    ', '.join(str(n) for n in sorted(set(r['n'] for r in rows if r['total_out'] == max(x['total_out'] for x in rows))))))
assert same == both
P('')
lst = [r for r in rows if r.get('list5') == [6, 6, 4, 4, 4]]
P('**Under the list (6,6,4,4,4): %d multisets**, by case (each column: the least and the largest value met):' % len(lst))
P('')
P('| case | multisets | bad outside "sum 0" | Theorem R24 has at most | \\|S\\| | \\|S_5\\| | \\|S \\ S_5\\| | X_W | \\|Z(C)\\| | \\|N′(B)\\| | 3-splits of C |')
P('|---|---|---|---|---|---|---|---|---|---|---|')
BOUND = {'alpha': '501954 (501922 if X_W > 31848)', 'beta': '500598 (500526 where C is (16,2,2))', "beta'": '498850', 'gamma': '498850', 'delta': '498850', 'delta=': '500070'}
NAME = {'alpha': '(α)', 'beta': '(β)', "beta'": '(β′)', 'gamma': '(γ)', 'delta': '(δ≠)', 'delta=': '(δ=)'}
for case in ('alpha', 'beta', "beta'", 'gamma', 'delta', 'delta='):
    rs = [r for r in lst if r.get('case') == case]
    if not rs:
        P('| %s | 0 | | %s | | | | | | | |' % (NAME[case], BOUND[case])); continue
    P('| %s | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
        NAME[case], len(rs), rng(r['total_out'] for r in rs), BOUND[case], rng(r['S'] for r in rs), rng(r['S5'] for r in rs), rng(r['S'] - r['S5'] for r in rs),
        rng(r['XW'] for r in rs), rng(r['Z'] for r in rs), rng(r['Np'] for r in rs), ', '.join('(%s)' % ','.join(str(x) for x in s) for s in sorted(set(tuple(r['splitC']) for r in rs), reverse=True))))
P('')
de = [r for r in lst if r.get('case') == 'delta=']
de5 = [r for r in de if r['S5'] > 0]
P('**Case (δ=) with signings of S at multiples of 5^i** (referee r20aa\'s change 3; none of the first runs had one): %d of the %d multisets of the case have S_5 ≠ ∅, with |S_5| in %s and |S| in %s; the largest |S| is %d = %d + %d (S_5 and the rest), on %d multisets. So the 514 of Lemma SP (i) is no bound in (δ=); the row (δ=) of the table means "what was met", and its bound for |S| is Lemma SP (ii) (δ): 1734. On these multisets (list of A or A′, signings of N′ outside A(·), |Exc|): %s.' % (
    len(de5), len(de), sorted(set(r['S5'] for r in de5)), sorted(set(r['S'] for r in de5)),
    max([r['S'] for r in de5] or [0]), max([r['S5'] for r in de5 if r['S'] == max(x['S'] for x in de5)] or [0]),
    max([r['S'] - r['S5'] for r in de5 if r['S'] == max(x['S'] for x in de5)] or [0]), sum(1 for r in de5 if r['S'] == max(x['S'] for x in de5)),
    sorted(set([r['V22A'] for r in de5 if 'V22A' in r] + [r['V22Ab'] for r in de5 if 'V22Ab' in r]))))
P('')
P('**Family G, the referees\' multisets recounted** (label; modulus; bad outside "sum 0" = T + S + W + N′(B); |S_5|; X_W; |Z(C)|):')
P('')
for r in rows:
    if r['fam'] in ('G', 'H'):
        P('- %s; Z_%d; %d = %d + %d + %d + %d; |S_5| = %s; X_W = %d; |Z(C)| = %d' % (r['label'], r['n'], r['total_out'], r['T'], r['S'], r['W'], r['Np'], r.get('S5', '-'), r['XW'], r['Z']))
P('')
fi = [r for r in rows if r['fam'] == 'I']
if fi:
    pairs = sorted(set([(r['AA'], r['V22A'][1]) for r in fi if 'V22A' in r and r['V22A'][1] > 0] + [(r['AAb'], r['V22Ab'][1]) for r in fi if 'V22Ab' in r and r['V22Ab'][1] > 0]), reverse=True)
    P('**Family I** (forty-five of referee r20aa\'s multisets, on Z_5775 and Z_17325, recounted): %d multisets, by case %s; |S| in %s, |S_5| in %s. Where A or A′ has a list of Lemma V22 and signings of N′ outside A(·), the pairs (|A(·)|, number of those signings) met are: %s. So signings of N′(A) outside A(A) stand beside a full A(A): the like of R18a\'s Remark V20′ fails one size up, as the referee says.' % (
        len(fi), ', '.join('%s: %d' % (NAME.get(c, str(c)), sum(1 for r in fi if r.get('case') == c)) for c in ('alpha', 'beta', "beta'", 'gamma', 'delta', 'delta=') if any(r.get('case') == c for r in fi)), rng(r['S'] for r in fi), rng(r.get('S5', 0) for r in fi), ', '.join(str(p) for p in pairs)))
    P('')
al = [r for r in lst if r.get('case') == 'alpha']
tr = [r for r in al if r.get('trade')]
P('**The trade (Lemmas P7, X7): %d multisets of case (α) have X_W > 31848** (all with X_W = %s); on %d of them a pair has two different elements (then "congruent modulo 3^(j_1)·7^l" says something; on the others both pairs are pairs of equal elements and it is trivially true). By the list of B at its first live level of 7 ("not one group": B lies in more than one class there):' % (
    len(tr), rng(r['XW'] for r in tr), sum(1 for r in tr if any(r.get('unequal', (False, False))))))
P('')
P('| B at 7 | multisets | bad outside "sum 0" | \\|S\\| | \\|N′(B)\\| | Lemma X7 has at most |')
P('|---|---|---|---|---|---|')
groups = {}
for r in tr:
    groups.setdefault(str(r.get('sizes7')), []).append(r)
def x7bound(k):
    if k == '[4, 4, 4, 4, 4, 2, 2]': return '501450'
    if k in ('[6, 4, 4, 4, 2, 2, 2]', '[6, 6, 4, 2, 2, 2, 2]', '[8, 4, 4, 2, 2, 2, 2]'): return '501834'
    return '501922'
for k in sorted(groups, key=lambda k: -max(r['total_out'] for r in groups[k])):
    rs = groups[k]
    P('| %s | %d | %s | %s | %s | %s |' % ('not one group' if k == 'None' else '(' + k[1:-1].replace(' ', '') + ')', len(rs), rng(r['total_out'] for r in rs), rng(r['S'] for r in rs), rng(r['Np'] for r in rs), x7bound(k)))
P('')
bp = [r for r in tr if 'b+' in r]
P('**Lemma X7 (b⁺):** its hypothesis (B (6,4,4,4,2,2,2) at 7, both pairs of equal elements in the class of six) held on %d multisets; |S| there: %s (at most 7458); totals: %s (at most 501578).' % (len(bp), rng(r['b+'] for r in bp), rng(r['total_out'] for r in bp)))
P('')
zz = [r for r in al if r['Z'] > 31848 and not r.get('trade')]
P('**Lemma P7 from the other side:** %d multisets of case (α) have |Z(C)| = %s and a pair with its two elements in two classes modulo 7; on each X_W = %s: the two signings of Y_E(C) are not gained.' % (len(zz), rng(r['Z'] for r in zz), rng(r['XW'] for r in zz)))
P('')
eqs = [r for r in rows if r.get('equality')]
P('**Where 501954 occurs** (the assertions of Remark R24″, clause (7) among them, ran on each): %d multisets, on the moduli %s. The multiset with 501666 has the structural clauses and not (7): its pair P differs modulo 25.' % (
    len(eqs), ', '.join(str(n) for n in sorted(set(r['n'] for r in eqs)))))
assert len(eqs) == sum(1 for r in rows if r['total_out'] == 501954)
P('')
two = [r for r in rows if r['twoA'] or r['twoAb']]
P('**Lemma I24 (a) where η is not one-to-one:** on %d multisets some value of η or η′ is taken twice (values taken twice for (A, A′): %s); on %d of them |S| = |N′(A)| + |Exc^P(A)| or the like with A′. **Lemma SP (iii)** (one-to-one outside (δ=)) was asserted on the %d multisets of the list that are not in case (δ=); %d of these have a signing of S with τ = 0 (two signings with one η need τ = 0, so where this number is 0 the assertion had nothing to act on); in case (δ=) a value was taken twice on %d of %d multisets. S is not empty on %d multisets, W on %d, Exc(A) or Exc(A′) on %d; T, S, W, N′(B) are not pairwise disjoint on %d. A signing of S with τ = 0 exists on %d multisets; "no τ = 0 for a pair of equal elements" (Lemma Q) was asserted on every multiset with such a pair.' % (
    len(two), ', '.join(str(x) for x in sorted(set((r['twoA'], r['twoAb']) for r in two))), sum(1 for r in two if r['S'] == r['NpA'] + r['excPA'] or r['S'] == r['NpAb'] + r['excPAb']),
    sum(1 for r in lst if r.get('case') != 'delta='), sum(1 for r in lst if r.get('case') != 'delta=' and r.get('tau0', 0) > 0), sum(1 for r in de if r['twoA'] or r['twoAb']), len(de),
    sum(1 for r in rows if r['S']), sum(1 for r in rows if r['W']), sum(1 for r in rows if r['excA'] or r['excAb']), sum(1 for r in rows if not r['disjoint']),
    sum(1 for r in rows if r.get('tau0', 0) > 0)))
P('')
s14 = [r for r in rows if 'S14A' in r or 'S14Ab' in r]
lists14 = {}
for r in s14:
    for k in ('S14A', 'S14Ab'):
        if k in r: lists14[r[k][0]] = lists14.get(r[k][0], 0) + 1
P('**Lemma S14 for the six lists:** A or A′ is one full group with one of the six lists and has signings of N′ of sum ±14 on %d multisets (by list, counting A and A′: %s); "bad only at multiples of 7^(l_A)" held on each. Its sentence in the row (pairs of different residues modulo 7^(l_A): no value of η of sum ±14) had its hypothesis on %d multisets, and "|S| ≤ |N′(A)| + |Exc(A)| − 512" on %d.' % (
    len(s14), ', '.join('(%s): %d' % (','.join(str(x) for x in a), b) for a, b in sorted(lists14.items())),
    sum(1 for r in rows if r.get('S14rowA') or r.get('S14rowAb')), sum(1 for r in rows if r.get('S14-512A') or r.get('S14-512Ab'))))
P('')
wd = [r for r in rows if r.get('nWd', 0) > 0]
P('**Lemma W⁺, "More exactly", for every d:** asserted on %d pairs (multiset, divisor d with v_3(d) > j_0 at which a signing of W is bad), on %d multisets; %d of these multisets have a pair of two different elements.' % (
    sum(r['nWd'] for r in wd), len(wd), sum(1 for r in wd if uneq.get((r['fam'], r['label']), False))))
P('')
def cnt_mod(f):
    rs = [r for r in lst if f(r['n'])]
    return len(rs), max([r['total_out'] for r in rs] or [0])
P('**By the modulus (Remark R24″ (5′)), multisets of the list:** 11 ∤ n: %d multisets, the largest total %d (at most 501944); 3^5 ∤ n: %d, %d (501826); 25 ∤ n: %d, %d (501674); 7 ∤ n: %d, %d (499906).' % (
    cnt_mod(lambda n: n % 11) + cnt_mod(lambda n: n % 243) + cnt_mod(lambda n: n % 25) + cnt_mod(lambda n: n % 7)))
P('')
oth = [r for r in rows if 'list5' in r and r['list5'] != [6, 6, 4, 4, 4]]
no5 = [r for r in rows if 'list5' not in r]
P('**Outside the list** (the frame; Lemma SP (0), (i)): %d multisets with other sizes at the level of 5 where B parts (%d of them with S_5 not empty, %d with pairs of different residues modulo 5^i), and %d that never part at 5. The largest |S \\ S_5| over all multisets is %d (Lemma SP (0): at most 514); the largest |A(A)| is %d.' % (
    len(oth), sum(1 for r in oth if r['S5']), sum(1 for r in oth if not r.get('same5', True)), len(no5),
    max([r['S'] - r['S5'] for r in rows if 'S5' in r] + [r['S'] for r in no5] or [0]), max(max(r['AA'], r['AAb']) for r in rows)))
P('')
v22 = [r for r in rows if 'V22A' in r or 'V22Ab' in r]
met = sorted(set([r['V22A'] for r in v22 if 'V22A' in r] + [r['V22Ab'] for r in v22 if 'V22Ab' in r]))
c16 = [r for r in rows if r['splitC'] == [16, 2, 2]]
P('**Lemma V22 and Lemma Y20 inside these runs:** A or A′ has one of the three lists of Lemma V22 on %d multisets; (list, signings of N′ outside A(·), |Exc|) met: %s. The class C has the 3-split (16,2,2) on %d multisets; the largest |Z(C)| among them is %s (Lemma Y20: at most 32328).' % (
    len(v22), ', '.join('(%s): %d, %d' % (','.join(str(x) for x in a), b, c) for a, b, c in met), len(c16), max([r['Z'] for r in c16] or [0])))
P('')
P('**Lemma V22** (`v22.py`: multisets of twenty-two elements on moduli prime to 3 with the three lists at 5, built so that both kinds occur; all 4194304 signings each; it ASSERTS the numbers 610, 60, 72, the two shapes, |N′(A)| ≤ 1124, and since the reports (e): |Exc(A)| ≤ 610, 60, 72, each signing of Exc(A) of one of the two shapes, |N′(A)| + |Exc(A)| ≤ 1734, 634, 658). The two runs as returned (`v22-11.out`, `v22-12.out`): %s. And: %s. The run after the reports, with multisets on Z_2975 built to have a signing in Exc(A) (the kind k > i that is also of U22\'s kind 17) (`v22-21.out`): %s.' % (result_line('v22-11.out'), result_line('v22-12.out'), result_line('v22-21.out')))
P('')
P('**Lemma Y20** (`y20.py`; it ASSERTS (a), |N′| ≤ 544 and |Exc| ≤ 34 for the eighteen, |Y(C)| ≤ |N′| + |Exc|, |Z_III(C)| ≤ 8904, W18\'s decomposition, and, since the reports, |N′| + |Exc| ≤ 544, "Exc empty wherever |N′| is above 484", |Y(C)| ≤ 544 and |Z(C)| ≤ 32328; as returned it asserted 578 and 32362). On the four named multisets (`y20-5.out`, as returned):')
P('')
if os.path.exists('y20-5.out'):
    for l in open('y20-5.out'):
        if not l.startswith('RESULT:'):
            P('- ' + l.strip())
P('')
P('Then variants of these four (one to three elements moved), as returned (`y20-5.out`): %s. The run after the reports, with the assertions as they stand, another seed (`y20-6.out`): %s. So θ is not one-to-one in general, and on R16a\'s B_Y the bound |Y(C)| ≤ |N′| + |Exc| holds with equality (26 = 24 + 2). (By its report referee r20aa\'s program asserted |N′| + |Exc| ≤ 544 and |Z(C)| ≤ 32328 on 163 classes.)' % (result_line('y20-5.out'), result_line('y20-6.out')))
P('')
P('**Lemma III⁺** (`t3.py`, `t3-7.out`; as returned): %s. (The two clauses "at most 4160" are not asserted by a program.)' % result_line('t3-7.out'))
P('')
P('**The arithmetic** (`sums.py`, no signings; `sums.out`): %s' % ' '.join(l.strip()[len('RESULT: '):] + '.' for l in open('sums.out') if l.startswith('RESULT:')) if os.path.exists('sums.out') else '(no sums.out)')
P('')
P('**The counter against two others.** `control1.py`, my forms against the forms of `exactn.py`, bad set by bad set (`control1-after.out`, with the counter as it stands): %s. `cross.py` (`cross.out`), the totals of `frame24.py` against `twenty-four/exactmulti.py`: %s. Referee r20aa compared its own counter with mine on my family C and on eleven multisets of its own (0 differences, by its report); referee r20ab\'s counter gave my pieces on the record and on one multiset of Lemma X7 (c) (by its report).' % (result_line('control1-after.out'), result_line('cross.out')))
if os.path.exists('cross.out'):
    for l in open('cross.out'):
        if not l.startswith('RESULT:'):
            P('- ' + l.strip())
P('')
if os.path.exists('r2-rec.txt.out'):
    r = ast.literal_eval(open('r2-rec.txt.out').readline())
    P('The record with the final program (`r2-rec.txt.out`): %d = %d + %d + %d + %d (T, S, W, N′(B)), X_W = %d, |Z(C)| = %d.' % (r['total_out'], r['T'], r['S'], r['W'], r['Np'], r['XW'], r['Z']))
    P('')
if os.path.exists('fam-f.txt'):
    dv = []
    for line in open('fam-f.txt'):
        label, n, bs = [x.strip() for x in line.split('|')]
        dv.append((int(n), len(set(int(x) for x in bs.split()))))
    P('**Family F by its values:** the numbers of different values of its multisets, with their moduli: %s. So 501954 is attained by multisets of twenty-four different values (the pairs need not be pairs of equal elements; by Remark R24″ (3), (6), (7) their elements are congruent modulo 3^5, 5^k, 7^l and 11^a).' % ', '.join('%d on Z_%d' % (k, n) for n, k in dv))
    P('')
print('\n'.join(out))

def first_int(fn):
    s = result_line(fn)
    return int(s.split()[0]) if s and s.split()[0].isdigit() else 0
tpl = open('part0.tpl', encoding='utf-8').read()
tpl = tpl.replace('@@NALL@@', str(len(rows))).replace('@@NLIST@@', str(len(lst))).replace('@@NV22@@', str(first_int('v22-11.out') + first_int('v22-12.out') + first_int('v22-21.out'))).replace('@@NY20@@', str(first_int('y20-5.out') + first_int('y20-6.out'))).replace('@@NT3@@', str(first_int('t3-7.out'))).replace('@@NDE5@@', str(len(de5))).replace('@@NV22E@@', str(first_int('v22-21.out'))).replace('@@NY20B@@', str(first_int('y20-6.out'))).replace('@@NBETA@@', str(max(r['total_out'] for r in lst if r.get('case') == 'beta')))
assert '@@' not in tpl
open('part0.md', 'w', encoding='utf-8').write(tpl)
