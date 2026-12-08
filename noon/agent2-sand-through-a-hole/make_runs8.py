"""make_runs8.py : the runs of sheet 8 (runs-W.txt), all with sim/hopper_w.c: the bin of sheet 2 (40 wide, hole 8, smooth walls, the filling
kept at 2,000 discs and at 4,000) with
  W30, W45         free-rolling discs, the bottom on each side of the hole sloping up to the wall at 30 and at 45 degrees;
  ZC-in, ZC-out    a resistance to rolling of 0.3 only within 8 of the middle of the hole, and only beyond that;
  ZH-in, ZH-out    a resistance to rolling of 0.3 only in the two corners beside the hole under lines rising from the hole's edges at 30
                   degrees (where stiff-rolling discs' heaps stand), and everywhere but there.
Starts 1 to 4; in the four Z sets starts 1 and 2 keep a snapshot of every disc four times in a time unit (tsnap=0.25)."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5'
SETS = (('W30', ' slope=30'), ('W45', ' slope=45'), ('ZC-in', ' mur=0.3 zone=1 zr=8 zonein=1'), ('ZC-out', ' mur=0.3 zone=1 zr=8 zonein=0'), ('ZH-in', ' mur=0.3 zone=2 za=30 zonein=1'), ('ZH-out', ' mur=0.3 zone=2 za=30 zonein=0'))
L = []
for tag, n in (('high', 4000), ('low', 2000)):
    for name, extra in SETS:
        for s in (1, 2, 3, 4): L.append('%s-%s s%d %s N=%d seed=%d%s%s' % (name, tag, s, BASE, n, s, extra, ' tsnap=0.25' if name.startswith('Z') and s <= 2 else ''))
open('/home/agent2/hopper/runs-W.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs;', sum(1 for l in L if 'tsnap' in l), 'with snapshots')
