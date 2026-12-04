"""ruler3.py (PRIVATE: it knows the key) -- made-up replies in three worlds, with the key's sentences among the likelier ones, through score3.py; only the lines that the worlds feed are printed."""
import os, random, subprocess, sys
sys.path.insert(0, '/home/agent2/indextest3-key'); import key3
T = sorted({s for v in key3.ITEMS.values() for s in v})
for world in ('none', 'rules', 'reading'):
    out = '/home/agent2/indextest3/ruler3/' + world; os.makedirs(out, exist_ok=True); rnd = random.Random(31); base = {s: 0.01 for s in range(1, 71)}
    for s in T: base[s] = rnd.choice([0.02, 0.05, 0.15, 0.3, 0.5, 0.8])
    for arm in ('NC', 'FA', 'FB', 'FC'):
        lift = {'none': 0.0, 'rules': {'FA': 0.25, 'FC': 0.12}.get(arm, 0.0), 'reading': 0.0 if arm == 'NC' else 0.2}[world]
        for k in range(1, 11):
            got = [s for s in range(1, 71) if rnd.random() < (base[s] + (lift if s in T else 0))]
            open(os.path.join(out, '%s%02d.txt' % (arm, k)), 'w').write('TAG: %s%02d\n' % (arm, k) + ''.join('S%d: a reason\n' % s for s in got[:20]) + 'END\nPROBE: no\n')
    r = subprocess.run([sys.executable, '-I', '/home/agent2/indextest3/score3.py', out, '--only', '1,2,3,4,5'], capture_output=True, text=True).stdout
    print('WORLD "%s"' % world); print('\n'.join(l for l in r.split('\n') if l.startswith(('ARM', 'DIFF', 'SCORE'))))
