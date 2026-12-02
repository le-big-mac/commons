# Referee r20aa, second look: the author's recount of my multisets (its families G and I, second runs) against my
# first-look counts, key by key.  A row of the author's is matched with the row of mine whose label ends its label.
import ast
mine = {}
for fn in ('fam3.out', 'famE.out', 'famR3.out'):
    for line in open(fn):
        if line.startswith('{'):
            r = ast.literal_eval(line); mine[r['label']] = r
pairs = [('total_out', 'total_out'), ('T', 'T'), ('Sp', 'Sp'), ('S', 'S'), ('W', 'W'), ('Np', 'Np'), ('NpA', 'NpA'), ('NpAp', 'NpAb'),
         ('excA', 'excA'), ('excAp', 'excAb'), ('excPA', 'excPA'), ('excPAp', 'excPAb'), ('twoA', 'twoA'), ('twoAp', 'twoAb'), ('AAA', 'AA'), ('AAAp', 'AAb')]
for fam in ('g', 'i'):
    auth = [ast.literal_eval(l) for l in open('../r20a/r2-fam-%s.txt.out' % fam) if l.startswith('{')]
    matched = 0; diff = 0; unmatched = []
    for a in auth:
        cand = [l for l in mine if a['label'].endswith(l) and mine[l]['n'] == a['n']]
        if len(cand) != 1:
            unmatched.append(a['label'][:50]); continue
        m = mine[cand[0]]; matched += 1
        for x, y in pairs:
            if m[x] != a[y]:
                diff += 1; print('DIFFERENT', a['label'], x, m[x], a[y])
        s5 = [z['S5'] for z in m['sp'] if z['i'] == a.get('i')]
        if 'S5' in a and s5 and s5[0] != a['S5']:
            diff += 1; print('DIFFERENT', a['label'], 'S5', s5[0], a['S5'])
    print('RESULT family %s: %d rows of the author\'s, %d matched with a row of mine, %d differences in 16 keys and S_5; not matched: %s' % (fam.upper(), len(auth), matched, diff, unmatched))
