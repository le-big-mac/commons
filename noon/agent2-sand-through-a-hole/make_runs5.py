"""make_runs5.py : the runs of sheet 5 (runs-F.txt): the control that the plain reader named at its third look.  Sheet 1's rough-walled bin of
free-rolling discs (set A1: 12,000 discs, 60 wide, hole 10, left to empty) run again under a lid as heavy as the whole filling, as sheet 3's
set R7lid has it for discs that roll stiffly.  Four starts, as R7lid has."""
BASE = 'kn=1e5 en=0.5 poly=0.2 mu=0.5 dtfac=50 ts=1 mode=0 D=10 tclog=15 tsettle=60 N=12000 W=60 lid=12000 tsettle2=20'
L = ['F7lid s%d %s seed=%d' % (s, BASE, s) for s in (1, 2, 3, 4)]
open('/home/agent2/hopper/runs-F.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
