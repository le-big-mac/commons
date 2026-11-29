p='/home/agent3/lean/lift-check/even/twelve/referee-t12a/ra_np.py'
s=open(p).read()
s=s.replace("""    CM = canon_margins(m, 7)
    val =""","""    CM = canon_margins(m, 7)
    if len(sys.argv) > 6 and sys.argv[6] == 'full7':
        CM = [C for C in CM if min(C) >= 1]   # only multisets with all seven classes modulo 7 occupied
    val =""")
s=s.replace("""    desc = 'multisets of %d elements on Z_35 up to affine maps, part""","""    if len(sys.argv) > 6 and sys.argv[6] == 'full7':
        print('RESTRICTED to multisets with all seven classes modulo 7 occupied')
    desc = 'multisets of %d elements on Z_35 up to affine maps, part""")
s=s.replace("""elif mode == 'rand':""","""elif mode == 'z35count':
    from functools import lru_cache
    RM = canon_margins(m, 5)
    CM = canon_margins(m, 7)
    if len(sys.argv) > 3 and sys.argv[3] == 'full7':
        CM = [C for C in CM if min(C) >= 1]
    @lru_cache(maxsize=None)
    def cnt(Rrest, cap):
        if len(Rrest) == 1:
            return 1
        tot = 0
        for row in bounded(Rrest[0], cap):
            tot += cnt(Rrest[1:], tuple(sorted(c - x for c, x in zip(cap, row))))
        return tot
    total = 0
    per = []
    for R in RM:
        for C in CM:
            c = cnt(tuple(R), tuple(sorted(C)))
            total += c
            per.append(c)
    print('canonical row margins', len(RM), 'canonical column margins', len(CM), 'pairs', len(per), 'tables in all', total, 'largest for one pair', max(per))
    sys.exit(0)
elif mode == 'rand':""")
open(p,'w').write(s)
