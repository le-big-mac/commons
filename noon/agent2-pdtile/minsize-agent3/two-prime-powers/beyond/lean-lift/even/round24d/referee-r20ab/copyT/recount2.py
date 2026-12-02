# copy T, second look: recount of part 3 (second half) from the author's second-run output files
import ast, collections
R = '/home/agent3/lean/lift-check/even/round24d/r20a/'
FAMS = 'abcdefghi'
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def loadout(fn):
    return [ast.literal_eval(l) for l in open(fn) if l.startswith('{')]
def loadin(fn):
    out = []
    for l in open(fn):
        l = l.strip()
        if not l or l.startswith('#'): continue
        lab, n, bs = [x.strip() for x in l.split('|')]
        out.append((lab, int(n), [int(x) for x in bs.split()]))
    return out
def row_order(B, n):
    # classes of B modulo 3^j0 at the split level: C (20), P, P'
    j = 1
    while n % 3 ** j == 0:
        cl = collections.defaultdict(list)
        for x in B: cl[x % 3 ** j].append(x)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: -len(c))
            assert [len(c) for c in parts] == [20, 2, 2], [len(c) for c in parts]
            return j, parts[0], parts[1], parts[2]
        j += 1
    raise ValueError
rows = []
for f in FAMS:
    o = loadout(R + 'r2-fam-%s.txt.out' % f); i = loadin(R + 'r2-fam-%s.txt' % f)
    assert len(o) == len(i), (f, len(o), len(i))
    for pos, (r, (lab, n, B)) in enumerate(zip(o, i)):
        assert r['label'] == lab and r['n'] == n, (f, pos)
        r['fam'] = f; r['pos'] = pos; r['B'] = B
        j0, C, P, Q = row_order(B, n)
        assert j0 == r['j0']
        r['C'] = C; r['P'] = P; r['Q'] = Q
        rows.append(r)
print('multisets in the second runs:', len(rows), 'by family', dict(collections.Counter(r['fam'].upper() for r in rows)))
print("all lines carry final = 2:", all(r.get('final') == 2 for r in rows))
print('by modulus:', sorted(collections.Counter(r['n'] for r in rows).items()))
mx = max(r['total_out'] for r in rows)
print('largest total', mx, 'on', sum(1 for r in rows if r['total_out'] == mx), 'moduli', sorted(set(r['n'] for r in rows if r['total_out'] == mx)))
print('totals above 501954:', sum(1 for r in rows if r['total_out'] > 501954))
L = [r for r in rows if r.get('list5') == [6, 6, 4, 4, 4]]
print('under the list:', len(L))
def rng(v): return (min(v), max(v))
for c in ['alpha', 'beta', "beta'", 'gamma', 'delta', 'delta=']:
    v = [r for r in L if r['case'] == c]
    print(' case', c, 'n =', len(v), 'total', rng([r['total_out'] for r in v]), 'S', rng([r['S'] for r in v]), 'S5', rng([r['S5'] for r in v]), 'S-S5', rng([r['S'] - r['S5'] for r in v]),
          'XW', rng([r['XW'] for r in v]), 'Z', rng([r['Z'] for r in v]), 'Np', rng([r['Np'] for r in v]), 'splits', sorted(set(tuple(r['splitC']) for r in v), reverse=True))
de = [r for r in L if r['case'] == 'delta=']
d5 = [r for r in de if r['S5'] > 0]
print('delta= with S5 > 0:', len(d5), 'of', len(de), '; S5 values', sorted(set(r['S5'] for r in d5)), '; S values', sorted(set(r['S'] for r in d5)), '; largest S', max(r['S'] for r in d5), 'on', sum(1 for r in d5 if r['S'] == max(q['S'] for q in d5)))
print('   families of these:', dict(collections.Counter(r['fam'].upper() for r in d5)), '; labels with r20aa:', sum(1 for r in d5 if 'r20aa' in r['label']))
print('   V22 triples on these:', sorted(set(r[k] for r in d5 for k in ('V22A', 'V22Ab') if k in r)))
print('delta= in the first-run families a-f with S5 > 0:', sum(1 for r in d5 if r['fam'] in 'abcdef'))
print('delta= with a value taken twice:', sum(1 for r in de if r['twoA'] or r['twoAb']), 'of', len(de))
I = [r for r in rows if r['fam'] == 'i']
print('family I:', len(I), 'by case', dict(collections.Counter(r.get('case', 'not the list') for r in I)), 'S', rng([r['S'] for r in I]), 'S5', rng([r.get('S5', 0) for r in I]), 'moduli', dict(collections.Counter(r['n'] for r in I)))
pairsI = set()
for r in I:
    for nm, a in (('A', 'AA'), ('Ab', 'AAb')):
        if 'V22' + nm in r and r['V22' + nm][1] > 0: pairsI.add((r[a], r['V22' + nm][1]))
print('   family I (|A(.)|, signings outside) with a V22 list and such signings:', sorted(pairsI, reverse=True))
tr = [r for r in L if r['case'] == 'alpha' and r['XW'] > 31848]
print('case alpha with XW > 31848:', len(tr), 'XW values', sorted(set(r['XW'] for r in tr)), '; with trade key:', sum(1 for r in tr if r.get('trade')), '; a pair of two different elements (key unequal):', sum(1 for r in tr if any(r['unequal'])), '; by my own look at the elements:', sum(1 for r in tr if r['P'][0] != r['P'][1] or r['Q'][0] != r['Q'][1]))
t7 = collections.defaultdict(list)
for r in tr: t7[tuple(r['sizes7']) if r['sizes7'] else 'not one group'].append(r)
for k in t7:
    v = t7[k]; print('   B at 7', k, len(v), 'total', rng([r['total_out'] for r in v]), 'S', rng([r['S'] for r in v]), 'Np', rng([r['Np'] for r in v]))
print('   largest total with XW > 31848:', max(r['total_out'] for r in tr))
bp = [r for r in rows if 'b+' in r]
print('b+ hypothesis on', len(bp), 'S', rng([r['S'] for r in bp]), 'totals', rng([r['total_out'] for r in bp]), 'labels', [r['label'][:40] for r in bp])
# Lemma X7 (b+) hypothesis by my own look: alpha, XW > 31848, sizes7 (6,4,4,4,2,2,2), both pairs of equal elements, in one class modulo 7^l (l = l7 here) of six elements
mine = [r for r in tr if r['sizes7'] == [6, 4, 4, 4, 2, 2, 2] and r['P'][0] == r['P'][1] and r['Q'][0] == r['Q'][1] and r['P'][0] % 7 ** r['l7'] == r['Q'][0] % 7 ** r['l7'] and sum(1 for x in r['B'] if x % 7 ** r['l7'] == r['P'][0] % 7 ** r['l7']) == 6]
print('   by my own look at the elements:', len(mine))
os_ = [r for r in L if r['case'] == 'alpha' and r['Z'] == 31850 and (r['P'][0] % 7 != r['P'][1] % 7 or r['Q'][0] % 7 != r['Q'][1] % 7)]
print('P7 other side: alpha, Z = 31850, a pair in two classes modulo 7:', len(os_), 'XW values', sorted(set(r['XW'] for r in os_)))
al50 = [r for r in L if r['case'] == 'alpha' and r['Z'] == 31850]
print('   alpha with Z = 31850:', len(al50), '; of them XW = 31850:', sum(1 for r in al50 if r['XW'] == 31850), '; XW = 31848:', sum(1 for r in al50 if r['XW'] == 31848), '; XW=31848 without a pair split modulo 7^l7:', sum(1 for r in al50 if r['XW'] == 31848 and r not in os_))
eqr = [r for r in rows if r['total_out'] == 501954]
print('501954 on', len(eqr), 'with key equality', sum(1 for r in eqr if r.get('equality')), 'moduli', sorted(set(r['n'] for r in eqr)), 'cases', set(r.get('case') for r in eqr), 'with a pair of different elements', sum(1 for r in eqr if r['P'][0] != r['P'][1] or r['Q'][0] != r['Q'][1]))
tw = [r for r in rows if r['twoA'] or r['twoAb']]
print('a value of eta or eta-prime taken twice on', len(tw), 'values', sorted(set((r['twoA'], r['twoAb']) for r in tw)), '; S = NpA + excPA or S = NpAb + excPAb on', sum(1 for r in tw if r['S'] == r['NpA'] + r['excPA'] or r['S'] == r['NpAb'] + r['excPAb']), '; their cases', dict(collections.Counter(r.get('case', 'not the list') for r in tw)), 'fams', dict(collections.Counter(r['fam'] for r in tw)))
print('SP (iii) asserted on (list, not delta=):', sum(1 for r in L if r['case'] != 'delta='))
print('S not empty on', sum(1 for r in rows if r['S'] > 0), '; W not empty on', sum(1 for r in rows if r['W'] > 0), '; Exc(A) or Exc(A-prime) not empty on', sum(1 for r in rows if r['excA'] or r['excAb']), '; not disjoint on', sum(1 for r in rows if not r['disjoint']), '; tau0 > 0 on', sum(1 for r in rows if r['tau0'] > 0))
eqp = [r for r in rows if r['P'][0] == r['P'][1] or r['Q'][0] == r['Q'][1]]
print('multisets with a pair of equal elements:', len(eqp), '; of them with tau0 > 0:', sum(1 for r in eqp if r['tau0'] > 0), '; multisets with both pairs of different elements:', len(rows) - len(eqp), '; of them tau0 > 0:', sum(1 for r in rows if r not in eqp and r['tau0'] > 0))
s14 = [r for r in rows if 'S14A' in r or 'S14Ab' in r]
c14 = collections.Counter()
for r in s14:
    for k in ('S14A', 'S14Ab'):
        if k in r: c14[r[k][0]] += 1
print('S14: multisets with signings of sum 14 under a six-list:', len(s14), 'by list counting A and A-prime', dict(c14), '; row hypothesis on', sum(1 for r in rows if r.get('S14rowA') or r.get('S14rowAb')), '; the 512 on', sum(1 for r in rows if r.get('S14-512A') or r.get('S14-512Ab')))
print('   S14 by case:', dict(collections.Counter(r.get('case', 'not the list') for r in s14)), '; row hypothesis by case', dict(collections.Counter(r.get('case', 'not the list') for r in rows if r.get('S14rowA') or r.get('S14rowAb'))))
print('   S14 keys outside case alpha (A or A-prime):', sum(1 for r in s14 if r.get('case') != 'alpha'))
wd = [r for r in rows if r['nWd'] > 0]
print('W+ more exactly: pairs', sum(r['nWd'] for r in rows), 'on', len(wd), 'multisets;', sum(1 for r in wd if r['P'][0] != r['P'][1] or r['Q'][0] != r['Q'][1]), 'with a pair of two different elements; W not empty and nWd = 0:', sum(1 for r in rows if r['W'] > 0 and r['nWd'] == 0))
for p, nm in ((11, '11'), (243, '3^5'), (25, '25'), (7, '7')):
    v = [r for r in L if r['n'] % p]
    print('by the modulus:', nm, 'does not divide n:', len(v), 'largest total', max(r['total_out'] for r in v) if v else None)
O = [r for r in rows if 'list5' in r and r['list5'] != [6, 6, 4, 4, 4]]
print('outside the list (B parts at 5):', len(O), '; S5 > 0:', sum(1 for r in O if r['S5'] > 0), '; pairs of different residues:', sum(1 for r in O if not r['same5']), '; never part at 5:', sum(1 for r in rows if 'list5' not in r))
print('largest S - S5:', max(r['S'] - r.get('S5', 0) for r in rows), '; largest AA', max(max(r['AA'], r['AAb']) for r in rows))
v22 = [r for r in rows if 'V22A' in r or 'V22Ab' in r]
print('V22 list for A or A-prime on', len(v22), 'triples', sorted(set(r[k] for r in v22 for k in ('V22A', 'V22Ab') if k in r)), '; with LX > 0:', sum(1 for r in v22 if any(k in r and r[k][1] > 0 for k in ('V22A', 'V22Ab'))), '; with Exc > 0 under a V22 list:', sum(1 for r in v22 if any(k in r and r[k][2] > 0 for k in ('V22A', 'V22Ab'))))
print('   V22 by case:', dict(collections.Counter(r.get('case', 'not the list') for r in v22)))
s16 = [r for r in rows if r['splitC'] == [16, 2, 2]]
print('C of 3-split (16,2,2) on', len(s16), 'largest Z', max(r['Z'] for r in s16), 'cases', [r.get('case') for r in s16], 'fams', [r['fam'] for r in s16])
be = [r for r in L if r['case'] == 'beta']
print('case beta:', len(be), 'with C (16,2,2):', sum(1 for r in be if r['splitC'] == [16, 2, 2]), 'largest total', max(r['total_out'] for r in be))
# first runs against second runs, line by line
KEYS = ['total_out', 'T', 'S', 'W', 'Np', 'XW', 'Z', 'NpA', 'NpAb', 'excA', 'excAb', 'twoA', 'twoAb']
both = same = 0; diffs = []
for f in 'abcdef':
    o1 = loadout(R + 'fam-%s.txt.out' % f)
    o2 = [r for r in rows if r['fam'] == f]
    assert len(o1) == len(o2), f
    for a, b in zip(o1, o2):
        both += 1
        if a['label'] == b['label'] and a['n'] == b['n'] and all(a[k] == b[k] for k in KEYS): same += 1
        else: diffs.append((f, a['label']))
print('first runs against second runs: in both', both, 'equal on the thirteen keys', same, 'differences', diffs)
allk = ['total_out', 'T', 'Sp', 'S', 'W', 'Np', 'XW', 'Z', 'splitC', 'NpA', 'NpAb', 'excA', 'excAb', 'excPA', 'excPAb', 'twoA', 'twoAb', 'disjoint', 'AA', 'AAb', 'list5', 'i', 'S5', 'case', 'l7', 'sizes7', 'n14']
nd = 0
for f in 'abcdef':
    o1 = loadout(R + 'fam-%s.txt.out' % f); o2 = [r for r in rows if r['fam'] == f]
    for a, b in zip(o1, o2):
        for k in allk:
            if k in a and k in b and a[k] != b[k]: nd += 1; print('   differs', f, a['label'][:40], k, a[k], b[k])
print('differences over every key that both runs have (of', len(allk), 'named keys):', nd)
rec = loadout(R + 'r2-rec.txt.out')[0]
print('record, second run:', rec['total_out'], rec['T'], rec['S'], rec['W'], rec['Np'], 'XW', rec['XW'], 'Z', rec['Z'], 'final', rec['final'], 'equality', rec.get('equality'))
print('family F, different values:', [(len(set(r['B'])), r['n']) for r in rows if r['fam'] == 'f'])
print('--- family G and H lines')
for r in rows:
    if r['fam'] in 'gh':
        print('  ', r['label'][:90], '| Z_%d' % r['n'], '|', r['total_out'], '=', r['T'], '+', r['S'], '+', r['W'], '+', r['Np'], '(sum %d)' % (r['T'] + r['S'] + r['W'] + r['Np']), '| S5', r.get('S5'), '| XW', r['XW'], '| Z', r['Z'], '| case', r.get('case'), '| unequal', r.get('unequal'))
print('RESULT: recount printed')
