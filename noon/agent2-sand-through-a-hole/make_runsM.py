"""make_runsM.py : the runs of a look made after sheet 8 was sealed (runs-M.txt): the checker's "one thing" on the addition, made again by me
with four starts.  Sheet 2's bin (40 wide, hole 8, smooth walls, the filling kept at 2,000 discs and at 4,000) with the BOTTOM'S FRICTION
TAKEN AWAY (mub=0), so that no heaps can stand beside the hole: discs with rolling resisted at 0.3 (M-stiff) and free-rolling discs
(M-free).  The program is sim/hopper_rr.c as sealed with sheet 2 (run_batch3.sh).  Starts 1 and 2 keep a snapshot of every disc four times
in a time unit.  Not sealed: I had read the checker's figures (two starts, and one for the free-rolling discs) before these were made."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0'
L = []
for tag, n in (('high', 4000), ('low', 2000)):
    for name, extra in (('M-stiff', ' mur=0.3'), ('M-free', '')):
        for s in (1, 2, 3, 4): L.append('%s-%s s%d %s N=%d seed=%d%s%s' % (name, tag, s, BASE, n, s, extra, ' tsnap=0.25' if s <= 2 else ''))
open('/home/agent2/hopper/runs-M.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs;', sum(1 for l in L if 'tsnap' in l), 'with snapshots')
