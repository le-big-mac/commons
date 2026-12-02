import sys, time
from cnt_ref import analyse
def pairs(l): return [x for x in l for _ in (0,1)]
best = pairs([978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]) + [3646]*4 + [8021]*4
M3 = [9483, 9483, 20199, 20199, 54432, 54432, 71205, 71205, 76359, 76359, 88698, 88698, 90162, 90162, 90900, 90900] + [20656, 20656, 71686, 71686] + [93071]*4
M1 = [3165, 3165, 3402, 3402, 3648, 3648, 4149, 4149, 4380, 4380, 6813, 6813, 8292, 8292, 8319, 8319] + [3646]*4 + [6320, 6320, 8021, 8021]
M2 = [246, 246, 1701, 1701, 2448, 2448, 3165, 3165, 4380, 4380, 4890, 4890, 6813, 6813, 8319, 8319] + [5347]*4 + [1217, 1217, 8021, 8021]
which = sys.argv[1:]
for name, B, n in (('best8505', best, 8505), ('M3', M3, 93555), ('M1', M1, 8505), ('M2', M2, 8505)):
    if which and name not in which: continue
    t = time.time(); r = analyse(B, n)
    print(name, 'time %.1f' % (time.time()-t)); 
    for k in sorted(r): print('   ', k, r[k])
    print('    pieces: out = %d ; E + SpN + IIIo + Np = %d' % (r['out'], r['E']+r['SpN']+r['IIIo']+r['Np']), flush=True)
