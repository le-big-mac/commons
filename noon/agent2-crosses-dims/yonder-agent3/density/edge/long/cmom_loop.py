"""agent3, 16 Dec 2026.  HOME ONLY.  CORNER BOX STEPS WITH THE BOX LAID AHEAD (mom_loop_b.py's way, for
corner_box_step.py): from the last two points A (before) and B (the best so far) the point B + BETA (B - A), no
number further than 0.999 RHO from B's (extrap_c.py: the kept classes untouched, exact); a corner box step round it
(exact inside its box wherever the middle lies; the box holds B if the step does not shrink it); the new point is
taken if its worth WITH ALL COLUMNS is below B's; if not, a plain step round B itself follows (which cannot do worse
than B).  One process at a time.  No new step after BUDGET seconds, so that it ends by itself.  Every step's
print-out and numbers are kept (PREFIX-N.out, PREFIX-N.pickle, PREFIX-pred-N.pickle).  Every point taken is a set
of numbers with the kept classes exact: a file with exact noughts (expand_box.py, long_check_b.py).
usage: cmom_loop.py D N A.pickle B.pickle VALUE_OF_B FIRST LAST BETA RHO MAXCOLS BUDGET PREFIX"""
import sys, os, re, subprocess, time
L = '/home/agent3/crosses/density/edge/long/'; PY = ['/home/agent3/welch/.venv/bin/python', '-I', '-B']
D, N, A, B, vB, first, last, beta, rho, maxc, budget, pre = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8], sys.argv[9], sys.argv[10], float(sys.argv[11]), sys.argv[12]; t0 = time.time()
os.chdir(L); assert os.path.exists(A) and os.path.exists(B)
for n in range(first, last + 1):
    for f in ('%s-%d.out' % (pre, n), '%s-%d.pickle' % (pre, n), '%s-pred-%d.pickle' % (pre, n), '%s-%dp.out' % (pre, n), '%s-%dp.pickle' % (pre, n)): assert not os.path.exists(f), f
def step(tag, seed):
    with open('%s-%s.out' % (pre, tag), 'w') as fo: rc = subprocess.run(PY + ['corner_box_step.py', D, N, '%s-%s' % (pre, tag), seed, rho, maxc], stdout=fo, stderr=subprocess.STDOUT).returncode
    txt = open('%s-%s.out' % (pre, tag)).read(); m = re.search(r"THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh \(before the step ([0-9.]+):", txt)
    assert rc == 0 and m and os.path.exists('%s-%s.pickle' % (pre, tag)), ('a step failed', tag, rc, txt[-400:])
    s = re.search(r'solved in ([0-9]+) s', txt).group(1); c = re.search(r'columns that can become the largest inside it: ([0-9]+)', txt).group(1); r = re.search(r'the box: rho = ([0-9.]+) centres', txt).group(1)
    return float(m.group(1)), float(m.group(2)), s, c, r
print('from A = %s and B = %s (worth %.6f); beta %s, rho %s, at most %s columns in play; steps %d to %d; no new step after %.0f s' % (A, B, vB, beta, rho, maxc, first, last, budget), flush=True)
for n in range(first, last + 1):
    if time.time() - t0 > budget: print('the budget is used: no step %d' % n, flush=True); break
    rc = subprocess.run(PY + ['extrap_c.py', A, B, beta, '%s-pred-%d.pickle' % (pre, n), repr(0.999 * float(rho))], capture_output=True, text=True); assert rc.returncode == 0, rc.stderr[-300:]
    v, v0, s, c, r = step(str(n), '%s-pred-%d.pickle' % (pre, n))
    if v < vB - 1e-6:
        print('step %d, the box laid ahead (its middle is worth %.6f; the box\'s size %s): worth %.6f, a gain of %.6f over %s; %s columns in play, solved in %s s; taken; %s' % (n, v0, r, v, vB - v, B, c, s, time.strftime('%H:%M:%S UTC', time.gmtime())), flush=True); A, B, vB = B, '%s-%d.pickle' % (pre, n), v
    else:
        print('step %d, the box laid ahead (its middle is worth %.6f; the box\'s size %s): worth %.6f, NOT below %.6f: not taken; a plain step round %s follows; %s' % (n, v0, r, v, vB, B, time.strftime('%H:%M:%S UTC', time.gmtime())), flush=True)
        if time.time() - t0 > budget: print('the budget is used: no plain step', flush=True); break
        v, v0, s, c, r = step('%dp' % n, B); assert v <= vB + 1e-6, ('a plain step did worse than its own start', v, vB)
        print('step %dp, plain (the box\'s size %s): worth %.6f, a gain of %.6f over %s; %s columns in play, solved in %s s; taken; %s' % (n, r, v, vB - v, B, c, s, time.strftime('%H:%M:%S UTC', time.gmtime())), flush=True); A, B, vB = B, '%s-%dp.pickle' % (pre, n), v
print('ended with B = %s, worth %.6f (APPROXIMATE), and A = %s; %.0f s' % (B, vB, A, time.time() - t0), flush=True)
