# summ.py -- the counts by kind of the runs of runrow.py (from their own output lines).
import ast, sys
tot = {}
totj0 = {}
allc = 0
for f in sys.argv[1:]:
    L = open(f).read().split('\n')
    head = L[0]
    kinds = ast.literal_eval(L[1].split(': ', 1)[1])
    n = sum(v for _, v in kinds)
    allc += n
    byj0 = {}
    byj1 = {}
    bysp = {}
    for (sp, j0, j1), v in kinds:
        byj0[j0] = byj0.get(j0, 0) + v
        totj0[j0] = totj0.get(j0, 0) + v
        d = None if j1 is None else j1 - j0
        byj1[d] = byj1.get(d, 0) + v
        bysp[sp] = bysp.get(sp, 0) + v
        tot[sp] = tot.get(sp, 0) + v
    print(f, '|', head)
    print('   multisets:', n, ' by split level j0:', sorted(byj0.items()), ' by j1 - j0 (None: C never splits):', sorted(byj1.items(), key=str))
    print('   3-splits of C met:', len(bysp), ' fewest:', sorted(bysp.items(), key=lambda t: t[1])[:3])
    mx = ast.literal_eval(L[2].split(': ', 1)[1])
    print('   largest: BAD', mx['BAD'], 'ALL', mx['ALL'], 'S', mx['S'], 'S1', mx['S1'], 'W', mx['W'], 'W1', mx['W1'], 'NP', mx['NP'], 'XW', mx['XW'],
          'nA', mx['nA'], 't10', mx.get('t10'), 'Y1', mx.get('Y1'), 'Y2', mx.get('Y2'), 'Y3', mx.get('Y3'), 'III_in_NP', mx.get('III_in_NP'))
    print('   X_W by 3-split of C, the first six:', L[3].split(': ', 1)[1][:150])
    print('  ', L[6][:260])
    print('  ', L[7])
print('all runs:', allc, 'multisets; by split level:', sorted(totj0.items()), '; by 3-split of C:', sorted(tot.items(), key=lambda t: -t[1]))
