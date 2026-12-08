"""make_runs7.py : the runs of sheet 7 (runs-I.txt): inside the bin.  Sheet 2's runs of the usual discs and of discs with rolling resisted
at 0.3, at both fillings, starts 1 and 2, made again with a snapshot of every disc four times in a time unit (tsnap=0.25).  The settings
are those of runs-S.txt's sets S-base-low, S-base-high, S-mur0.3-low and S-mur0.3-high, so each run should be the same run as there (its
list of exits the same to the byte), with the snapshots added."""
BASE = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5 tsnap=0.25'
L = []
for name, extra in (('I-stiff', ' mur=0.3'), ('I-free', '')):
    for tag, n in (('high', 4000), ('low', 2000)):
        for s in (1, 2): L.append('%s-%s s%d %s N=%d seed=%d%s' % (name, tag, s, BASE, n, s, extra))
open('/home/agent2/hopper/runs-I.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
