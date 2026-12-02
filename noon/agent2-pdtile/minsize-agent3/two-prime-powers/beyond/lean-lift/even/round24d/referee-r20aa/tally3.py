# Referee r20aa, second look: Lemma SP (iii) and Lemma SP (ii) (delta) with 1734, read off my first-look outputs.
import ast, sys, collections
rows = []
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith('{'):
            rows.append(ast.literal_eval(line))
by = collections.Counter(); twice = collections.Counter(); maxS = collections.Counter(); bad1734 = 0
for r in rows:
    for x in r['sp']:
        if 'case' in x:
            c = x['case']; by[c] += 1
            twice[c] += (r['twoA'] > 0 or r['twoAp'] > 0)
            maxS[c] = max(maxS[c], r['S'])
            if c.startswith('delta'):
                # |S| <= |N'(A)| + |Exc(A)| <= 1734 (634, 658) for the side whose pair is split
                for nm, key in (('A', 'listV22_A'), ('Ap', 'listV22_Ap')):
                    if key in x:
                        lim = {(5, 5, 4, 4, 4): 1734, (6, 5, 4, 4, 3): 634, (6, 6, 4, 3, 3): 658}[tuple(x[key])]
                        tot = r['Np' + nm] + r['exc' + nm]
                        if not (r['S'] <= tot <= lim):
                            bad1734 += 1; print('FAIL', r['label'], nm, r['S'], tot, lim)
print('multisets under the list (6,6,4,4,4), by case:', dict(by))
print('with a value of eta or eta\' taken twice, by case:', {c: twice[c] for c in by})
print('largest |S| by case:', dict(maxS))
print('RESULT: %d multisets under the list; outside (delta=): %d, none of them with a value taken twice: %s; failures of |S| <= |N\'|+|Exc| <= 1734 (634, 658) in case (delta): %d' % (
    sum(by.values()), sum(v for c, v in by.items() if c != 'delta='), all(twice[c] == 0 for c in by if c != 'delta='), bad1734))
