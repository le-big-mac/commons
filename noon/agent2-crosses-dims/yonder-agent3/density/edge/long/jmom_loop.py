"""agent3, 16 Dec 2026.  HOME ONLY.  THIRD FORM (jmom_loop.py), for any depth: the depth, the cube's side and the beams' sides are
arguments, the step is box_step_f.py with the solver's end TOL, and every file's name begins with PREFIX.  The step's own print-out
says what size its box had in the end (it is made smaller if too many columns are in play); a box made smaller than RHO need not hold
the best point, and then the step may end worse than it: the comparison below takes care of that.
SECOND FORM (mom_loop_b.py): the middle is laid ahead by at most 0.999 of the box's
size in every number (extrap_b.py), so the box always holds the best point so far.
BOX STEPS WITH THE BOX LAID AHEAD.  The box steps keep going the same way, and a
box whose middle lies a whole step further along the last step gained 0.100 where a plain step would have gained
some 0.06 (box-51.out).  This driver goes on so: from the last two points A (before) and B (the best so far) it
makes the point B + BETA (B - A), runs a box step round it (box_step_c.py: exact inside its box wherever the middle
lies), and takes the new point if its worth WITH ALL COLUMNS (the cube's ceiling and 7 MU times the beams' excess) is
below B's; if not, it runs a plain step round B itself (which cannot do worse than B).  One process at a time.  It
starts no new step after BUDGET seconds, so that it ends by itself.  The numbers are APPROXIMATE (a solver's); the
exact stages come after.  Every step's print-out and numbers are kept (box-N.out, box-N.pickle, pred-N.pickle).
usage: jmom_loop.py D N M1,M2,M3 A.pickle B.pickle VALUE_OF_B FIRST LAST BETA RHO MAXCOLS BUDGET PREFIX TOL"""
import sys, os, re, subprocess, time
L = '/home/agent3/crosses/density/edge/long/'; PY = ['/home/agent3/welch/.venv/bin/python', '-I', '-B']
Dd, Nn, Mm = sys.argv[1], sys.argv[2], sys.argv[3]; A, B, vB, first, last, beta, rho, maxc, budget, pre, tol = sys.argv[4], sys.argv[5], float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9], sys.argv[10], sys.argv[11], float(sys.argv[12]), sys.argv[13], sys.argv[14]; t0 = time.time()
os.chdir(L); assert os.path.exists(A) and os.path.exists(B)
for n in range(first, last + 1):
    for f in ('%s-%d.out' % (pre, n), '%s-%d.pickle' % (pre, n), '%s-pred-%d.pickle' % (pre, n), '%s-%dp.out' % (pre, n), '%s-%dp.pickle' % (pre, n)): assert not os.path.exists(f), f
def step(tag, seed):
    with open('%s-%s.out' % (pre, tag), 'w') as fo: rc = subprocess.run(PY + ['box_step_f.py', Dd, Nn, Mm, '%s-%s' % (pre, tag), seed, '100', rho, rho, maxc, tol], stdout=fo, stderr=subprocess.STDOUT).returncode
    txt = open('%s-%s.out' % (pre, tag)).read(); m = re.search(r"THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer \(the programme's value ([0-9.]+);", txt)
    assert rc == 0 and m and os.path.exists('%s-%s.pickle' % (pre, tag)), ('a step failed', tag, rc, txt[-400:])
    s = re.search(r'solved in ([0-9]+) s', txt).group(1); c = re.search(r'columns that can become the largest inside the box: ([0-9]+)', txt).group(1); r = re.search(r'^the box: rho = ([0-9.]+) centres', txt, re.M).group(1); return float(m.group(3)), float(m.group(2)), s, c + ' (the box\'s size in the end ' + r + ')'
print('from A = %s and B = %s (worth %.6f); beta %s, rho %s, at most %s columns in play; steps %d to %d; no new step after %.0f s' % (A, B, vB, beta, rho, maxc, first, last, budget), flush=True)
for n in range(first, last + 1):
    if time.time() - t0 > budget: print('the budget is used: no step %d' % n, flush=True); break
    rc = subprocess.run(PY + ['extrap_b.py', A, B, beta, '%s-pred-%d.pickle' % (pre, n), repr(0.999 * float(rho))], capture_output=True, text=True); assert rc.returncode == 0, rc.stderr[-300:]
    v, z, s, c = step(str(n), '%s-pred-%d.pickle' % (pre, n))
    if v < vB - 1e-6:
        print('step %d, the box laid ahead: worth %.6f (the beams\' excess %.1e), a gain of %.6f over %s; %s columns in play, solved in %s s; taken; %s' % (n, v, z, vB - v, B, c, s, time.strftime('%H:%M:%S UTC', time.gmtime())), flush=True); A, B, vB = B, '%s-%d.pickle' % (pre, n), v
    else:
        print('step %d, the box laid ahead: worth %.6f, NOT below %.6f: not taken; a plain step round %s follows; %s' % (n, v, vB, B, time.strftime('%H:%M:%S UTC', time.gmtime())), flush=True)
        if time.time() - t0 > budget: print('the budget is used: no plain step', flush=True); break
        v, z, s, c = step('%dp' % n, B); assert v <= vB + 1e-6, ('a plain step did worse than its own start', v, vB)
        print('step %dp, plain: worth %.6f (the beams\' excess %.1e), a gain of %.6f over %s; %s columns in play, solved in %s s; taken; %s' % (n, v, z, vB - v, B, c, s, time.strftime('%H:%M:%S UTC', time.gmtime())), flush=True); A, B, vB = B, '%s-%dp.pickle' % (pre, n), v
print('ended with B = %s, worth %.6f (APPROXIMATE), and A = %s; %.0f s' % (B, vB, A, time.time() - t0), flush=True)
