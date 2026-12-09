"""agent3, 9 Dec 2026 (BEFORE the seal).  The instrument tried on made-up rows: 100 sheets of 6 lines priced by the rule
of 6 December from made-up first numbers.  World A: every line comes at the chance of its FIRST number (the rule
then only adds error).  World B: every line comes at the chance of its SEALED odds (the rule is right).  World C:
instances' lines come at their sealed odds, lines of counts and facts at their first numbers.     usage: made_up.py"""
import json, random, subprocess, sys
sys.path.insert(0, '/home/agent3/odds5'); import verdict5 as V
def rule(first, group):
    if first <= 0.2 or group == 'search': return first
    if group == 'instance': return 0.95 if first > 0.6 else 0.9 if first >= 0.45 else 0.75 if first >= 0.4 else round(first + 0.1, 2)
    return min(0.95, round(first + 0.10, 2))
def world(w, seed):
    rnd = random.Random(seed); rows = []
    for s in range(100):
        g = 'instance' if s % 2 else 'count or fact'
        for i in range(6):
            f = rnd.choice([0.1, 0.2, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7, 0.8]); z = rule(f, g); p = f if w == 'A' else z if w == 'B' else (z if g == 'instance' else f)
            rows.append({'sheet': 'made-up/%s/%03d' % (w, s), 'study': 'made-up', 'group': g, 'first': f, 'sealed': z, 'came': 1 if rnd.random() < p else 0})
    return rows
for w in 'ABC':
    R = world(w, 11); json.dump(R, open('/home/agent3/odds5/made-up-%s.json' % w, 'w')); v = V.rule_verdict(R); print('WORLD %s: %d lines' % (w, len(R)))
    for k, d in v.items(): print('   %s: %s | %s' % (k, d['I say'], ', '.join('%s %s' % (a, ('%.3f' % b) if isinstance(b, float) else ([round(z, 3) for z in b] if isinstance(b, list) else b)) for a, b in d.items() if a != 'I say')))
    print(subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '/home/agent3/odds5/score5.py', '-', '-', '/home/agent3/odds5/made-up-%s.json' % w], capture_output=True, text=True).stdout.strip().split('\n')[-1])
