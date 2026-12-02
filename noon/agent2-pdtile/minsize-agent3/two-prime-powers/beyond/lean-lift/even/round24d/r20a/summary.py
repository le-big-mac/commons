"""R20a: a summary of the outputs of frame24.py (the numbers of part 3 are taken from this output, not typed).
usage: summary.py FILE.out ..."""
import sys, ast

rows = []
for fn in sys.argv[1:]:
    for line in open(fn):
        r = ast.literal_eval(line); r['file'] = fn; rows.append(r)
print('multisets analysed, every assertion held: %d' % len(rows))
byfile = {}
for r in rows: byfile[r['file']] = byfile.get(r['file'], 0) + 1
print('by file: %s' % byfile)
bymod = {}
for r in rows: bymod[r['n']] = bymod.get(r['n'], 0) + 1
print('by modulus: %s' % dict(sorted(bymod.items())))
print('largest number of bad signings outside sum 0: %d; multisets with 501954: %d' % (max(r['total_out'] for r in rows), sum(1 for r in rows if r['total_out'] == 501954)))
lst = [r for r in rows if r.get('list5') == [6, 6, 4, 4, 4]]
print('one full group (6,6,4,4,4) at a level of 5: %d multisets' % len(lst))
for case in ('alpha', 'beta', "beta'", 'gamma', 'delta', 'delta='):
    rs = [r for r in lst if r.get('case') == case]
    if not rs: continue
    print('  case %-6s: %3d multisets; total outside sum 0: %d to %d; |S| %d to %d; |S_5| %d to %d; |S minus S_5| up to %d; X_W %d to %d; |Z(C)| %d to %d; |N\'(B)| %d to %d; 3-splits of C: %s' % (
        case, len(rs), min(r['total_out'] for r in rs), max(r['total_out'] for r in rs), min(r['S'] for r in rs), max(r['S'] for r in rs),
        min(r['S5'] for r in rs), max(r['S5'] for r in rs), max(r['S'] - r['S5'] for r in rs), min(r['XW'] for r in rs), max(r['XW'] for r in rs),
        min(r['Z'] for r in rs), max(r['Z'] for r in rs), min(r['Np'] for r in rs), max(r['Np'] for r in rs), sorted(set(tuple(r['splitC']) for r in rs))))
al = [r for r in lst if r.get('case') == 'alpha']
tr = [r for r in al if r.get('trade')]
print('case alpha with X_W > 31848 (Lemmas P7, X7 met): %d multisets; by the list of B at 7 (None: B is not one full group at its first live level of 7): %s' % (
    len(tr), sorted(((str(r.get('sizes7')), r['total_out'], r['S'], r['Np']) for r in tr), key=str)))
print('   distinct (list at 7, total, |S|, |N\'|) with numbers of multisets:')
d = {}
for r in tr:
    k = (str(r.get('sizes7')), r['total_out'], r['S'], r['Np'], r['XW']); d[k] = d.get(k, 0) + 1
for k in sorted(d): print('     list at 7 %s: total %d, |S| %d, |N\'(B)| %d, X_W %d: %d multisets' % (k + (d[k],)))
zz = [r for r in al if r['Z'] > 31848 and not r.get('trade')]
print('case alpha with |Z(C)| > 31848 and X_W <= 31848 (a pair with its elements in two classes modulo 7^l; Lemma P7 from the other side): %d multisets, X_W: %s' % (len(zz), sorted(set(r['XW'] for r in zz))))
two = [r for r in rows if r['twoA'] or r['twoAb']]
print('multisets on which eta or eta\' is not one-to-one on S (Lemma I24 (a) met with two signings for one eta): %d; values taken twice (A, A\'): %s' % (len(two), sorted(set((r['twoA'], r['twoAb']) for r in two))))
print('   of them with |S| = |N\'(A)| + |Exc^P(A)| or the like for A\': %d' % sum(1 for r in two if r['S'] == r['NpA'] + r['excPA'] or r['S'] == r['NpAb'] + r['excPAb']))
print('multisets with S not empty: %d; with W not empty: %d; with Exc(A) or Exc(A\') not empty: %d; with T, S, W, N\' not pairwise disjoint: %d' % (
    sum(1 for r in rows if r['S']), sum(1 for r in rows if r['W']), sum(1 for r in rows if r['excA'] or r['excAb']), sum(1 for r in rows if not r['disjoint'])))
v22 = [r for r in rows if 'V22A' in r or 'V22Ab' in r]
print('multisets with A or A\' of the lists of Lemma V22: %d; (list, signings of N\' outside A(.)) met: %s' % (len(v22), sorted(set([r['V22A'] for r in v22 if 'V22A' in r] + [r['V22Ab'] for r in v22 if 'V22Ab' in r]))))
c16 = [r for r in rows if r['splitC'] == [16, 2, 2]]
print('multisets whose class C has the 3-split (16,2,2): %d; the largest |Z(C)| among them: %s' % (len(c16), max([r['Z'] for r in c16] or [0])))
no5 = [r for r in rows if 'list5' not in r]
oth = [r for r in rows if 'list5' in r and r['list5'] != [6, 6, 4, 4, 4]]
print('other multisets: %d without a level of 5 at which B parts, %d with other sizes at that level; of the latter with S_5 not empty: %d; with P, P\' of different residues modulo 5^i: %d' % (
    len(no5), len(oth), sum(1 for r in oth if r['S5']), sum(1 for r in oth if not r.get('same5', True))))
print('largest |S minus S_5| over all multisets with a level of 5: %d; largest |A(A)|: %d' % (max([r['S'] - r['S5'] for r in rows if 'S5' in r] or [0]), max(max(r['AA'], r['AAb']) for r in rows)))
print('RESULT: summary of %d multisets written' % len(rows))
