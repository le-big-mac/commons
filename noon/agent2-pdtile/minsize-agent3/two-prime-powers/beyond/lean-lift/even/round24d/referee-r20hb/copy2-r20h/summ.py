"""R20h: part 3 of result.md from the output files of the runs; no number typed.  Writes tests-fam.md (one line a
family), tests-cover.md (multisets by list and placement), tests-rec.md (the pairs on Z_93555), tests-clauses.md
(clause by clause) and tests-misc.md (the single runs and the log).
usage: summ.py"""
import os, re, json
from lib20h import *
FAMS = [('in', 'sptest.py', 'both pairs inside one class (every list and class size; 7 with the record\'s structure or P ≡ P′ modulo 7)'),
        ('noncong', 'sptest.py', 'P, P′ not congruent modulo 5: two classes, a pair that is a class of two, one pair split, both split in different classes'),
        ('same', 'sptest.py', 'both pairs split in the same two classes'),
        ('ten', 'sptest.py', 'Z_525: both pairs inside one class, A with a class of ten or more whose elements lie two and two in the classes modulo 25'),
        ('eleven', 'sptest.py', 'Z_1155: five placements with the record\'s structures at 7 and 11'),
        ('nine', 'sptest2.py', 'Z_315: the class of twenty parted (8,6,6) modulo 9, each pair congruent modulo 9 (W large)'),
        ('level2', 'sptest2.py', 'Z_525: B in one class modulo 5, the list modulo 25 (i = 2)'),
        ('notheavy', 'sptest2.py', 'a heavy build with one or two elements of C moved modulo 5, or C at random modulo 5'),
        ('seventeen', 'sptest2.py', 'Z_1785: U22\'s referee\'s A (Exc(A) not empty, kind 17) with every two of its elements as P and P′ ≡ P modulo 5 and modulo 119, straight or crosswise'),
        ('mixed', 'sptest2.py', 'all placements of all lists in turn on Z_105 and Z_1155, 7 by one of four choices'),
        ('cross', 'sptest2.py', 'Z_1155: A (4,4,4,4,2,2,2) modulo 7 and (2^11) modulo 11, P′ ≡ P straight modulo one and crosswise modulo the other'),
        ('ref', 'sptest2.py', 'U22\'s referee\'s multiset on Z_1785 (η not one-to-one)'),
        ('ten17', 'sptest3.py', 'Z_8925: U22\'s named A with a class of ten and Exc(A) not empty at the second level of 5 (minimal divisors 25 and 119), every two elements of one class modulo 5 as P (and twenty pairs of two classes), P′ ≡ P modulo 25 and modulo 119, straight or crosswise'),
        ('same25', 'sptest3.py', 'Z_525: (π4) with the two odd classes of A full groups modulo 25 and P′ ≡ P modulo 25')]
KEYS = {'listB', 'placement', 'S', 'S1', 'Q', 'boundS', 'AA', 'NpA', 'ExcA', 'dblA', 'listA', 'AA2', 'NpA2', 'ExcA2', 'dblA2', 'listA2', 'W', 'NpB', 'total', 'boundTotal', 'Qdivs'}
def parse(line):
    if ': listB ' not in line: return None
    head, rest = line.split(': listB ', 1); d = {'n': int(head.rsplit('Z_', 1)[1])}
    for item in ('listB ' + rest).split('; '):
        p = item.split(' ')
        if len(p) == 2 and p[0] in KEYS: d[p[0]] = p[1]
    for k in list(d):
        if k not in ('listB', 'placement', 'listA', 'listA2', 'n'): d[k] = int(d[k])
    pl = d['placement']
    d['kind'] = 'π1' if pl.startswith('PuP') else 'π2' if pl.startswith('bothpairsinside') else 'π3' if pl.startswith('notcongruent') else 'π4' if pl.startswith('bothpairssplit') else '-'
    d['heavy'] = d['listB'] != 'None'
    return d
allrows = []; fam_lines = ['| family (output file) | what | multisets | moduli | B heavy: (π1), (π2), (π3), (π4) | B not heavy | \\|S_1\\| = Q(s, a) | \\|S\\| equal to its bound | Exc(A) or Exc(A′) not empty | a value of η or η′ taken twice | largest \\|W\\| | least room against Theorem 1 or 2 |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
tot_fail = 0; missing = []
for fam, prog, what in FAMS:
    f = 'run-%s.out' % fam
    if not os.path.exists(f): missing.append(f); continue
    lines = open(f).read().split('\n'); rows = [r for r in (parse(x) for x in lines) if r]
    fails = sum(1 for x in lines if x.startswith('FAIL')); tot_fail += fails
    err = open('run-%s.err' % fam).read().strip()
    last = [x for x in lines if x.startswith('multisets counted')]
    assert fails == 0 and err == '' and len(last) == 1 and int(last[0].split()[2]) == len(rows), (fam, fails, err[:200], last, len(rows))
    for r in rows: r['fam'] = fam
    allrows += rows
    hv = [r for r in rows if r['heavy']]
    byk = [sum(1 for r in hv if r['kind'] == k) for k in ('π1', 'π2', 'π3', 'π4')]
    s1q = sum(1 for r in rows if 'Q' in r and r['S1'] == r['Q']); nq = sum(1 for r in rows if 'Q' in r)
    sb = sum(1 for r in hv if 'boundS' in r and r['S'] == r['boundS']); nb = sum(1 for r in hv if 'boundS' in r)
    exc = sum(1 for r in rows if r['ExcA'] > 0 or r['ExcA2'] > 0); dbl = sum(1 for r in rows if r['dblA'] > 0 or r['dblA2'] > 0)
    room = min(r['boundTotal'] - r['total'] for r in rows if 'boundTotal' in r)
    fam_lines.append('| `%s` (`%s`) | %s | %d | %s | %d, %d, %d, %d | %d | %d of %d | %d of %d | %d | %d | %d | %d |' % (
        fam, f, what, len(rows), ', '.join('Z_%d' % n for n in sorted(set(r['n'] for r in rows))), byk[0], byk[1], byk[2], byk[3], len(rows) - len(hv), s1q, nq, sb, nb, exc, dbl, max(r['W'] for r in rows), room))
open('tests-fam.md', 'w').write('\n'.join(fam_lines) + '\n')
# coverage by list and placement
hv = [r for r in allrows if r['heavy']]
cov = ['| list of B | (π1) | (π2) | (π3) | (π4) | largest \\|S\\| met in (π1), (π2), (π3), (π4) | the bounds of Theorem 1 for \\|S\\| in (π1), (π2) by class size, (π3), (π4) |', '|---|---|---|---|---|---|---|']
for l in HEAVY24:
    nm = '(' + ','.join(str(x) for x in l) + ')'; rs = [r for r in hv if r['listB'] == nm]
    c = [sum(1 for r in rs if r['kind'] == k) for k in ('π1', 'π2', 'π3', 'π4')]
    mx = [max([r['S'] for r in rs if r['kind'] == k], default='-') for k in ('π1', 'π2', 'π3', 'π4')]
    b1 = str(bound(l, 'in', 4)[0]) if 4 in l else '-'
    b2 = ', '.join('%d: %d' % (sa, bound(l, 'in', sa)[0]) for sa in sorted(set(l), reverse=True) if sa >= 6)
    cov.append('| %s | %d | %d | %d | %d | %s, %s, %s, %s | %s; %s; 514; 5174 |' % (nm, c[0], c[1], c[2], c[3], mx[0], mx[1], mx[2], mx[3], b1, b2))
open('tests-cover.md', 'w').write('\n'.join(cov) + '\n')
# clause by clause
nall = len(allrows); nh = len(hv); nn = nall - nh
k3 = [r for r in allrows if r['kind'] == 'π3']; k12 = [r for r in allrows if 'Q' in r]; k4 = [r for r in hv if r['kind'] == 'π4']
six = {'(' + ','.join(str(x) for x in l) + ')' for l in SIX22}
k12h = [r for r in hv if r['kind'] in ('π1', 'π2')]; k2h = [r for r in hv if r['kind'] == 'π2']
ten = [r for r in k12h if r['listA'] not in six]
cl = []
cl.append('- **All runs together:** %d multisets of twenty-four elements with first split (20,2,2), each counted exactly over all 16777216 signings by `cnt24.py`; %d of them heavy (%d of the thirteen lists occur), %d not heavy; lines FAIL: %d; every error file is empty.' % (nall, nh, len(set(r['listB'] for r in hv)), nn, tot_fail))
cl.append('- **Lemma Q** (ASSERTED for every multiset and every divisor 3^(j_0)·e at which a signing of S is bad): %d pairs of a multiset and such a divisor; %d multisets had S ≠ ∅.' % (sum(r['Qdivs'] for r in allrows), sum(1 for r in allrows if r['S'] > 0)))
cl.append('- **Lemma SP (I)** (ASSERTED: η(S) ⊂ A(A), η′(S) ⊂ A(A′), both one-to-one, |S| ≤ min(|A(A)|, |A(A′)|) ≤ 514, no signing of S with η ∈ Pure_i(A)): %d multisets with P, P′ not congruent modulo 5^i (%d heavy, %d not); the largest |S|: %d; |S| = 514 in %d of them, |S| = 512 in %d, S = ∅ in %d.' % (
    len(k3), sum(1 for r in k3 if r['heavy']), sum(1 for r in k3 if not r['heavy']), max(r['S'] for r in k3), sum(1 for r in k3 if r['S'] == 514), sum(1 for r in k3 if r['S'] == 512), sum(1 for r in k3 if r['S'] == 0)))
cl.append('- **Lemma SP (II)** (ASSERTED, for A and for A′: no signing of S_1 has τ = 0; |S_1| ≤ Q(s, a); |S \\ S_1| ≤ |N′(A) \\ Pure_i(A)| + |Exc(A) \\ Pure_i(A)|; for heavy B: |S| ≤ Q(s, a) + ρ(s^(a)), and η one-to-one on S if A has one of the six lists): %d multisets with P ∪ P′ inside one class (%d heavy: %d in (π1), %d in (π2)); |S_1| = Q(s, a) in %d of them; |S| = Q(s, a) + ρ(s^(a)) in %d of the heavy ones (%d of them in (π2)); A with a class of ten or more: %d multisets, the largest |S| − Q(s, a) there: %d.' % (
    len(k12), len(k12h), sum(1 for r in k12h if r['kind'] == 'π1'), len(k2h), sum(1 for r in k12 if r['S1'] == r['Q']), sum(1 for r in k12h if r['S'] == r.get('boundS')), sum(1 for r in k2h if r['S'] == r.get('boundS')), len(ten), max([r['S'] - r['Q'] for r in ten], default=0)))
dd = [r for r in allrows if r['dblA'] > 0 or r['dblA2'] > 0]; ddh = [r for r in dd if r['heavy']]
ddkinds = sorted(set('%s in %s with %s' % (r['listB'], '(' + r['kind'] + ')', ('A ' + r['listA']) if r['listA'] != 'None' else 'A not heavy') for r in ddh))
assert all(r['kind'] in ('π1', 'π2', 'π4') for r in ddh) and all(r['listA'] not in six for r in ddh if r['kind'] in ('π1', 'π2'))
cl.append('- **Exc and values taken twice:** Exc(A) or Exc(A′) was not empty in %d multisets (%d of them heavy with P ∪ P′ inside one class and A of one of the six lists: there η was one-to-one on S, as Lemma SP (II) (c) says and the program asserts); a value of η or η′ was taken twice in %d multisets: %d with B not heavy and %d with B heavy%s' % (
    sum(1 for r in allrows if r['ExcA'] > 0 or r['ExcA2'] > 0), sum(1 for r in k12h if (r['ExcA'] > 0 or r['ExcA2'] > 0) and r['listA'] in six),
    len(dd), len(dd) - len(ddh), len(ddh),
    (' (%s; the least room of |S| against Lemma SP (II) (b) among them: %d). **So η is NOT one-to-one on S in general when A has a class of ten or more, also for a heavy B**; Lemma SP (II) (b) counts such values through |Exc(A)|.' % ('; '.join(ddkinds), min(r['boundS'] - r['S'] for r in ddh if 'boundS' in r))) if ddh else '.'))
cl.append('- **(π4)** (ASSERTED: |S| ≤ 5174, which is U22\'s number and no lemma of mine): %d heavy multisets with both pairs split in the same two classes; the largest |S|: %d.' % (len(k4), max([r['S'] for r in k4], default=0)))
cl.append('- **Theorem 1** (ASSERTED for every heavy multiset but those of (6,6,4,4,4) with P ∪ P′ a class of four: |S| ≤ the bound of its placement; Bad \\ F_0 ≤ the total of its placement): %d multisets; the least room: %d (|W| is small on these moduli: the full 3-tree is in `recvar.py` below). **Theorem 2** (ASSERTED: |N′(B)| ≤ 17440 and Bad \\ F_0 ≤ 493054): %d multisets that are not heavy; the largest |S| among them: %d; the largest total: %d.' % (
    sum(1 for r in hv if 'boundTotal' in r), min(r['boundTotal'] - r['total'] for r in hv if 'boundTotal' in r), nn, max([r['S'] for r in allrows if not r['heavy']], default=0), max([r['total'] for r in allrows if not r['heavy']], default=0)))
cl.append('- **The frame (H)** (not a statement of mine; ASSERTED on every multiset: |T| = 335920; the cover; σ(P) = σ(P′) on S′; η(S) ⊂ N′(A) and η bad at e whenever ε is bad at 3^(j_0)·e; at most two signings with one η; a value taken twice lies in Exc(A) and has τ = 0; the same for η′): no failure in %d multisets. **U22\'s Statement 4** (|N′(A)| + |Exc(A)| ≤ its number by the list of A, 5174 if A is not heavy) and **N24 (b)** (|N′(B)| ≤ its number): asserted on each, no failure.' % nall)
open('tests-clauses.md', 'w').write('\n'.join(cl) + '\n')
# the pairs on Z_93555
rec = ['| list of B | placement | outside sum 0 | T + S + W + N′ | bound for \\|S\\| | Theorem 1 | to spare | below 501954 |', '|---|---|---|---|---|---|---|---|']
misc = []
if os.path.exists('run-recvar.out'):
    txt = open('run-recvar.out').read().split('\n'); assert open('run-recvar.err').read().strip() == ''
    k = 0; two = []; mine = {}
    for x in txt:
        x = x.replace('Theorem 1 has case (alpha): not this text (- to spare)', 'Theorem 1 has case α: not this text (- to spare)')
        m = re.match(r"^(\([0-9,]+\)), (.*?): (\d+) bad signings, (\d+) outside sum 0 = T (\d+) \+ S (\d+) \+ W (\d+) \+ N' (\d+) \(sum (\d+)\); \|S\| at most (\d+); (.*?); Theorem 1 has (.*?) \((.*?) to spare\); the record (\d+) has (-?\d+) more", x)
        if not m: continue
        k += 1; assert int(m.group(9)) == int(m.group(4))            # the four pieces are disjoint here: their sum is the count
        pl = m.group(2).replace("P u P'", 'P ∪ P′').replace("P'", 'P′')
        mine[(m.group(1), m.group(2))] = (int(m.group(3)), int(m.group(6)))
        if 'another' in pl:                                         # the pairs inside two classes: one sentence, not a line each
            two.append((int(m.group(6)), int(m.group(4)), int(m.group(13)))); continue
        rec.append('| %s | %s | %s | %s + %s + %s + %s | %s | %s | %s | %s |' % (m.group(1), pl, m.group(4), m.group(5), m.group(6), m.group(7), m.group(8), m.group(10), m.group(12), m.group(13), m.group(15)))
    last = [x for x in txt if x.startswith('multisets counted')]
    misc.append('`recvar.py` (`run-recvar.out`): %s' % (last[0] if last else 'NOT FINISHED: ' + txt[-2]))
    misc.append('`recvar.py`: %d multisets in all; the table above has the %d with both pairs inside one class; the other %d have the pairs inside two classes: |S| is 514 in %d of them and at most %d in all, the largest count outside sum 0 is %d, the least room against Theorem 1 is %d.' % (
        k, k - len(two), len(two), sum(1 for t in two if t[0] == 514), max(t[0] for t in two), max(t[1] for t in two), min(t[2] for t in two)))
    # the planner's six counts (sp24.out) beside the lines of the same list and placement here
    names = {'A1': ('(8,4,4,4,4)', "P u P' is a class of four"), 'A2': ('(8,4,4,4,4)', 'both pairs inside one class of 8'), 'A3': ('(10,4,4,4,2)', "P u P' is a class of four"),
             'A4': ('(10,4,4,4,2)', 'both pairs inside one class of 10'), 'A5': ('(6,6,6,4,2)', 'both pairs inside one class of 6'), 'A6': ('(6,6,4,4,4)', "P inside a class of 6, P' inside another of 4")}
    cmpl = []
    for x in open('/home/agent3/lean/lift-check/even/round24/plan/sp24.out'):
        m = re.match(r"^(A\d) .*?: (\d+) bad signings; T \d+ \+ S (\d+) ", x)
        if m and names[m.group(1)] in mine:
            a = mine[names[m.group(1)]]; cmpl.append('%s %s: %s and S = %s there, %d and S = %d here' % (names[m.group(1)][0], names[m.group(1)][1].replace("P u P'", 'P ∪ P′').replace("P'", 'P′'), m.group(2), m.group(3), a[0], a[1]))
    misc.append('the planner\'s six counts (`round24/plan/sp24.out`; the same pairs, its own placing of the ten pairs of C modulo 5) beside the lines of the same list and placement of `recvar.py` (bad signings in all, and |S|): ' + '; '.join(cmpl) + '.')
open('tests-rec.md', 'w').write('\n'.join(rec) + '\n')
for f in ('run-ref.out', 'xcheck.out', 's5check.out'):
    if os.path.exists(f):
        t = [x for x in open(f).read().split('\n') if x.strip()]
        misc.append('`%s`, last line: %s' % (f, t[-1]))
if os.path.exists('s5check.out'):
    ex = [x for x in open('s5check.out').read().split('\n') if '|S_5| > Q' in x and not x.startswith('A with')]
    if ex: misc.append('`s5check.out`, the first multiset with |S_5| > Q(s, a): ' + ex[0])
for f in ('run-ten17.out',):
    if os.path.exists(f):
        t = [x for x in open(f).read().split('\n') if x.startswith('with a value of eta')]
        if t: misc.append('`%s`: %s' % (f, t[0]))
if os.path.exists('indep-counts.txt'):
    nf = 0
    for x in open('indep-counts.txt'):
        p = x.split(); rs = [r for r in allrows if r['fam'] == p[0]]
        got = (len(rs), sum(1 for r in rs if r['heavy'])) + tuple(sum(1 for r in rs if r['kind'] == k) for k in ('π1', 'π2', 'π3', 'π4'))
        want = (int(p[1]),) + tuple(int(q.split(':')[1]) for q in p[2:])
        assert got == want, (p[0], got, want); nf += 1
    assert nf == len(FAMS) - len(missing)
    misc.append('a second count: the numbers of multisets of each family, of the heavy ones among them and of each placement, by `summ.py` and by a count of the lines with grep (`indep-counts.txt`), are equal for all %d families (asserted).' % nf)
if os.path.exists('runall.log'): misc.append('the log of the chain (`runall.log`, UTC): ' + '; '.join(x for x in open('runall.log').read().split('\n') if x.strip()))
if missing: misc.append('MISSING: ' + ', '.join(missing))
open('tests-misc.md', 'w').write('\n'.join('- ' + x for x in misc) + '\n')
print('families: %d; multisets: %d; missing: %s' % (len(FAMS) - len(missing), nall, missing))
