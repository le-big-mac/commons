"""R20h, after the reports: the account of the runs for the referees' offers (post-*.out), no number typed.
Writes tests2.md.
usage: summ2.py"""
import os, re
from lib20h import *
# the family u22 as it ran (referee r20hb's second report, change 1): the pairs that the run reached, from its output file
_A = [int(x) for x in re.search(r'A = \[([0-9, ]+)\] on Z_2975', [x for x in open('/home/agent3/lean/lift-check/even/round24b/u22/named-100.out') if x.startswith('kind 17 at the second level of 5')][0]).group(1).split(',')]
_all = [(x, y) for x in range(22) for y in range(x + 1, 22) if _A[x] % 5 == _A[y] % 5]
_done = sorted(set((int(m.group(1)), int(m.group(2))) for m in re.finditer(r'P = elements (\d+), (\d+) of U22', open('post-u22.out').read())))
_size = lambda x: sum(1 for v in _A if v % 5 == _A[x] % 5)
_two = [p for p in _all if _size(p[0]) == 2]; _four = [p for p in _all if _size(p[0]) == 4]
assert _done == _all[:len(_done)] and (len(_done), len(_all), len(_two), len(_four)) == (40, 59, 2, 12)
assert sum(1 for p in _done if p in _two) == 1 and sum(1 for p in _done if p in _four) == 0
U22WHAT = ('U22\'s named A (a class of ten, Exc(A) ≠ ∅ with minimal divisors 25 and 119) on Z_8925, with the first %d of its %d pairs of two elements of one class modulo 5 as P '
           '(the run stopped at its limit of 150 seconds; one of the two classes of two and no pair inside a class of four was reached)' % (len(_done), len(_all)))
FAMS = [('ref', 'referee r20ha\'s multisets of its `run-sharp.out` and `run-pi1.out` (Z_525 and Z_5775; its structures aimed at Q + ρ and its (π1) with a class of ten or more in A)'),
        ('in', 'my builds on Z_105, both pairs inside one class, every list and class size'),
        ('ten', 'my builds on Z_525, A with a class of ten or more lying two and two in the classes modulo 25'),
        ('eleven', 'my builds on Z_1155, P ∪ P′ a class of four, the record\'s structures at 7 and 11'),
        ('u22', U22WHAT),
        ('refk', 'referee r20ha\'s multisets of its `run-kind14.out` and `run-kind2.out` (U22\'s other kinds of Exc)')]
rows = []; lines = ['| family (`post-…​.out`) | what | multisets | moduli | X2 asserted on | X asserted on (pairs of a multiset and a divisor 3^(j_0)·e with 5^(i+1) \\| e) | X′ asserted on | of them \\|S\\| equal to the bound of X′ |', '|---|---|---|---|---|---|---|---|']
for fam, what in FAMS:
    f = 'post-%s.out' % fam
    if not os.path.exists(f): lines.append('| `%s` | MISSING |' % fam); continue
    txt = open(f).read().split('\n'); assert open('post-%s.err' % fam).read().strip() == '', fam
    assert not any(x.startswith('FAIL') for x in txt)
    rs = []
    for x in txt:
        m = re.match(r'^(\S+) Z_(\d+): listB (\S+); placement (\S+); S (\d+); X2 (\S+); X (\S+); Xbound (\S+); listA (\S+); boundS (\S+); ', x)
        if m: rs.append(dict(fam=fam, n=int(m.group(2)), listB=m.group(3), pl=m.group(4), S=int(m.group(5)), X2=m.group(6), X=m.group(7), Xb=m.group(8), listA=m.group(9), bS=m.group(10)))
    last = [x for x in txt if x.startswith('multisets counted')]; assert len(last) == 1 and int(last[0].split()[2]) == len(rs), (fam, last, len(rs))
    rows += rs
    lines.append('| `%s` | %s | %d | %s | %d | %d (%d) | %d | %d |' % (fam, what, len(rs), ', '.join('Z_%d' % n for n in sorted(set(r['n'] for r in rs))), sum(1 for r in rs if r['X2'] != 'None'),
                 sum(1 for r in rs if r['X'] != 'None'), sum(int(r['X']) for r in rs if r['X'] != 'None'), sum(1 for r in rs if r['Xb'] != 'None'), sum(1 for r in rs if r['Xb'] != 'None' and int(r['Xb']) == r['S'])))
xp = [r for r in rows if r['Xb'] != 'None']; four = {'(10,4,4,4,2)': 7234, '(10,6,4,2,2)': 6814, '(12,4,4,2,2)': 6858, '(14,4,2,2,2)': 6584}
more = ['- **All these runs:** %d multisets, each over all 16777216 signings, each also put through every assertion of `sptest.py`; lines FAIL: 0; every error file empty.' % len(rows)]
more.append('- **X2** (ASSERTED: S_1 is exactly the set of the signings of S that are bad at 3^(j_0)·5^i): %d heavy multisets with P ∪ P′ inside one class, %d of the thirteen lists.' % (sum(1 for r in rows if r['X2'] != 'None'), len(set(r['listB'] for r in rows if r['X2'] != 'None'))))
more.append('- **X** (ASSERTED: no signing of S is bad at a divisor 3^(j_0)·e with 5^(i+1) | e when P, or P′, is a whole class of two of A, or A′): %d multisets; on %d of them the modulus has such divisors (%d pairs of a multiset and a divisor).' % (
    sum(1 for r in rows if r['X'] != 'None'), sum(1 for r in rows if r['X'] != 'None' and int(r['X']) > 0), sum(int(r['X']) for r in rows if r['X'] != 'None')))
more.append('- **X′** (ASSERTED: in (π1) η and η′ are one-to-one on S and |S| ≤ p(s^(a)) + t″ + 514): %d multisets; for the four lists where the bound is new: %s.' % (
    len(xp), '; '.join('%s: %d multisets, the largest |S| %d against %d (met in %d)' % (l, sum(1 for r in xp if r['listB'] == l), max([r['S'] for r in xp if r['listB'] == l], default=0), b, sum(1 for r in xp if r['listB'] == l and r['S'] == b)) for l, b in four.items())))
att = [r for r in rows if r['fam'] == 'ref' and r['pl'] == 'bothpairsinsideoneclassof12' and r['bS'] != '-' and r['bS'] != 'None' and int(r['bS']) == r['S']]
more.append('- **Q(s, a) + ρ met** (referee r20ha\'s multisets on Z_5775, recounted in the family `ref`): |S| equals the bound of Statement 3 (b) with both pairs inside the class of twelve in %d multisets: %s.' % (
    len(att), '; '.join('%s with |S| = %d (%d multisets)' % (l, s, sum(1 for r in att if (r['listB'], r['S']) == (l, s))) for l, s in sorted(set((r['listB'], r['S']) for r in att)))))
if os.path.exists('post-named.out'):
    t = [x for x in open('post-named.out').read().split('\n') if x.strip()]; assert open('post-named.err').read().strip() == ''
    more.append('- **Referee r20hb\'s four multisets on Z_467775** (`named3.py`, by the planner\'s `lib24.pieces`; every number ASSERTED equal to the report\'s): ' + ' // '.join(t[:-1]) + '.')
if os.path.exists('runpost.log'): more.append('- the log of these runs (`runpost.log`, UTC): ' + '; '.join(x for x in open('runpost.log').read().split('\n') if x.strip()) + '.')
open('tests2.md', 'w').write('\n'.join(lines) + '\n\n' + '\n'.join(more) + '\n')
print('families %d, multisets %d' % (len(FAMS), len(rows)))
