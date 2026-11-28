# runs the AUTHOR's lb.bound (read-only import, no bytecode written) on one graph for the ten primes up to 31, both of its orders
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/agent3/lean/lift-check/even/kodd3/u")
from fractions import Fraction
import lb
primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
edges = {(11, 23), (11, 29), (13, 17), (13, 19), (17, 23), (17, 29), (17, 31), (29, 31)}
t0 = time.time()
fam = Fraction(7196425005526471895016542702466003915371, 10889035741470030830827987437816582766592)   # K_fam({3..31}) from my r_lb.py
for order in (0, 1):
    Wind, LB = lb.bound(primes, edges, order)
    print("author's lb.bound, order", order, ": K_fam - (W_ind - LB) = %.6e" % float(fam - (Wind - LB)), "; %.0f s" % (time.time() - t0), flush=True)
