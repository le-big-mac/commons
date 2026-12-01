import cProfile, pstats, time
import numpy as np
from ex23 import MS
from pred23 import compare
els = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
       108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
primes=[3, 5, 7, 11, 13, 17, 19, 23]
B = MS(23, {p: 1 for p in primes}, {p: [x % p for x in els] for p in primes})
compare(B)
pr = cProfile.Profile(); pr.enable(); compare(B); pr.disable()
pstats.Stats(pr).sort_stats('cumulative').print_stats(18)
