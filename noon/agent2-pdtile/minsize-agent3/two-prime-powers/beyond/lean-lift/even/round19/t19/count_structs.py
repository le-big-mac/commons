"""Role T19: the number of structures (k; sizes of the T-pieces; sizes of the U-pieces) behind the pairs of zq19.table."""
import zq19
print('structures (no U-piece of one) for q = 11, 13, 17, 19:', [len({t[3] for t in zq19.table(q)}) for q in (11, 13, 17, 19)], '; pairs of a structure and a placement:', [len(zq19.table(q)) for q in (11, 13, 17, 19)])
