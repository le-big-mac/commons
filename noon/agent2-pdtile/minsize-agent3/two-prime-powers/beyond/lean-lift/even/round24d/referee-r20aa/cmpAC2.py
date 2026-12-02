# Referee r20aa: my counts (fr24.py) against the author's (frame24.py) on the author's family C, line by line, key by key.
import ast
mine = [ast.literal_eval(l) for l in open('famAC.out') if l.startswith('{')]
auth = [ast.literal_eval(l) for l in open('../r20a/fam-c.txt.out') if l.startswith('{')]
pairs = [('total_out', 'total_out'), ('T', 'T'), ('Sp', 'Sp'), ('S', 'S'), ('W', 'W'), ('Np', 'Np'), ('NpA', 'NpA'), ('NpAp', 'NpAb'),
         ('excA', 'excA'), ('excAp', 'excAb'), ('excPA', 'excPA'), ('excPAp', 'excPAb'), ('twoA', 'twoA'), ('twoAp', 'twoAb'), ('AAA', 'AA'), ('AAAp', 'AAb')]
diff = 0; same_label = 0
for m, a in zip(mine, auth):
    same_label += (m['label'] == a['label'] and m['n'] == a['n'])
    for x, y in pairs:
        if m[x] != a[y]:
            diff += 1; print('DIFFERENT', m['label'], x, m[x], a[y])
    s5 = [z['S5'] for z in m['sp'] if z['i'] == a.get('i')]
    if 'S5' in a and s5 and s5[0] != a['S5']:
        diff += 1; print('DIFFERENT', m['label'], 'S5', s5[0], a['S5'])
print('RESULT: %d lines of mine, %d of the author\'s, compared in order (%d with the same label and modulus); %d keys and S_5 on each; %d differences' % (len(mine), len(auth), same_label, len(pairs), diff))
