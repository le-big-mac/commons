# Referee r20aa: the author's program (a copy, run in my folder) against my counter on multisets of mine, key by key.
import ast, sys
mine = {}
for fn in ('fam2.out', 'fam3.out', 'famE.out', 'famR3.out'):
    for line in open(fn):
        if line.startswith('{'):
            r = ast.literal_eval(line); mine[r['label']] = r
auth = {}
for line in open('author-copy/cross.txt.out'):
    if line.startswith('{'):
        r = ast.literal_eval(line); auth[r['label']] = r
pairs = [('total_out', 'total_out'), ('T', 'T'), ('Sp', 'Sp'), ('S', 'S'), ('W', 'W'), ('Np', 'Np'), ('NpA', 'NpA'), ('NpAp', 'NpAb'),
         ('excA', 'excA'), ('excAp', 'excAb'), ('excPA', 'excPA'), ('excPAp', 'excPAb'), ('twoA', 'twoA'), ('twoAp', 'twoAb'), ('AAA', 'AA'), ('AAAp', 'AAb')]
both = [l for l in auth if l in mine]
diff = 0
for l in both:
    for a, b in pairs:
        if mine[l][a] != auth[l][b]:
            diff += 1; print('DIFFERENT', l, a, mine[l][a], auth[l][b])
    s5 = [x['S5'] for x in mine[l]['sp'] if x['i'] == auth[l].get('i')]
    if 'S5' in auth[l] and s5 and s5[0] != auth[l]['S5']:
        diff += 1; print('DIFFERENT', l, 'S5', s5[0], auth[l]['S5'])
print('RESULT: %d multisets of mine counted by the author\'s program (copy) and by mine; %d keys and S_5 compared on each; %d differences' % (len(both), len(pairs), diff))
