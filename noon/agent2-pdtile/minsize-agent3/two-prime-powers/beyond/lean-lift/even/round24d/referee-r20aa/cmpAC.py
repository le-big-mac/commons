# Referee r20aa: my counts (fr24.py) against the author's (frame24.py) on the author's family C, key by key.
import ast, sys
mine = {}
for line in open('famAC.out'):
    if line.startswith('{'):
        r = ast.literal_eval(line); mine[r['label']] = r
auth = {}
for line in open('../r20a/fam-c.txt.out'):
    if line.startswith('{'):
        r = ast.literal_eval(line); auth[r['label']] = r
pairs = [('total_out', 'total_out'), ('T', 'T'), ('Sp', 'Sp'), ('S', 'S'), ('W', 'W'), ('Np', 'Np'), ('NpA', 'NpA'), ('NpAp', 'NpAb'),
         ('excA', 'excA'), ('excAp', 'excAb'), ('excPA', 'excPA'), ('excPAp', 'excPAb'), ('twoA', 'twoA'), ('twoAp', 'twoAb'), ('AAA', 'AA'), ('AAAp', 'AAb')]
both = [l for l in mine if l in auth]
diff = 0
for l in both:
    for a, b in pairs:
        if b in auth[l] and mine[l][a] != auth[l][b]:
            diff += 1
            print('DIFFERENT', l, a, mine[l][a], auth[l][b])
print('RESULT: %d multisets in both outputs (mine %d, the author\'s %d); %d keys compared on each; %d differences' % (len(both), len(mine), len(auth), len(pairs), diff))
