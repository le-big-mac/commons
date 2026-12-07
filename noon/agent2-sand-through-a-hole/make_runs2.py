"""make_runs2.py : the runs of sheet 2 (runs-S.txt): bins whose filling is kept the same, at two fillings (about 47 and 93 high: 2,000 and
4,000 discs in a bin 40 wide, hole 8), with one setting changed in each set.  Each line: FOLDER RUN settings (as runs-A.txt)."""
COMMON = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=60 W=40 D=8 maxexits=3300 kn=1e5 mu=0.5 muw=0 mub=0.5'
SETS = [('base', '', 4), ('rough', 'muw=0.5', 4), ('kn1e4', 'kn=1e4', 4), ('kn1e6', 'kn=1e6', 4), ('kn1e7', 'kn=1e7', 2), ('mu0.2', 'mu=0.2', 4), ('mu0.8', 'mu=0.8', 4),
        ('mur0.1', 'mur=0.1', 4), ('mur0.3', 'mur=0.3', 4), ('en0.9', 'en=0.9', 4), ('dt100', 'dtfac=100', 4), ('poly0.1', 'poly=0.1', 4)]
L = []
for name, extra, seeds in SETS:
    for tag, N in (('low', 2000), ('high', 4000)):
        for s in range(1, seeds + 1): L.append('S-%s-%s s%d %s N=%d seed=%d %s' % (name, tag, s, COMMON, N, s, extra))
# the slowest first (stiff springs), so that they are not left to the end
L.sort(key=lambda l: (0 if 'kn=1e7' in l else 1 if 'kn=1e6' in l else 2))
open('/home/agent2/hopper/runs-S.txt', 'w').write('\n'.join(L) + '\n'); print(len(L), 'runs')
