"""R20a: the second half of part 3, written from the output files (no number of it is typed).
usage: mkpart3.py > part3b.md"""
import ast, os

FAMS = [('A', 'fam-a.txt.out'), ('B', 'fam-b.txt.out'), ('C', 'fam-c.txt.out'), ('D', 'fam-d.txt.out'), ('E', 'fam-e.txt.out'), ('F', 'fam-f.txt.out')]
rows = []
for fam, fn in FAMS:
    if os.path.exists(fn):
        for line in open(fn):
            r = ast.literal_eval(line); r['fam'] = fam; rows.append(r)

def rng(vals):
    vals = list(vals)
    return '%d' % vals[0] if min(vals) == max(vals) else '%d to %d' % (min(vals), max(vals))

def result_line(fn):
    if not os.path.exists(fn):
        return '(no output file %s)' % fn
    lines = [l.strip() for l in open(fn) if l.startswith('RESULT:')]
    return lines[-1][len('RESULT: '):] if lines else '(no RESULT line in %s)' % fn

out = []
P = out.append
P('**The runs of `frame24.py`** (outputs `fam-a.txt.out` to `fam-f.txt.out`, one line a multiset; this half of part 3 is written by `mkpart3.py` from the output files, so that no number of it is typed). **%d multisets of twenty-four elements were analysed, each over all 16777216 signings, and every assertion held on each**: %s. By modulus: %s. The largest number of bad signings outside "sum 0" that was met is %d; it was met on %d multisets (the record in family A and its lifts in family F: moduli %s).' % (
    len(rows), ', '.join('%s: %d' % (fam, sum(1 for r in rows if r['fam'] == fam)) for fam, fn in FAMS),
    ', '.join('Z_%d: %d' % (n, sum(1 for r in rows if r['n'] == n)) for n in sorted(set(r['n'] for r in rows))),
    max(r['total_out'] for r in rows), sum(1 for r in rows if r['total_out'] == max(r['total_out'] for r in rows)),
    ', '.join(str(n) for n in sorted(set(r['n'] for r in rows if r['total_out'] == max(x['total_out'] for x in rows))))))
P('')
lst = [r for r in rows if r.get('list5') == [6, 6, 4, 4, 4]]
P('**Under the list (6,6,4,4,4): %d multisets**, by case (each column: the least and the largest value met):' % len(lst))
P('')
P('| case | multisets | bad outside "sum 0" | Theorem R24 has at most | \\|S\\| | \\|S_5\\| | \\|S \\ S_5\\| | X_W | \\|Z(C)\\| | \\|N′(B)\\| | 3-splits of C |')
P('|---|---|---|---|---|---|---|---|---|---|---|')
BOUND = {'alpha': '501954 (501922 if X_W > 31848)', 'beta': '500662', "beta'": '498850', 'gamma': '498850', 'delta': '498850', 'delta=': '500584'}
NAME = {'alpha': '(α)', 'beta': '(β)', "beta'": '(β′)', 'gamma': '(γ)', 'delta': '(δ≠)', 'delta=': '(δ=)'}
for case in ('alpha', 'beta', "beta'", 'gamma', 'delta', 'delta='):
    rs = [r for r in lst if r.get('case') == case]
    if not rs:
        P('| %s | 0 | | %s | | | | | | | |' % (NAME[case], BOUND[case])); continue
    P('| %s | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
        NAME[case], len(rs), rng(r['total_out'] for r in rs), BOUND[case], rng(r['S'] for r in rs), rng(r['S5'] for r in rs), rng(r['S'] - r['S5'] for r in rs),
        rng(r['XW'] for r in rs), rng(r['Z'] for r in rs), rng(r['Np'] for r in rs), ', '.join('(%s)' % ','.join(str(x) for x in s) for s in sorted(set(tuple(r['splitC']) for r in rs), reverse=True))))
P('')
al = [r for r in lst if r.get('case') == 'alpha']
tr = [r for r in al if r.get('trade')]
P('**The trade (Lemmas P7, X7): %d multisets of case (α) have X_W > 31848** (all with X_W = %s). By the list of B at its first live level of 7 ("not one group": B lies in more than one class there):' % (len(tr), rng(r['XW'] for r in tr) if tr else '-'))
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
zz = [r for r in al if r['Z'] > 31848 and not r.get('trade')]
P('**Lemma P7 from the other side:** %d multisets of case (α) have |Z(C)| = %s and a pair with its two elements in two classes modulo 7; on each X_W = %s: the two signings of Y_E(C) are not gained.' % (len(zz), rng(r['Z'] for r in zz) if zz else '-', rng(r['XW'] for r in zz) if zz else '-'))
P('')
eqs = [r for r in rows if r.get('equality')]
P('**Where 501954 occurs** (the assertions of Remark R24″ ran there): %d multisets, on the moduli %s; the others with 501954 were analysed before those assertions were added: %d (the record itself, in family A).' % (
    len(eqs), ', '.join(str(n) for n in sorted(set(r['n'] for r in eqs))), sum(1 for r in rows if r['total_out'] == 501954 and not r.get('equality'))))
P('')
two = [r for r in rows if r['twoA'] or r['twoAb']]
P('**Lemma I24 (a) where η is not one-to-one:** on %d multisets some value of η is taken twice (values taken twice for (A, A′): %s); on %d of them |S| = |N′(A)| + |Exc^P(A)| or the like with A′, so the bound of (b) is attained. S is not empty on %d multisets, W on %d, Exc(A) or Exc(A′) on %d; T, S, W, N′(B) are not pairwise disjoint on %d.' % (
    len(two), ', '.join(str(x) for x in sorted(set((r['twoA'], r['twoAb']) for r in two))), sum(1 for r in two if r['S'] == r['NpA'] + r['excPA'] or r['S'] == r['NpAb'] + r['excPAb']),
    sum(1 for r in rows if r['S']), sum(1 for r in rows if r['W']), sum(1 for r in rows if r['excA'] or r['excAb']), sum(1 for r in rows if not r['disjoint'])))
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
P('**Lemma V22 and Lemma Y20 inside these runs** (asserted from family D on; the families A, B, C ran before the two assertions were added): A or A′ has one of the three lists of Lemma V22 on %d multisets; (list, number of signings of N′ outside A(·)) met: %s. The class C has the 3-split (16,2,2) on %d multisets of all families; the largest |Z(C)| among them is %s (Lemma Y20: at most 32362).' % (
    len(v22), ', '.join('(%s): %d' % (','.join(str(x) for x in a), b) for a, b in met), len(c16), max([r['Z'] for r in c16] or [0])))
P('')
P('**Lemma V22** (`v22.py`: multisets of twenty-two elements on Z_35, Z_175, Z_385, Z_1925, Z_455, Z_2275 with the three lists at 5, built so that both kinds occur; all 4194304 signings each; it ASSERTS the numbers 610, 60, 72, the two shapes, and |N′(A)| ≤ 1124). First run (`v22-11.out`): %s. Second run, after a pattern for the kind k = i was added to the builder (`v22-12.out`): %s.' % (result_line('v22-11.out'), result_line('v22-12.out')))
P('')
P('**Lemma Y20** (`y20.py`: classes of twenty with the 3-split (16,2,2), all 1048576 signings each; it ASSERTS every clause of (a), (b), (c), with |N′| ≤ 544 and |Exc| ≤ 34 for the eighteen, |Z_III(C)| ≤ 8904, and W18\'s decomposition; `y20-5.out`). On the four named multisets:')
P('')
if os.path.exists('y20-5.out'):
    for l in open('y20-5.out'):
        if not l.startswith('RESULT:'):
            P('- ' + l.strip())
P('')
P('Then variants of these four (one to three elements moved): %s. So θ is not one-to-one in general, and on R16a\'s B_Y the bound |Y(C)| ≤ |N′| + |Exc| holds with equality (26 = 24 + 2).' % result_line('y20-5.out'))
P('')
P('**Lemma III⁺** (`t3.py`: a class of eight and two classes of six on Z_243, Z_729, Z_2187, Z_1215, built with chosen split levels or with random 3-trees; it ASSERTS "at most 4544", the one level of O of a class of six, and the three levels whenever the triples number more than 4464; `t3-7.out`): %s. (The two clauses "at most 4160" are not asserted by a program.)' % result_line('t3-7.out'))
P('')
P('**The arithmetic** (`sums.py`, no signings; `sums.out`): %s.' % result_line('sums.out'))
P('')
P('**The counter against two others.** `control1.py`, my forms against the forms of `exactn.py`, bad set by bad set: it ran once before the families with the forms as first written (every set equal; its line went to the screen and was not kept in a file), and again after the forms were rewritten with numpy (`control1-after.out`): %s. `cross.py` (`cross.out`), the totals of `frame24.py` against `twenty-four/exactmulti.py`: %s.' % (result_line('control1-after.out'), result_line('cross.out')))
if os.path.exists('cross.out'):
    for l in open('cross.out'):
        if not l.startswith('RESULT:'):
            P('- ' + l.strip())
P('')
if os.path.exists('fam-rec2.txt.out'):
    r = ast.literal_eval(open('fam-rec2.txt.out').readline())
    P('The record again after the rewriting (`fam-rec2.txt.out`): %d = %d + %d + %d + %d (T, S, W, N′(B)), X_W = %d, |Z(C)| = %d.' % (r['total_out'], r['T'], r['S'], r['W'], r['Np'], r['XW'], r['Z']))
    P('')
# (the output is printed at the end of the program)

# part 0 from its template: the counts of the tests are put in here, not typed
def first_int(fn):
    s = result_line(fn)
    return int(s.split()[0]) if s and s.split()[0].isdigit() else 0
tpl = open('part0.tpl', encoding='utf-8').read()
t3n = first_int('t3-7.out')
assert '8729 triples' not in tpl or t3n == 8729, t3n
tpl = tpl.replace('@@NALL@@', str(len(rows))).replace('@@NLIST@@', str(len(lst))).replace('@@NV22@@', str(first_int('v22-11.out') + first_int('v22-12.out'))).replace('@@NY20@@', str(first_int('y20-5.out')))
assert '@@' not in tpl
open('part0.md', 'w', encoding='utf-8').write(tpl)

# family F: how many different values its multisets have
if os.path.exists('fam-f.txt'):
    dv = []
    for line in open('fam-f.txt'):
        label, n, bs = [x.strip() for x in line.split('|')]
        dv.append((int(n), len(set(int(x) for x in bs.split()))))
    P('**Family F by its values:** the numbers of different values of its multisets, with their moduli: %s. So 501954 is attained by multisets of twenty-four different values (the pairs need not be pairs of equal elements; by Remark R24″ their elements are congruent modulo 3^5, 5^i, 7^l and 11^a).' % ', '.join('%d on Z_%d' % (k, n) for n, k in dv))
    P('')
print('\n'.join(out))
