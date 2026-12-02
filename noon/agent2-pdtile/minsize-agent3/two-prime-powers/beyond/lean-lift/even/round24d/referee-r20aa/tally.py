# Referee r20aa: tallies of my runs of fr24.py (read from the output files; nothing typed).
import sys, ast, collections
rows = []
fails = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith('{'):
            rows.append(ast.literal_eval(line))
        if 'FAIL' in line:
            fails += 1
print('multisets of twenty-four elements analysed:', len(rows), '; lines with FAIL:', fails)
fam = collections.Counter(r['label'].split()[0].rstrip('0123456789:') for r in rows)
print('by family (first word of the label):', dict(fam))
print('by modulus:', dict(sorted(collections.Counter(r['n'] for r in rows).items())))
print('S not empty:', sum(1 for r in rows if r['S'] > 0), '; S\' larger than S:', sum(1 for r in rows if r['Sp'] > r['S']),
      '; W not empty:', sum(1 for r in rows if r['W'] > 0), '; N\'(B) not empty:', sum(1 for r in rows if r['Np'] > 0))
print('with a value of eta or eta\' taken twice:', sum(1 for r in rows if r['twoA'] or r['twoAp']),
      '; values taken twice (A, A\') met:', dict(collections.Counter((r['twoA'], r['twoAp']) for r in rows if r['twoA'] or r['twoAp'])))
print('|S| = |N\'(A)| + |Exc^P(A)| or the like with A\':', sum(1 for r in rows if r['S'] > 0 and (r['S'] == r['NpA'] + r['excPA'] or r['S'] == r['NpAp'] + r['excPAp'])))
print('|S| > min(|N\'(A)|, |N\'(A\')|):', sum(1 for r in rows if r['S'] > min(r['NpA'], r['NpAp'])))
print('Exc(A) or Exc(A\') not empty:', sum(1 for r in rows if r['excA'] or r['excAp']), '; largest |Exc|:', max(max(r['excA'], r['excAp']) for r in rows))
print('largest |A(A)|:', max(max(r['AAA'], r['AAAp']) for r in rows), '; largest |N\'(A)|+|Exc(A)|:', max(max(r['NpA'] + r['excA'], r['NpAp'] + r['excAp']) for r in rows))
print('multisets where the conclusion of Lemma Q fails for signings of S\' outside S (not claimed there):', sum(1 for r in rows if r['Qfails_on_Sp_minus_S'] > 0))
print('split level j0:', dict(collections.Counter(r['j0'] for r in rows)))
cases = collections.defaultdict(list)
other = collections.defaultdict(list)
lev = collections.Counter()
for r in rows:
    for x in r['sp']:
        lev[x['i']] += 1
        if 'case' in x:
            cases[x['case']].append((r, x))
        elif 'list5' in x:
            other[tuple(x['list5'])].append((r, x))
print('levels i at which Lemma SP (0) was asserted (multiset, level) pairs:', dict(lev))
print('under the list (6,6,4,4,4):', sum(len(v) for v in cases.values()), 'multisets; by case: number, |S| least..largest, |S_5| least..largest, |S minus S_5| largest, level i met')
for c, v in sorted(cases.items()):
    print('  %-8s %3d  |S| %d..%d  |S_5| %d..%d  rest %d  i: %s  with S_5 not empty: %d' % (c, len(v), min(r['S'] for r, x in v), max(r['S'] for r, x in v),
          min(x['S5'] for r, x in v), max(x['S5'] for r, x in v), max(x['rest'] for r, x in v), dict(collections.Counter(x['i'] for r, x in v)),
          sum(1 for r, x in v if x['S5'] > 0)))
    if c.startswith('delta'):
        o = [x.get('NpOutA_A', 0) for r, x in v] + [x.get('NpOutA_Ap', 0) for r, x in v]
        print('           signings of N\' outside A(.) for the lists of Lemma V22: largest', max(o), '; multisets with some:', sum(1 for r, x in v if x.get('NpOutA_A', 0) or x.get('NpOutA_Ap', 0)))
print('other lists at the level where B parts at 5 (list: multisets, with S_5 not empty, with pairs of different residues modulo 5^i, largest |S|, largest rest):')
for l, v in sorted(other.items(), key=lambda kv: -len(kv[1])):
    print('  ', l, len(v), sum(1 for r, x in v if x['S5'] > 0), sum(1 for r, x in v if not x.get('same5', True)), max(r['S'] for r, x in v), max(x['rest'] for r, x in v))
print('largest number of bad signings outside "sum 0":', max(r['total_out'] for r in rows))
t0 = [r['tau0_in_S'] for r in rows if 'tau0_in_S' in r]
print('signings of S with tau = 0 (recorded in the later runs only: %d multisets): %d in all, on %d multisets' % (len(t0), sum(t0), sum(1 for x in t0 if x > 0)))
print('pieces T, S, W, N\'(B) pairwise disjoint (sum of the four = number outside sum 0):', sum(1 for r in rows if r['pieces_sum'] == r['total_out']), 'of', len(rows))
