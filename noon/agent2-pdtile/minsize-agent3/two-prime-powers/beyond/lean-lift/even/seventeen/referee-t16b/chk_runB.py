# the owner's file sixteen/recount16b.out, its second multiset ("run B's best on Z_945"), recounted by divisor
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc
B = [14, 39, 122, 226, 226, 267, 302, 405, 660, 675, 753, 833, 842, 860, 901, 901]
tot, f0, least, each = rc.by_least_divisor(B, 945)
print(B, 'on Z_945: bad signings', tot, '; outside F_0', tot - f0, '; by the least divisor', least)
for p in (3, 9, 27, 5, 7):
    cl = {}
    for b in B: cl[b % p] = cl.get(b % p, 0) + 1
    print('   classes modulo', p, ':', sorted(cl.values(), reverse=True))
