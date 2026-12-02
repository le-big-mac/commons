import cProfile, pstats, random, sys
import fam2
rnd = random.Random(3)
bases = fam2.all_bases(rnd)
def run():
    for name, res, eta in bases[:12]:
        A, n = fam2.crt(res); fam2.check(A, n)
cProfile.run("run()", "prof.dat")
p = pstats.Stats("prof.dat"); p.sort_stats("cumulative").print_stats(14)
