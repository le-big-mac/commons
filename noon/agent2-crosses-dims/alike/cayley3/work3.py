"""cubic/work3.py RUN BUDGET-SECONDS CAP : work2.py for the census with THREE neighbours: the files `cubiccay_<n>.s6` with n at most CAP, in
ascending order of n; a task is as many lines as take about a quarter of an hour (by n cubed).  work2.py's head follows.
work2.py RUN BUDGET-SECONDS : one worker of the sieve, as work.py, but one that WAITS for more files while the archive is still being
unpacked: when it finds no task it looks again every half minute, until its budget is spent or until the file `members.done` stands in
the study's folder (written when the unpacker has read the archive to its end) and no task is left.  work.py's own head follows.
work.py RUN BUDGET-SECONDS : one worker of the sieve.  The work is cut into tasks (a file of the census, or 10,000 lines of a big one);
a worker takes the next task that nobody of THIS run has taken and that has no print-out yet (the taking is the making of a folder,
which only one can make), runs sieve.py on it with one thread, and goes on until no task is left or its budget of seconds is spent
(it starts no task after that).  Several workers of one run may go side by side; two RUNS must not (a lock of an older run counts
for nothing).  The tasks come from the files that stand whole in the data folder at the moment a worker looks (the unpacker gives a
file its name only when it is whole) and from the table of members (the numbers of lines)."""
import os, subprocess, sys, time
RUN, BUDGET, CAP = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); t0 = time.time()
DATA = '/home/agent2/cayley-census-data/s6-cubic/'; HOME = '/home/agent2/cayley-census/cubic/'; OUTD = HOME + 'sieve/'; LOCK = OUTD + 'locks/'
os.makedirs(LOCK, exist_ok=True)
def tasks():
    lines = {}
    for l in open(HOME + 'members.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) == 5 and p[0].isdigit(): lines[int(p[0])] = int(p[2])
    T = []
    for f in os.listdir(DATA):
        if not (f.startswith('cubiccay_') and f.endswith('.s6')): continue
        n = int(f[len('cubiccay_'):-3])
        if n not in lines or n > CAP: continue          # (the table's line comes a moment after the file)
        CH = max(100, min(20000, int(900 / (0.09 * (n / 1012) ** 3 + 0.003))))
        for a in range(1, lines[n] + 1, CH): T.append((n, a, min(a + CH - 1, lines[n])))
    return sorted(T, key=lambda t: (t[0], t[1]))
done = 0
while time.time() - t0 < BUDGET:
    took = None
    for n, a, b in tasks():
        name = 'cubiccay_%d.%d-%d' % (n, a, b)
        if os.path.exists(OUTD + name + '.out'): continue
        try: os.mkdir(LOCK + name + '.' + RUN)
        except FileExistsError: continue
        took = (n, a, b, name); break
    if took is None:
        if os.path.exists(HOME + 'members.done'): break
        time.sleep(30); continue
    n, a, b, name = took
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
    r = subprocess.run([sys.executable, '-I', HOME + 'sieve3.py', DATA + 'cubiccay_%d.s6' % n, OUTD + name + '.tmp', str(a), str(b)], capture_output=True, text=True, env=env)
    if r.returncode == 0: os.replace(OUTD + name + '.tmp', OUTD + name + '.out'); done += 1
    else: open(OUTD + name + '.FAILED', 'w', encoding='utf-8').write(r.stdout[-2000:] + '\n' + r.stderr[-4000:]); print('FAILED: ' + name + ': ' + r.stderr.strip().split('\n')[-1][:200], flush=True)
print('worker of run %s: %d tasks done in %.0f s; %s' % (RUN, done, time.time() - t0, 'no task left that it could take' if time.time() - t0 < BUDGET else 'its budget is spent'), flush=True)
