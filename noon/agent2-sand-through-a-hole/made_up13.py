"""made_up13.py OUT-FOLDER : sheet 13's scorer on made-up worlds whose answers I know.  Nothing here is a result.  Each world is a folder
of made-up runs of the nineteen bins: lists of passings with a time and a speed for every disc, and a log that says the run ended.
WORLD 1: every line holds: the stream 1.03 times as thick under twice the filling in every bin, the rate's ratio from 1.01 to 1.19 and
  the speed's following it; with 2,000 discs the bins with a stiff mouth pass at 1.04 times the stone's speed, those with a free mouth at 1.13.
WORLD 2: every line fails: six bins 1.12 times as thick and four 0.95; one stiff-mouthed bin at 1.17 times the stone's speed; the speed's
  ratio running against the rate's; one bin a tenth slower under twice the filling; one free-mouthed bin at 1.02 times the stone's speed.
WORLD 3: world 1 with the forms a real set can have: pauses of two time units in some runs; a run whose log does not say it ended; a run
  with too few passings; and one stiff-mouthed bin with a single run at 4,000 discs, so that it does not count: lines 1 to 5 void, line 6
  judged."""
import sys, os, subprocess, random, shutil, math, zlib
OUT = sys.argv[1].rstrip('/') + '/'; PY = sys.executable; HERE = os.path.dirname(os.path.abspath(__file__)); STONE = math.sqrt(8.0)
SM = ('P-only-M', 'Q-HM', 'Q-MN', 'Q-MU', 'Q-HMU', 'Q-MNU', 'P-but-F', 'P-but-H', 'P-but-N', 'P-but-U'); FM = ('P-only-H', 'P-only-N', 'P-only-U', 'P-only-F', 'Q-HN', 'Q-HU', 'Q-NU', 'Q-HNU', 'P-but-M')
def run(folder, cond, s, rate, speed, n=3300, pauses=0, ended=True):
    d = folder + cond + '/'; os.makedirs(d, exist_ok=True); rnd = random.Random(zlib.crc32(('%s %d' % (cond, s)).encode())); t = 0.5; L = ['# t  disc  x  speed_down  diameter']
    P = set(rnd.sample(range(400, n - 10), pauses)) if pauses else set()
    for i in range(n):
        t += 2.0 if i in P else (0.5 + rnd.random()) / rate; L.append('%.5f %d %.4f %.4f %.4f' % (t, i, 20 + 6 * (rnd.random() - 0.5), speed * (0.8 + 0.4 * rnd.random()), 1.0))
    open(d + 's%d.exits' % s, 'w').write('\n'.join(L) + '\n'); open(d + 's%d.log' % s, 'w').write('made up\n' + ('ended at t=%.1f\n' % t if ended else 'not ended\n'))
def world(name, spec, expect, odd=None):
    f = OUT + name + '/'; shutil.rmtree(f, ignore_errors=True); os.makedirs(f)
    for k, c in enumerate(SM + FM):
        q, th, v = spec(k, c); s = q / th
        for r in (1, 2, 3, 4):
            run(f, c + '-low', r, 12.0, v, pauses=(2 if odd and r == 2 else 0)); 
            if odd and c == 'Q-MN' and r > 1: continue
            run(f, c + '-high', r, 12.0 * q, v * s)
    if odd: run(f, 'Q-HN-low', 5, 12.0, 3.2, ended=False); run(f, 'Q-HU-low', 5, 12.0, 3.2, n=1500)
    o = subprocess.run([PY, '-I', HERE + '/score13.py', f], capture_output=True, text=True).stdout
    got = [l[4:10].strip() for l in o.splitlines() if len(l) > 10 and l[:2].strip().isdigit() and l[2] == '.']
    ok = sum(1 for a, b in zip(got, expect) if a == b); print('world %s: expected %s; got %s (%d of %d as expected)' % (name, ' '.join(expect), ' '.join(got), ok, len(expect)))
    for l in o.splitlines():
        if l[:2].strip().isdigit() and l[2:3] == '.' or l.startswith('SCORE'): print('      ' + l[:150])
    return ok, len(expect)
w1 = lambda k, c: (1.01 + 0.01 * k, 1.03, (1.04 if c in SM else 1.13) * STONE)
def w2(k, c):
    th = 1.12 if k < 6 else (0.95 if k < 10 else 1.03); q = 1.20 - 0.01 * k; v = (1.04 if c in SM else 1.13) * STONE
    if c == 'Q-HM': v = 1.17 * STONE
    if c == 'Q-NU': v = 1.02 * STONE
    if c == 'P-but-M': th = q / 0.90
    return q, th, v
tot = n = 0
for name, spec, expect, odd in (('1', w1, ['HELD'] * 6, None), ('2', w2, ['FAILED'] * 6, None), ('3', w1, ['VOID', 'VOID', 'VOID', 'VOID', 'VOID', 'HELD'], True)):
    a, b = world(name, spec, expect, odd); tot += a; n += b
print('RULER: %d of %d lines came out as expected' % (tot, n))
