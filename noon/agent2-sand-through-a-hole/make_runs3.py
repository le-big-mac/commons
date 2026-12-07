"""make_runs3.py : the runs of sheet 3 (runs-R.txt): does a resistance to rolling take the load's effect away in other bins than the one of sheet 2?
Sets (program sim/hopper_rr.c; springs 1e5 unless said; friction 0.5; "mur" the resistance to rolling):
 R1-high8      the bin of sheet 2 (40 wide, hole 8, smooth side walls, filling kept the same), mur 0.3, a third filling: 8,000 discs (about 196 high)
 R2-<mur>-low/high   a wider hole: bin 40, hole 12; 2,000 and 4,000 discs; mur 0.3 and 0
 R3-<mur>-low/high   a narrow bin: 24 wide, hole 8; 1,200 and 2,400 discs; mur 0.3 and 0
 R4-<mur>-low/high   a wide bin: 60 wide, hole 8; 3,000 and 6,000 discs; mur 0.3 and 0
 R5-low/high         the bin of sheet 2 with the page's soft springs (kn 4000), mur 0.3
 R6, R6lid           bins left to empty as set A2 and A6a of sheet 1 (60 wide, hole 10, 12,000 discs, smooth side walls; a lid of 12,000), mur 0.3
 R7, R7lid           the same with ROUGH walls (as set A1; the lid as heavy as the filling): the experiment of 1829 with discs that roll stiffly
The long runs stand first.  Each line: FOLDER RUN settings."""
EMPTY = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=0 unclog=1 D=10 tclog=15 tsettle=60 kn=1e5 mu=0.5 N=12000 W=60 mur=0.3'          # unclog=1: if an arch stops the bin, its discs are taken away and the run goes on
STEADY = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5'
L = []
for s in (1, 2, 3, 4):
    L.append('R7 s%d %s seed=%d' % (s, EMPTY, s)); L.append('R7lid s%d %s lid=12000 tsettle2=20 seed=%d' % (s, EMPTY, s))
    L.append('R6 s%d %s muw=0 mub=0.5 seed=%d' % (s, EMPTY, s)); L.append('R6lid s%d %s muw=0 mub=0.5 lid=12000 tsettle2=20 seed=%d' % (s, EMPTY, s))
for s in (1, 2, 3, 4): L.append('R1-high8 s%d %s W=40 D=8 N=8000 mur=0.3 seed=%d' % (s, STEADY, s))
for tag, W, D, lo, hi in (('R2', 40, 12, 2000, 4000), ('R3', 24, 8, 1200, 2400), ('R4', 60, 8, 3000, 6000)):
    for mur in ('0.3', '0'):
        for h, N in (('low', lo), ('high', hi)):
            for s in (1, 2, 3, 4): L.append('%s-%s-%s s%d %s W=%d D=%d N=%d mur=%s seed=%d' % (tag, mur, h, s, STEADY, W, D, N, mur, s))
for h, N in (('low', 2000), ('high', 4000)):
    for s in (1, 2, 3, 4): L.append('R5-%s s%d %s W=40 D=8 N=%d mur=0.3 kn=4000 seed=%d' % (h, s, STEADY, N, s))
open('/home/agent2/hopper/runs-R.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
