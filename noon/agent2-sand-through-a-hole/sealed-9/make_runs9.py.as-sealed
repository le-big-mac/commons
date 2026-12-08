"""make_runs9.py : the runs of sheet 9 (runs-P.txt), all with sim/hopper_m.c: the bin of sheets 2 and 8 (40 wide, hole 8, smooth walls, the
filling kept at 2,000 discs and at 4,000) with a resistance to rolling of 0.3 in some of FIVE PLACES that do not overlap:
  H  the two wedges beside the hole, between the bottom and lines rising from its edges at 30 degrees (where the heaps stand);
and outside the wedges, by the distance from the middle of the hole:
  M  the mouth, under 4;   N  the inner ring, 4 to 8;   U  the outer ring, 8 to 20;   F  far above, beyond 20.
Each of the five alone (P-only-H ...) and the bin with each of them left out (P-but-H ...).  Sheet 8's ZH-in and ZH-out are nearly
P-only-H and P-but-H: its corners run on under the bottom's plane, these wedges stop at the bottom.  Starts 1 to 4; starts 1 and 2 keep a snapshot of every disc twice in a time unit."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5 mur=0.3 zone=3 za=30 zra=4 zrb=8 zrc=20'
MASK = {'H': 1, 'M': 2, 'N': 4, 'U': 8, 'F': 16}; L = []
for tag, n in (('high', 4000), ('low', 2000)):
    for kind in ('only', 'but'):
        for p in 'HMNUF':
            for s in (1, 2, 3, 4): L.append('P-%s-%s-%s s%d %s zmask=%d N=%d seed=%d%s' % (kind, p, tag, s, BASE, MASK[p] if kind == 'only' else 31 - MASK[p], n, s, ' tsnap=0.5' if s <= 2 else ''))
open('/home/agent2/hopper/runs-P.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs;', sum(1 for l in L if 'tsnap' in l), 'with snapshots')
