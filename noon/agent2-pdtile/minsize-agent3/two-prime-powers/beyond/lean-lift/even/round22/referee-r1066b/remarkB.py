import sys, time
from rowlib import *
t = time.time()
pos = [33129, 106602, 165678, 226776, 291305, 308225, 312910, 398770, 410515, 423425, 463704]
B = [b for b in pos for _ in range(2)]
n = 467775
o = pieces(B, n)
print("Remark B, eleven pairs on Z_467775:", o)
print("sum check:", o['F0'] + o['E'] + o['Sp'] + o['IIIo'] + o['Np'], "bad", o['bad'], " %.0f s" % (time.time() - t))
for q in (3, 5, 7, 11):
    print("tree of", q, tree_structure(B, q, n))
