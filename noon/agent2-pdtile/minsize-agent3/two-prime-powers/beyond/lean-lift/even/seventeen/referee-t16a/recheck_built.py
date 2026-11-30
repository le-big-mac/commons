# Referee: the multisets of the author's built16.out and named16.out (read as text), recounted with rlib:
# N' (signings outside sum 0 bad at a divisor prime to 3) and the counts by divisor, held against the numbers in the lines.
import re, ast, sys
import numpy as np
import rlib, rcheck

T16 = '/home/agent3/lean/lift-check/even/seventeen/t16/'
same = diff = 0
for line in open(T16 + 'built16.out', encoding='utf-8'):
    m = re.match(r"(.*?): (\[[0-9, ]+\]) on Z_(\d+): N' = (\d+); bad outside F_0 by divisor: (\{[0-9:, ]*\})", line)
    if not m:
        continue
    name, B, n, npr, byd = m.group(1), ast.literal_eval(m.group(2)), int(m.group(3)), int(m.group(4)), ast.literal_eval(m.group(5))
    f, fo, fr, info = rcheck.analyse(B, n)
    bad, F0 = info['bad'], info['F0']
    mine = {d: 2 * int((mk & ~F0).sum()) for d, mk in bad.items() if (mk & ~F0).any()}
    ok = (info['Np'] == npr and mine == byd)
    same += ok; diff += not ok
    print('%s: Z_%d: the line has N\' = %d, %s; my count %d, %s: %s; E_5 %d, N_5 %d, N_11 %d; checker failures %s %s %s'
          % (name, n, npr, byd, info['Np'], mine, 'EQUAL' if ok else 'DIFFERENT', info['E5'], info['N5'], info['N11'], f, fo, fr))
for line in open(T16 + 'named16.out', encoding='utf-8'):
    m = re.match(r"(.*?): (\[[0-9, ]+\]) on Z_(\d+): recount16 (\d+); t16lib (\d+) \(sum 0: (\d+); N' (\d+);", line)
    if not m:
        continue
    name, B, n, total, npr = m.group(1), ast.literal_eval(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(7))
    bad = rlib.badsets(B, n)
    allbad = np.zeros_like(bad[1]); N = np.zeros_like(bad[1])
    for d, mk in bad.items():
        allbad |= mk
        if d % 3:
            N |= mk
    mine_total = 2 * int(allbad.sum()); mine_np = 2 * int((N & ~bad[1]).sum())
    ok = (mine_total == total and mine_np == npr)
    same += ok; diff += not ok
    print('%s: Z_%d: the line has %d bad signings and N\' = %d; my count %d and %d: %s' % (name, n, total, npr, mine_total, mine_np, 'EQUAL' if ok else 'DIFFERENT'))
print('lines recounted: %d equal, %d different; false positives of the modular filter: %d' % (same, diff, rlib.FALSEPOS[0]))
