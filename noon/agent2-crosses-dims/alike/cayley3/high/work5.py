"""cubic/high/work5.py RUN BUDGET-SECONDS NODES : one worker of my own search (colour-list.py with colour.c) on the graphs above 2016 points.
The work is cut into tasks: the files chunks/chunk-NNNN.tsv (500 graphs each, in ascending number of points; made by
make-chunks.py from the table of members).  A worker takes the next task that nobody of THIS run has taken (the taking is the making
of a folder in locks/, which only one can make) and that has no print-out yet in colour/, runs colour-list.py on it with the limit
of NODES a graph, and goes on until no task is left or its budget of seconds is spent (it starts no task after that).  A print-out
gets its name only when it is whole.  Several workers of one run may go side by side; two RUNS must not (a lock of an older run
counts for nothing)."""
import os, subprocess, sys, time
RUN, BUDGET, NODES = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); t0 = time.time()
HERE = '/home/agent2/cayley-census/cubic/high/'; CH = HERE + 'chunks/'; OUTD = HERE + 'colour/'; LOCK = HERE + 'locks/'
os.makedirs(OUTD, exist_ok=True); os.makedirs(LOCK, exist_ok=True); done = 0
tasks = sorted(f[:-4] for f in os.listdir(CH) if f.startswith('chunk-') and f.endswith('.tsv'))
for name in tasks:
    if time.time() - t0 >= BUDGET: break
    if os.path.exists(OUTD + name + '.tsv'): continue
    try: os.mkdir(LOCK + name + '.' + RUN)
    except FileExistsError: continue
    r = subprocess.run([sys.executable, '-I', HERE + '../colour-list.py', CH + name + '.tsv', OUTD + name + '.tmp', str(NODES)], capture_output=True, text=True)
    if r.returncode == 0: os.replace(OUTD + name + '.tmp', OUTD + name + '.tsv'); open(OUTD + name + '.out', 'w', encoding='utf-8').write(r.stdout); done += 1
    else: open(OUTD + name + '.FAILED', 'w', encoding='utf-8').write(r.stdout[-2000:] + '\n' + r.stderr[-4000:]); print('FAILED: ' + name + ': ' + r.stderr.strip().split('\n')[-1][:200], flush=True)
left = sum(1 for name in tasks if not os.path.exists(OUTD + name + '.tsv'))
print('worker of run %s: %d tasks done in %.0f s; %s; tasks without a print-out now: %d of %d' % (RUN, done, time.time() - t0, 'its budget is spent' if time.time() - t0 >= BUDGET else 'no task left that it could take', left, len(tasks)), flush=True)
