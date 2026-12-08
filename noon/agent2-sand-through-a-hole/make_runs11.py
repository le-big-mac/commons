"""make_runs11.py : the runs of sheet 11 (runs-F.txt), with sim/hopper_f.c (sheet 9's program, which also adds up where the weight is
carried, from the time sacc on): the bin of sheets 2 and 8 to 10 (40 wide, hole 8, smooth walls, the filling kept at 2,000 discs and at
4,000), starts 1 to 4, with
  F-free      free-rolling discs (sheet 2's runs again, with the adding-up);
  F-stiff     a resistance to rolling of 0.3 everywhere (sheet 2's again);
  F-HMN       the resistance in the wedges, the mouth and the inner ring (sheet 10's set that stands out);
  F-W8        the resistance within 8 of the hole's middle (sheet 8's "within 8": the mouth, the inner ring and the wedges' feet).
The adding-up begins 30 time units after the hole is opened."""
# 8 December 2026, after the score: as sealed (sealed-11/make_runs11.py.as-sealed) this program wrote its list to runs-F.txt.  That was
# already the name of sheet 5's list, and in my working folder it overwrote it.  Sheet 5's list is restored from its sealed copy, and this
# program now writes runs-F11.txt: the one word changed.  The list is the sealed one byte for byte (sealed-11/runs-F.txt.as-sealed).
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5 sacc=30'
SETS = (('F-stiff', ' mur=0.3'), ('F-HMN', ' mur=0.3 zone=3 za=30 zra=4 zrb=8 zrc=20 zmask=7'), ('F-W8', ' mur=0.3 zone=1 zr=8 zonein=1'), ('F-free', ''))
L = []
for tag, n in (('high', 4000), ('low', 2000)):
    for name, extra in SETS:
        for s in (1, 2, 3, 4): L.append('%s-%s s%d %s N=%d seed=%d%s' % (name, tag, s, BASE, n, s, extra))
open('/home/agent2/hopper/runs-F11.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
