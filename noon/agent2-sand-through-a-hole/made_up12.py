"""made_up12.py OUT-FOLDER : sheet 12's scorer on made-up worlds whose answers I know.  Each world is a folder of made-up lists of the
times at which discs passed: gaps drawn evenly between half and one and a half of the mean gap, with pauses (gaps of 5) and stops (gaps
of 20) put in after the first 300 discs where the world says.  The forms the real runs can have are each in a world: pauses, stops, a
run that did not end, a set of one run, a set that is missing, a tie in the count of stops, exactly half of the runs with a stop."""
import sys, os, subprocess, random, shutil
OUT = sys.argv[1].rstrip('/') + '/'; PY = sys.executable; HERE = os.path.dirname(os.path.abspath(__file__))
def run(folder, tag, seed, rate, n=3300, pauses=0, stops=0):
    rnd = random.Random(seed * 7919 + (1 if tag == 'low' else 2)); t = 0.5; T = []
    where = rnd.sample(range(400, n - 10), pauses + stops); P = set(where[:pauses]); S = set(where[pauses:])
    for i in range(n):
        t += 20.0 if i in S else (5.0 if i in P else (0.5 + rnd.random()) / rate); T.append(t)
    open(folder + 'rr-%s-%d.exits' % (tag, seed), 'w').write('# made up\n' + ''.join('%.5f\n' % x for x in T))
def world(name, make, expect):
    f = OUT + name + '/'; shutil.rmtree(f, ignore_errors=True); os.makedirs(f); make(f)
    o = subprocess.run([PY, '-I', HERE + '/score12.py', f], capture_output=True, text=True).stdout
    got = [l[4:10].strip() for l in o.splitlines() if len(l) > 10 and l[:2].strip().isdigit() and l[2] == '.']
    ok = sum(1 for a, b in zip(got, expect) if a == b); print('world %s: expected %s\n%s        got      %s   (%d of %d as expected)' % (name, ' '.join(expect), ' ' * len(name), ' '.join(got), ok, len(expect)))
    for l in o.splitlines():
        if l.startswith('n =') or l.startswith('SCORE') or 'runs):' in l: print('        ' + l)
    return ok, len(expect), len(got)
def A(f):
    for s in (1, 2, 3, 4): run(f, 'low', s, 11.7, stops=1 + s % 2); run(f, 'high', s, 11.7, stops=3, pauses=2)
def B(f):
    for s in (1, 2, 3, 4): run(f, 'low', s, 11.0); run(f, 'high', s, 13.5)
def C(f):
    for s in (1, 2, 3, 4): run(f, 'low', s, 13.5, stops=1)
    run(f, 'high', 1, 13.5); run(f, 'high', 2, 13.5, n=2000)
def D(f):
    for s in (1, 2, 3, 4): run(f, 'low', s, 12.0, pauses=12, stops=(1 if s < 3 else 0)); run(f, 'high', s, 12.4, stops=(1 if s < 3 else 0))
def E(f):
    for s in (1, 2, 3, 4, 5, 6): run(f, 'high', s, 11.7, stops=2)
tot = n = g = 0
for name, make, expect in (('A (agrees with mine: no heed of the load, stops in every run, more of them under 4,000)', A, ['HELD'] * 5),
                           ('B (heeds the load as free-rolling discs do; no stop)', B, ['FAILED', 'FAILED', 'HELD', 'FAILED', 'FAILED']),
                           ('C (one run of 4,000 ended, one did not: a set of one; 2,000 too fast)', C, ['VOID', 'VOID', 'FAILED', 'VOID', 'VOID']),
                           ('D (pauses under 2,000 only; a stop in exactly half of the runs; as many stops in both)', D, ['FAILED', 'HELD', 'HELD', 'HELD', 'FAILED']),
                           ('E (no run of 2,000 at all)', E, ['VOID'] * 5)):
    a, b, c = world(name, make, expect); tot += a; n += b; g += c
print('RULER: %d of %d lines came out as expected (%d lines printed)' % (tot, n, g))
