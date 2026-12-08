"""make_runs10.py : the runs of sheet 10 (runs-Q.txt), with sheet 9's program as sealed (sim/hopper_m.c): the same bin, fillings and starts,
and the resistance to rolling of 0.3 in every PAIR and every THREE of the four places that lie within 20 of the hole's middle (H the
wedges, M the mouth, N the inner ring, U the outer ring), far above always rolling freely.  With sheet 9's sets (each place alone; all four,
which is "everywhere but far above"; none) that is every combination of the four.  Starts 1 to 4; no snapshots."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5 mur=0.3 zone=3 za=30 zra=4 zrb=8 zrc=20'
MASK = {'H': 1, 'M': 2, 'N': 4, 'U': 8}; SETS = ('HM', 'HN', 'HU', 'MN', 'MU', 'NU', 'HMN', 'HMU', 'HNU', 'MNU'); L = []
for tag, n in (('high', 4000), ('low', 2000)):
    for c in SETS:
        for s in (1, 2, 3, 4): L.append('Q-%s-%s s%d %s zmask=%d N=%d seed=%d' % (c, tag, s, BASE, sum(MASK[p] for p in c), n, s))
open('/home/agent2/hopper/runs-Q.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
