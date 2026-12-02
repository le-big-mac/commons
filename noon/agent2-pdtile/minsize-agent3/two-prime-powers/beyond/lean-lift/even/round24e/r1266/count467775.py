"""R1266: the multiset of Remark B (twelve pairs on Z_467775) counted a second time, over all 2^24 signings, by the first
plan's full24.analyse (exactn.Signings.bad_at; not mine).  The first count is t_s.py file (lib24.bad_sets on the rows of pairs)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import full24
line = [l for l in open('named467775.txt') if '|' in l][0]
P = [int(x) for x in line.rsplit('|', 1)[1].split(',')]
B = sorted(x for x in P for _ in (0, 1))
res = full24.analyse(467775, B, label='Remark B: ')
print("Remark B, second count: outside F_0: %d (in all %d); E %d, S' %d, III outside F_0 and N' %d, N' %d" % (res['total'] - res['F0'], res['total'], res['T'], res['Sp'], res['W'], res['Np']))
assert res['total'] - res['F0'] == 492360 and (res['T'], res['Sp'], res['W'], res['Np']) == (392480, 7232, 64096, 28552)
print("ASSERTED: 492360 = 392480 + 7232 + 64096 + 28552")
