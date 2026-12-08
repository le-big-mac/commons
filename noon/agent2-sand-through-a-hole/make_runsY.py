"""make_runsY.py : the runs of a look at the program's left and right (runs-Y.txt).  The plain reader measured the page's map and found the
stiff-rolling discs' two heaps unlike; run by run the right heap held more in all eight runs with snapshots (an/heap_sides_look.py).  The
program's forces are the same left and right, but its START is not quite: the discs are laid in rows of 31 from the left, and 2,000 discs
make 64 rows and 16 more, which lie on the left half (4,000 make 129 rows and one more).  So: sheet 2's bin with discs that resist rolling
at 0.3, starts 11 to 16, with 2,000 discs (Y-2000: the top row half filled, on the left) and with 2,015 (Y-2015: 65 full rows), 2,000 discs
passed, a snapshot twice a time unit.  The program is sim/hopper_rr.c as sealed with sheet 2 (run_batch3.sh).  Not sealed."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=2000 kn=1e5 mu=0.5 muw=0 mub=0.5 mur=0.3 tsnap=0.5'
L = ['Y-%d s%d %s N=%d seed=%d' % (n, s, BASE, n, s) for n in (2000, 2015) for s in range(11, 17)]
open('/home/agent2/hopper/runs-Y.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
