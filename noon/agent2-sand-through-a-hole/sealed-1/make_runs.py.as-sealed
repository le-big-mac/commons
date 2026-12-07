"""make_runs.py : the list of every run of the sealed sheet, one command a line (runs-A.txt: the bins left to empty; runs-BCD.txt: the rest).
Each line is: FOLDER-OF-THE-SET  the simulator's settings.  run_batch.sh starts them, a fixed number side by side, at nice 15."""
COMMON = 'kn=1e5 en=0.5 poly=0.2 mu=0.5 dtfac=50 ts=1'
A = []
def emp(cond, seeds, extra):
    for s in range(1, seeds + 1): A.append('%s s%d %s mode=0 D=10 tclog=15 tsettle=60 %s seed=%d' % (cond, s, COMMON, extra, s))
emp('A1', 8, 'N=12000 W=60'); emp('A2', 8, 'N=12000 W=60 muw=0 mub=0.5'); emp('A6a', 6, 'N=12000 W=60 muw=0 mub=0.5 lid=12000 tsettle2=20')
emp('A3', 6, 'N=12000 W=60 mu=0 muw=0 mub=0'); emp('A4', 6, 'N=12000 W=60 mu=0 muw=0 mub=0 kn=2000'); emp('A5', 6, 'N=12000 W=60 kn=2000')
emp('N1', 6, 'N=4800 W=24'); emp('N2', 6, 'N=4800 W=24 muw=0 mub=0.5')
B = []
for D in (6, 7, 8, 10, 12, 14, 16, 20):
    for s in (1, 2, 3): B.append('B-D%g s%d %s mode=1 unclog=1 tclog=15 tsettle=60 N=7000 W=%d D=%g maxexits=3300 seed=%d' % (D, s, COMMON, 70 if D == 20 else 60, D, s))
for D, mc in ((2, 60), (2.5, 50), (3, 40), (3.5, 30), (4, 20)):
    for s in range(1, 11): B.append('C-D%g s%d %s mode=1 unclog=1 tclog=15 tsettle=40 N=2000 W=40 D=%g maxclogs=%d T=9000 seed=%d' % (D, s, COMMON, D, mc, s))
for name, extra in (('kn1e4', 'kn=1e4'), ('kn4000', 'kn=4000'), ('kn1e6', 'kn=1e6'), ('en0.9', 'en=0.9'), ('poly0.1', 'poly=0.1'), ('mu0.2', 'mu=0.2'), ('mu0.8', 'mu=0.8'), ('dt100', 'dtfac=100')):
    B.append('D-%s s1 %s mode=1 unclog=1 tclog=15 tsettle=60 N=7000 W=60 D=10 maxexits=3300 seed=1 %s' % (name, COMMON, extra))
open('/home/agent2/hopper/runs-A.txt', 'w').write('\n'.join(A) + '\n'); open('/home/agent2/hopper/runs-BCD.txt', 'w').write('\n'.join(B) + '\n'); print(len(A), 'emptying runs;', len(B), 'others')
