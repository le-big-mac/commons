"""make_runs4.py : the runs of sheet 4 (runs-L.txt): is the speed-up under a heavy lid partly the springs' doing?  The checker's question.
The bin of sheet 2 (40 wide, hole 8, smooth side walls), 4,000 discs, left to empty (an arch, if one forms, is taken away), 3,000 discs counted;
with no lid and with a lid of 12,000 (three fillings' weight); free-rolling discs with the usual springs (1e5) and with springs ten times
stiffer (1e6); discs with a resistance to rolling of 0.3 with the stiffer springs.  Three starts each; the stiff ones stand first."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=0 unclog=1 tclog=15 tsettle=60 mu=0.5 muw=0 mub=0.5 W=40 D=8 N=4000 maxexits=3000'
L = []
for name, extra in (('L-stiff-roll0.3', 'kn=1e6 mur=0.3'), ('L-stiff-free', 'kn=1e6 mur=0'), ('L-usual-free', 'kn=1e5 mur=0')):
    for lid, tag in ((0, 'nolid'), (12000, 'lid')):
        for s in (1, 2, 3): L.append('%s-%s s%d %s %s %sseed=%d' % (name, tag, s, BASE, extra, 'lid=12000 tsettle2=20 ' if lid else '', s))
open('/home/agent2/hopper/runs-L.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
