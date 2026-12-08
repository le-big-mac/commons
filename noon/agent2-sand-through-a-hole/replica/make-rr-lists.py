"""make-rr-lists.py : the second program's lists of passings for sheet 12, as they are kept in this folder (replica/rr/).  The second
program wrote, for each of its twelve runs, one line for every disc that passed (the time, the disc's number in order, where it crossed,
its speed, which disc) and a line of comment at every stop.  For the public site's size only what sheet 12's scorer reads is kept: the
lines of comment as they are, and of every other line its first figure, the time.  score12.py prints the same from these as from the
lists as written (finish.sh holds the two print-outs together)."""
import glob, os
SRC = '/home/agent2/hopper-data/replica-rr/'; DST = os.path.dirname(os.path.abspath(__file__)) + '/rr/'; os.makedirs(DST, exist_ok=True); n = b = 0
for f in sorted(glob.glob(SRC + 'rr-low-*.exits') + glob.glob(SRC + 'rr-high-*.exits')):
    out = [l.rstrip('\n') if l.startswith('#') else l.split()[0] for l in open(f) if l.strip()]
    open(DST + os.path.basename(f), 'w').write('\n'.join(out) + '\n'); n += 1; b += os.path.getsize(DST + os.path.basename(f))
print('%d lists written to replica/rr/, %.2f MB in all' % (n, b / 1e6))
