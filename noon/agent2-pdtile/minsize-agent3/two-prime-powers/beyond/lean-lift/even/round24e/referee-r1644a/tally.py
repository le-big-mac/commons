from collections import Counter
rs = []
for f in ('run_named.out', 'run_named2.out', 't_row24-1.out', 't_row24-2.out', 't_row24-3.out'):
    for line in open(f): rs.append(eval(line))
hv = [r for r in rs if r['heavy']]
print('multisets of twenty-four elements counted:', len(rs), '; heavy', len(hv), '; not heavy', len(rs) - len(hv))
print('heavy: by list:', sorted(Counter(tuple(sorted(r['s'], reverse=True)) for r in hv).items()))
print('heavy: F > 0:', sum(1 for r in hv if r['F'] > 0), '; pure on both sides outside N\'(B) EQUAL to F:', sum(1 for r in hv if r['pureboth_outside_N'] == r['F']), '; less than F:', sum(1 for r in hv if r['pureboth_outside_N'] < r['F']))
print('heavy: both unions heavy:', sum(1 for r in hv if r['A'][0] == 'heavy' and r['Ap'][0] == 'heavy'), '; exactly one:', sum(1 for r in hv if (r['A'][0] == 'heavy') != (r['Ap'][0] == 'heavy')), '; none:', sum(1 for r in hv if r['A'][0] != 'heavy' and r['Ap'][0] != 'heavy'))
un = [r[k] for r in hv for k in ('A', 'Ap')]
print('unions: heavy', sum(1 for u in un if u[0] == 'heavy'), '(by list:', sorted(Counter(tuple(sorted(u[1], reverse=True)) for u in un if u[0] == 'heavy').items()), ') ; not heavy', sum(1 for u in un if u[0] != 'heavy'), ', of them with K(a) > 0:', sum(1 for u in un if u[0] != 'heavy' and u[4] > 0), ', with signings at the powers of 5:', sum(1 for u in un if u[0] != 'heavy' and u[3] > 0), ', largest |N\'(A)|:', max(u[2] for u in un if u[0] != 'heavy'))
print('largest rest (N\'(A) outside Pure_i and E(A)) in a heavy union:', max(u[5] for u in un if u[0] == 'heavy'))
print('the clause of Lemma III16 (b) holds for C:', sum(1 for r in rs if r['clause_b']), '; of them with 3-split (6,6,4):', sum(1 for r in rs if r['clause_b'] and r['C3'] == (6, 6, 4)), '; |Z(C)| among those:', sorted(Counter(r['ZC'] for r in rs if r['clause_b'] and r['C3'] == (6, 6, 4)).items()))
print('3-splits of C:', sorted(Counter(r['C3'] for r in rs).items()))
print('|III°| = 36 |Z(C)|:', sum(1 for r in rs if r['III=36Z']), 'of', len(rs), '; III° not empty:', sum(1 for r in rs if r['IIIo'] > 0))
print('S\' not empty:', sum(1 for r in rs if r['S'] > 0), '; S\' outside N\'(B) not empty:', sum(1 for r in rs if r['SN'] > 0), '; with a union not heavy and S\' not empty:', sum(1 for r in hv if r['S'] > 0 and (r['A'][0] != 'heavy' or r['Ap'][0] != 'heavy')))
print('largest count outside sum 0:', max(r['out'] for r in rs), '; the four sets of the cover disjoint in', sum(1 for r in rs if r['disjoint']))
print('moduli:', sorted(Counter(r['n'] for r in rs).items()))
